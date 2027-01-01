#!/usr/bin/env python3
"""The channel's private YouTube analytics: who watches, where from, and where they leave. Read-only.

  python3 tools/yt_stats.py                 every video, side by side, then the whole channel's audience
  python3 tools/yt_stats.py singapore       one video in detail (words from its title, or its id)
  add --from 2026-12-01 --to 2026-12-31 for other dates (default: everything so far)

Uses the same key as tools/yt_upload.py (YOUTUBE_KEY_MONEYSTORIESFOREVER). Its "view" permission already
covers analytics (checked 1 January 2027), so the owner has nothing to connect.

Reading the numbers:
- YouTube runs about two or three days behind, and the last days it shows can still grow.
- Not available here: impressions and how many people clicked the thumbnail (YouTube Studio, Reach tab).
- Ages and countries leave out small groups, so they don't add up to every viewer.
- "Homepage and feeds" is YouTube's own "Browse features": YouTube chose to show the video to people.
- "Against similar videos" is YouTube's 0 to 1 score for keeping viewers, compared with videos of about the
  same length: 0.5 is typical, lower is worse.
"""
import argparse
import datetime as dt
import json
import sys
import urllib.parse

from yt_upload import Stop, YouTube, handle_in_status, read_key, reason, request

REPORTS = "https://youtubeanalytics.googleapis.com/v2/reports"
SOURCES = {"SUBSCRIBER": "Homepage and feeds", "RELATED_VIDEO": "Suggested beside other videos", "YT_SEARCH": "YouTube search",
           "SHORTS": "Shorts feed", "YT_CHANNEL": "Channel page", "EXT_URL": "Other websites", "NO_LINK_OTHER": "Direct or unknown",
           "END_SCREEN": "End screens", "YT_OTHER_PAGE": "Other YouTube pages", "NOTIFICATION": "Notifications",
           "PLAYLIST": "Playlists", "HASHTAGS": "Hashtags", "SOUND_PAGE": "Sound pages"}
BASIC = "views,averageViewDuration,averageViewPercentage,subscribersGained"


