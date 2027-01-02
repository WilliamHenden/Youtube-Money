"""Upload a finished video or Short to YouTube, as private or scheduled. Never straight to public.

  python3 tools/yt_upload.py singapore-homes                       check everything, upload nothing
  python3 tools/yt_upload.py singapore-homes --item main --go --private
  python3 tools/yt_upload.py singapore-homes --item main --go --publish-at 2026-12-27T17:00+00:00

Uploading (--go) needs the owner's OK for the FINISHED file and its date, in words, after watching it on
the review page (owner, 2 January 2027). A yes to a draft or a date alone isn't enough. Write it down first
in the item in upload.json; the tool refuses without it, or if the file has changed since:
  "approved": {"on": "2027-01-02", "words": "what the owner wrote", "sha256": "the file's sha256"}
What to upload is in projects/<id>/upload.json. What went up is recorded in projects/<id>/uploaded.json
(commit it): an item listed there is refused, so nothing goes up twice.

The key is the environment variable YOUTUBE_KEY_MONEYSTORIESFOREVER, made by the owner on the HQ
dashboard's "Connect YouTube uploads" page. Never print it. It can upload and read, not edit or delete,
and it only works for the channel named in STATUS.md.

After uploading it reads the settings back from YouTube and lists any that aren't what we asked for.

Only YouTube Studio can do these (no API for them): Test & Compare, end screens, a Short's related video.
"""
import argparse, base64, datetime as dt, hashlib, json, os, re, subprocess, sys, time
import urllib.error, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHARED = "/mnt/project-files"
API = "https://www.googleapis.com"
TOKEN_URL = "https://oauth2.googleapis.com/token"
CHUNK = 16 * 1024 * 1024  # YouTube wants multiples of 256 KB
CATEGORIES = {"Education": "27"}


class Stop(Exception):
    """A problem to tell the owner about in plain words."""


def read(path, mode="r"):
    with open(path, mode) as f:
        return f.read()


# ---------- what to upload ----------
def load_items(project):
    folder = os.path.join(ROOT, "projects", project)
    path = os.path.join(folder, "upload.json")
    if not os.path.exists(path):
        raise Stop(f"No {os.path.relpath(path, ROOT)} yet: write one first (copy another video's).")
    return folder, json.loads(read(path))


def find_file(name, folders):
    for folder in folders:
        path = os.path.join(folder, name)
        if os.path.exists(path):
            return path
    return None


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True).stdout.strip()
    return float(out) if out else None


def prepare(project, folder, plan, name):
    """The item with its files found and its description read, plus a list of problems."""
    item, problems = dict(plan["items"][name]), []
    places = [ROOT, os.path.join(SHARED, plan.get("shared_folder", project))]
    if "description_file" in item:
        item["description"] = read(os.path.join(folder, item["description_file"]))
    item["description"] = item.get("description", "").strip()
    item["tags"] = item.get("tags", [])

    title, text = item.get("title", ""), item["description"]
    if not title or len(title) > 100:
        problems.append(f"the title must be 1 to 100 characters (it has {len(title)})")
    if len(text.encode()) > 5000:
        problems.append(f"the description is over YouTube's 5,000 bytes ({len(text.encode())})")
    if re.search(r"[<>]", title + text):
        problems.append("YouTube refuses < and > in titles and descriptions")
    if sum(len(t) + (2 if " " in t else 0) + 1 for t in item["tags"]) > 500:
        problems.append("the tags are over 500 characters together")
    if not isinstance(item.get("synthetic"), bool):
        problems.append('"synthetic" (YouTube\'s altered-content question) must be true or false')
    if item.get("category") not in CATEGORIES:
        problems.append(f"unknown category {item.get('category')!r}")

    item["path"] = find_file(item["file"], places)
    if not item["path"]:
        problems.append(f"can't find {item['file']} (looked in the repo and the project's shared files)")
    else:
        item["seconds"] = duration(item["path"])
        if not item["seconds"]:
            problems.append(f"{item['file']} doesn't play: ffprobe can't read it")
        elif item.get("short") and item["seconds"] > 180:
            problems.append("a Short can be at most 3 minutes")
    if item.get("thumbnail"):
        item["thumbnail_path"] = find_file(item["thumbnail"], places)
        if not item["thumbnail_path"]:
            problems.append(f"can't find the thumbnail {item['thumbnail']}")
        elif os.path.getsize(item["thumbnail_path"]) > 2 * 1024 * 1024:
            problems.append("the thumbnail is over 2 MB")
    return item, problems


