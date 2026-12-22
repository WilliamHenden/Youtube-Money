"""What is live on the channel right now, compared with STATUS.md.

Usage: python3 tools/live_check.py
Run it at the start of a session, and before telling the owner a video is or isn't out.
Reads the channel's public pages only (no key). YouTube wins: where STATUS.md disagrees, fix
STATUS.md without asking the owner. Public pages give rough ages for videos and none for
Shorts, so never turn them into exact dates. Exit code: 0 all agree, 1 differences,
2 couldn't read YouTube (then say "couldn't check", don't guess).
"""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Titles on a YouTube A/B test: other title -> the one STATUS.md uses. YouTube shows visitors either.
TEST_TITLES = {
    "Why Norway Has a $2.3 Trillion Fund and Britain Doesn't": "Norway's $2.3 Trillion Vs Britain's Nothing",
}
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36"


def norm(title):
    title = re.sub(r"(^|\s)#\w+", " ", title.lower())
    return re.sub(r"[^a-z0-9$]+", " ", title.replace("'", "").replace("’", "")).strip()


def find(obj, key):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == key:
                yield v
            else:
                yield from find(v, key)
    elif isinstance(obj, list):
        for v in obj:
            yield from find(v, key)


def page(handle, tab):
    url = f"https://www.youtube.com/{handle}/{tab}"
    html = subprocess.run(["curl", "-s", "-m", "30", "-L", "-H", "Accept-Language: en-GB", "-b", "SOCS=CAI",
                           "-H", f"User-Agent: {UA}", url], capture_output=True, text=True).stdout
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", html, re.S)
    if not m:
        print(f"Couldn't read {url}: live status unknown.")
        sys.exit(2)
    return json.loads(m.group(1))


def live(handle):
    out = []
    for v in find(page(handle, "videos"), "lockupViewModel"):
        meta = v.get("metadata", {}).get("lockupMetadataViewModel", {})
        parts = [p["text"]["content"] for row in find(meta, "metadataParts") for p in row if p.get("text")]
        out.append(("video", meta.get("title", {}).get("content", ""), " · ".join(parts)))
    for v in find(page(handle, "shorts"), "shortsLockupViewModel"):
        meta = v.get("overlayMetadata", {})
        out.append(("short", meta.get("primaryText", {}).get("content", ""), meta.get("secondaryText", {}).get("content", "")))
    return [(k, TEST_TITLES.get(t, t), info) for k, t, info in out if t]


def queue(text):
    body = text.split("## Video queue", 1)[1].split("\n## ", 1)[0]
    for stage, title in re.findall(r"^- ([a-z ]+): (.+)$", body, re.M):
        short = title.startswith("Short:")
        title = re.sub(r"^Short:\s*", "", title)
        yield stage, "short" if short else "video", re.sub(r"\s\([^()]*(\([^()]*\)[^()]*)*\)$", "", title)


def main():
    text = open(os.path.join(ROOT, "STATUS.md")).read()
    handle = re.search(r'^handle:\s*"?(@[\w.-]+)', text, re.M).group(1)
    found, listed, problems = live(handle), list(queue(text)), []
    if not found:
        print("YouTube returned no videos: live status unknown.")
        sys.exit(2)
    print(f"Live on {handle} now:")
    for kind, title, info in found:
        print(f"  {kind}: {title} ({info})")
        row = next((q for q in listed if q[1] == kind and norm(q[2]) == norm(title)), None)
        if not row:
            problems.append(f"live but not in STATUS.md under this title: {kind}: {title}")
        elif row[0] != "published":
            problems.append(f"live, but STATUS.md says '{row[0]}': {kind}: {title}")
    names = {(k, norm(t)) for k, t, _ in found}
    for stage, kind, title in listed:
        if stage == "published" and (kind, norm(title)) not in names:
            problems.append(f"STATUS.md says published, but not on the public page: {kind}: {title}")
    print("\nDifferences:" if problems else "\nSTATUS.md agrees with YouTube.")
    for p in problems:
        print("  -", p)
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