class Stats(YouTube):
    def report(self, metrics, start, end, dimensions=None, video=None, **more):
        params = {"ids": "channel==MINE", "startDate": start, "endDate": end, "metrics": metrics, **more}
        if dimensions:
            params["dimensions"] = dimensions
        if video:
            params["filters"] = f"video=={video}"
        status, _, raw = request("GET", f"{REPORTS}?{urllib.parse.urlencode(params)}", headers=self.auth())
        if status != 200:
            raise Stop(f"YouTube Analytics refused ({status}): {reason(raw)}")
        return json.loads(raw).get("rows") or []

    def videos(self):
        """[{id, title, seconds, public}] for every video on the channel, newest first."""
        uploads = self.get("channels", part="contentDetails", mine="true")["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
        ids, page = [], ""
        while page is not None:
            got = self.get("playlistItems", part="contentDetails", playlistId=uploads, maxResults=50, **({"pageToken": page} if page else {}))
            ids += [i["contentDetails"]["videoId"] for i in got["items"]]
            page = got.get("nextPageToken")
        out = []
        for n in range(0, len(ids), 50):
            for v in self.get("videos", part="snippet,status,contentDetails", id=",".join(ids[n:n + 50]))["items"]:
                out.append({"id": v["id"], "title": v["snippet"]["title"], "seconds": seconds(v["contentDetails"]["duration"]),
                            "public": v["status"]["privacyStatus"] == "public"})
        return out


def seconds(text):
    """PT9M25S as 565."""
    total, number = 0, ""
    for c in text.split("T")[-1]:
        if c.isdigit():
            number += c
        else:
            total, number = total + int(number) * {"H": 3600, "M": 60, "S": 1}[c], ""
    return total


def clock(s):
    return f"{int(s) // 60}:{int(s) % 60:02d}"


def at(curve, length, second):
    """(share still watching, score against similar videos) at a moment; the nearest of YouTube's 100 steps."""
    row = min(curve, key=lambda r: abs(r[0] * length - second))
    return row[1], row[2]


def find(videos, words):
    hits = [v for v in videos if v["id"] == words] or [v for v in videos if words.lower() in v["title"].lower()]
    hits = [v for v in hits if v["seconds"] > 180] or hits  # "singapore" means the full video, not its Shorts
    if len(hits) != 1:
        raise Stop(f"{len(hits)} videos match {words!r}: " + "; ".join(f"{v['id']} {v['title']}" for v in hits or videos))
    return hits[0]


def shares(title, rows, total, names=None, top=8):
    """Each row as a share of ALL views, so groups YouTube hides can't make the others look bigger."""
    rows = sorted((r for r in rows if r[1]), key=lambda r: -r[1])
    if not rows:
        return print(f"\n{title}: not enough viewers yet for YouTube to say")
    print(f"\n{title}")
    hidden = total - sum(r[1] for r in rows)
    for name, n in [((names or {}).get(r[0], r[0]), r[1]) for r in rows[:top]] + ([("(not shown by YouTube)", hidden)] if hidden > 0 else []):
        print(f"  {name:32}{n:>7}  {100 * n / total:5.1f}%")


def percents(title, rows):
    print(f"\n{title}: " + (", ".join(f"{r[0].removeprefix('age').replace('65-', '65+')} {r[1]}%" for r in rows)
                            or "not enough viewers yet for YouTube to say"))


def audience(yt, when, video=None):
    total = yt.report("views", *when, video=video)[0][0]
    shares("Countries", yt.report("views", *when, "country", video), total)
    percents("Ages", yt.report("viewerPercentage", *when, "ageGroup", video))
    percents("Gender", yt.report("viewerPercentage", *when, "gender", video))
    shares("How they found it", yt.report("views", *when, "insightTrafficSourceType", video), total, SOURCES)
    shares("Watched on", yt.report("views", *when, "deviceType", video), total, {"TV": "TV", "MOBILE": "Phone", "DESKTOP": "Computer", "TABLET": "Tablet"})


def main(argv=None):
    ap = argparse.ArgumentParser(description="The channel's private analytics (see the top of this file).")
    ap.add_argument("video", nargs="?", help="a video id, or words from its title")
    ap.add_argument("--from", dest="start", default="2026-11-01")
    ap.add_argument("--to", dest="end", default=dt.date.today().isoformat())
    args = ap.parse_args(argv)
    yt, when = Stats(read_key(handle_in_status())), (args.start, args.end)
    videos = yt.videos()

    if not args.video:
        rows = {r[0]: r[1:] for r in yt.report(BASIC, *when, "video", sort="-views", maxResults=200)}
        print(f"{'Views':>6} {'Watched':>8} {'Share':>6} {'Subs':>5}  Video")
        for v in sorted(videos, key=lambda v: (v["seconds"] <= 180, -rows.get(v["id"], [0])[0])):
            if v["public"]:
                views, watched, share, subs = rows.get(v["id"], [0, 0, 0, 0])
                print(f"{views:>6} {clock(watched):>8} {share:>5.0f}% {subs:>5}  {'Short: ' if v['seconds'] <= 180 else ''}{v['title']} ({clock(v['seconds'])}, {v['id']})")
        print("\nThe whole channel")
        audience(yt, when)
        return 0

    v = find(videos, args.video)
    print(f"{v['title']} ({clock(v['seconds'])}, {v['id']})")
    total = yt.report(BASIC + ",likes,comments,shares", *when, video=v["id"])
    if not total or not total[0][0]:
        raise Stop("No numbers yet: YouTube takes two or three days.")
    t = total[0]
    print(f"{t[0]} views, {clock(t[1])} watched on average ({t[2]:.0f}%), {t[3]} subscribers gained, {t[4]} likes, {t[5]} comments, {t[6]} shares")
    print("\nDay by day: " + ", ".join(f"{d[5:]} {n}" for d, n in yt.report("views", *when, "day", v["id"]) if n))
    audience(yt, when, v["id"])
    curve = yt.report("audienceWatchRatio,relativeRetentionPerformance", *when, "elapsedVideoTimeRatio", v["id"])
    if curve:
        print("\nStill watching (and score against similar videos, 0.5 is typical)")
        step = 30 if v["seconds"] > 180 else 5
        for s in range(step, v["seconds"], step):
            share, score = at(curve, v["seconds"], s)
            print(f"  {clock(s):>6} {100 * share:4.0f}%  {score:.2f}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Stop as e:
        print(e)
        sys.exit(2)