def check_approved(item):
    """The owner's yes must be to this exact file."""
    ok = item.get("approved") or {}
    if not (ok.get("words") and ok.get("on") and ok.get("sha256")):
        raise Stop("The owner hasn't approved the finished file (no \"approved\" in upload.json; see the top of this file).")
    digest = hashlib.sha256()
    with open(item["path"], "rb") as f:
        for piece in iter(lambda: f.read(CHUNK), b""):
            digest.update(piece)
    if digest.hexdigest() != ok["sha256"]:
        raise Stop("The file has changed since the owner approved it. Ask again.")


def publish_time(text, now=None):
    try:
        when = dt.datetime.fromisoformat(text)
    except ValueError:
        raise Stop(f"Can't read the date {text!r}. Write it like 2026-12-27T17:00+00:00.")
    if when.tzinfo is None:
        raise Stop("The date needs a time zone, for example +00:00 for the UK in winter.")
    if when < (now or dt.datetime.now(dt.timezone.utc)) + dt.timedelta(minutes=30):
        raise Stop("The publish time must be at least 30 minutes away, so YouTube can finish its checks.")
    return when.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def video_body(item, publish_at):
    status = {"privacyStatus": "private", "selfDeclaredMadeForKids": False,
              "containsSyntheticMedia": item["synthetic"], "embeddable": True, "publicStatsViewable": True}
    if publish_at:
        status["publishAt"] = publish_at
    return {"snippet": {"title": item["title"], "description": item["description"], "tags": item["tags"],
                        "categoryId": CATEGORIES[item["category"]], "defaultLanguage": "en",
                        "defaultAudioLanguage": "en"},
            "status": status,
            "paidProductPlacementDetails": {"hasPaidProductPlacement": False}}


def same_time(a, b):
    return bool(a and b) and dt.datetime.fromisoformat(a) == dt.datetime.fromisoformat(b)


def differences(asked, reply, live):
    """Settings YouTube has that aren't what we asked for. `reply` is its answer to the upload, `live` a fresh look."""
    wrong = []
    for part in ("snippet", "status", "paidProductPlacementDetails"):
        for name, want in asked[part].items():
            # YouTube only repeats the AI answer in its reply to the upload, never afterwards
            got = (reply if name == "containsSyntheticMedia" else live).get(part, {}).get(name)
            if name == "tags":
                ok = sorted(got or []) == sorted(want)
            elif name == "publishAt":
                ok = same_time(got, want)
            else:
                ok = got == want
            if not ok:
                wrong.append(f"{name}: asked for {str(want)[:80]!r}, YouTube has {str(got)[:80]!r}")
    return wrong


# ---------- talking to YouTube ----------
def handle_in_status():
    text = read(os.path.join(ROOT, "STATUS.md"))
    return re.search(r'^handle:\s*"?(@[\w.-]+)', text, re.M).group(1)


def key_name(handle):
    return "YOUTUBE_KEY_" + re.sub(r"[^A-Z0-9]", "", handle.upper())


def read_key(handle):
    raw = os.environ.get(key_name(handle), "").strip()
    if not raw:
        raise Stop(f"Not connected yet: {key_name(handle)} isn't set. The owner makes it on the HQ dashboard "
                   "(the channel's page, \"Connect YouTube uploads\") and saves it in the cloud environment.")
    try:
        data = json.loads(base64.urlsafe_b64decode(raw + "=" * (-len(raw) % 4)))
        return {k: data[k] for k in ("client_id", "client_secret", "refresh_token")}
    except (ValueError, KeyError, TypeError):
        raise Stop(f"{key_name(handle)} is damaged (perhaps only partly copied). Make a new one on the dashboard.")


def request(method, url, body=None, headers=None):
    """(status, headers, bytes). Error answers are returned, not raised."""
    req = urllib.request.Request(url, data=body, headers=headers or {}, method=method)
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return r.status, r.headers, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers, e.read()


def reason(raw):
    try:
        err = json.loads(raw)["error"]
        return err["message"] if isinstance(err, dict) else err
    except (ValueError, KeyError, TypeError):
        return raw[:200].decode(errors="replace")


class YouTube:
    def __init__(self, key):
        self.key, self.token, self.expires = key, None, 0

    def auth(self):
        if time.time() > self.expires - 120:
            body = urllib.parse.urlencode({**self.key, "grant_type": "refresh_token"}).encode()
            status, _, raw = request("POST", TOKEN_URL, body, {"Content-Type": "application/x-www-form-urlencoded"})
            if status != 200:
                raise Stop(f"Google refused the saved key ({reason(raw)}). Connect again on the dashboard.")
            data = json.loads(raw)
            self.token, self.expires = data["access_token"], time.time() + data["expires_in"]
        return {"Authorization": f"Bearer {self.token}"}

    def get(self, path, **params):
        status, _, raw = request("GET", f"{API}/youtube/v3/{path}?{urllib.parse.urlencode(params)}", headers=self.auth())
        if status != 200:
            raise Stop(f"YouTube refused ({status}): {reason(raw)}")
        return json.loads(raw)

    def channel(self):
        items = self.get("channels", part="snippet", mine="true").get("items", [])
        if not items:
            raise Stop("The Google sign-in has no YouTube channel. Connect again and pick the channel, not the account.")
        return items[0]["snippet"]

    def upload(self, path, body, say=print):
        """Sends the file in pieces, carrying on from where it stopped after a dropped connection."""
        size = os.path.getsize(path)
        status, headers, raw = request(
            "POST", f"{API}/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status,paidProductPlacementDetails", json.dumps(body).encode(),
            {**self.auth(), "Content-Type": "application/json; charset=UTF-8",
             "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)})
        if status != 200:
            raise Stop(f"YouTube refused the upload ({status}): {reason(raw)}")
        session, sent, tries, shown = headers["Location"], 0, 0, -1
        with open(path, "rb") as f:
            while True:
                try:
                    if tries:  # ask how much arrived before sending more
                        status, headers, raw = request("PUT", session, b"", {**self.auth(), "Content-Range": f"bytes */{size}"})
                    else:
                        f.seek(sent)
                        piece = f.read(CHUNK)
                        status, headers, raw = request("PUT", session, piece, {
                            **self.auth(), "Content-Type": "video/mp4",
                            "Content-Range": f"bytes {sent}-{sent + len(piece) - 1}/{size}"})
                except (urllib.error.URLError, OSError):
                    status = 0
                if status in (200, 201):
                    return json.loads(raw)
                if status == 308:
                    got = headers.get("Range")
                    sent, tries = int(got.rsplit("-", 1)[1]) + 1 if got else 0, 0
                    if sent * 10 // size > shown:
                        shown = sent * 10 // size
                        say(f"  {sent * 100 // size}% sent")
                elif status == 0 or status == 429 or status >= 500:
                    tries += 1
                    if tries > 8:
                        raise Stop("The upload kept failing. Before trying again, look in YouTube Studio: it may have arrived.")
                    time.sleep(min(2 ** tries, 60))
                else:
                    raise Stop(f"YouTube refused the upload ({status}): {reason(raw)}")

    def video(self, video_id):
        items = self.get("videos", part="snippet,status,paidProductPlacementDetails", id=video_id).get("items", [])
        if not items:
            raise Stop("YouTube doesn't list the video yet.")
        return items[0]

    def thumbnail(self, video_id, path):
        kind = "image/png" if path.endswith(".png") else "image/jpeg"
        status, _, raw = request("POST", f"{API}/upload/youtube/v3/thumbnails/set?uploadType=media&videoId={video_id}",
                                 read(path, "rb"), {**self.auth(), "Content-Type": kind})
        return None if status == 200 else f"{status}: {reason(raw)}"


# ---------- main ----------
def main(argv=None):
    ap = argparse.ArgumentParser(description="Check or upload a finished video (see the top of this file).")
    ap.add_argument("project")
    ap.add_argument("--item", help="which item in upload.json (needed with --go)")
    ap.add_argument("--go", action="store_true", help="really upload; only with the owner's OK")
    ap.add_argument("--private", action="store_true", help="upload as private")
    ap.add_argument("--publish-at", help="upload as scheduled, e.g. 2026-12-27T17:00+00:00")
    args = ap.parse_args(argv)

    folder, plan = load_items(args.project)
    if args.item and args.item not in plan["items"]:
        raise Stop(f"No item {args.item!r}. There is: {', '.join(plan['items'])}.")
    log_path = os.path.join(folder, "uploaded.json")
    log = json.loads(read(log_path)) if os.path.exists(log_path) else {}

    ready = {}
    for name in [args.item] if args.item else plan["items"]:
        item, problems = prepare(args.project, folder, plan, name)
        length = f"{int(item['seconds'] // 60)}:{int(item['seconds'] % 60):02d}" if item.get("seconds") else "?"
        state = f"already uploaded: {log[name]['url']}" if name in log else "PROBLEM" if problems else "ready"
        print(f"{name}: {state}\n  {item.get('title')} ({length})")
        for p in problems:
            print("  -", p)
        ready[name] = None if problems else item

    if not args.go:
        try:
            who = YouTube(read_key(handle_in_status())).channel()
            print(f"\nConnected to YouTube as {who['title']} ({who.get('customUrl', '')}). Nothing was uploaded.")
        except Stop as e:
            print(f"\n{e}\nNothing was uploaded.")
        return 0 if all(ready.values()) else 1

    if not args.item:
        raise Stop("Say which one with --item: one upload at a time.")
    if args.private == bool(args.publish_at):
        raise Stop("Choose --private or --publish-at (one of them).")
    if args.item in log:
        raise Stop(f"Already uploaded: {log[args.item]['url']}")
    item = ready[args.item]
    if not item:
        raise Stop("Fix the problems above first.")
    check_approved(item)
    publish_at = publish_time(args.publish_at) if args.publish_at else None

    handle = handle_in_status()
    yt = YouTube(read_key(handle))
    who = yt.channel()
    if who.get("customUrl", "").lower() != handle.lower():
        raise Stop(f"The key belongs to {who['title']} ({who.get('customUrl')}), not {handle}. Nothing was uploaded.")

    print(f"Uploading to {who['title']}, {'scheduled for ' + publish_at if publish_at else 'private'}…")
    body = video_body(item, publish_at)
    video = yt.upload(item["path"], body)
    # Written down before anything else can fail, so it can never go up twice.
    log[args.item] = {"id": video["id"], "url": f"https://youtu.be/{video['id']}", "title": item["title"],
                      "uploaded": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "publish_at": publish_at}
    with open(log_path, "w") as f:
        json.dump(log, f, indent=2, ensure_ascii=False)
        f.write("\n")

    print(f"Uploaded: {log[args.item]['url']}")
    problem = 0
    try:
        wrong = differences(body, video, yt.video(video["id"]))
        print("Settings read back from YouTube: all as asked." if not wrong else "NOT as asked, fix in YouTube Studio:")
        for line in wrong:
            print("  -", line)
        problem = bool(wrong)
    except (Stop, OSError) as e:
        print(f"Couldn't read the settings back ({e}): check them in YouTube Studio.")
        problem = 1
    if item.get("thumbnail_path"):
        error = yt.thumbnail(video["id"], item["thumbnail_path"])
        print("Thumbnail set." if not error else f"Thumbnail NOT set ({error}): add it in YouTube Studio.")
        problem = problem or bool(error)
    print(f"Check it: https://studio.youtube.com/video/{video['id']}/edit")
    print("Now commit uploaded.json and update STATUS.md.")
    return int(problem)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Stop as e:
        print(e)
        sys.exit(2)
