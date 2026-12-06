"""Collects the credits a video owes into one block for the YouTube description.

  python pipeline/media/credits.py <project> [--cut NAME]   -> out/<name>-credits.txt

It lists every photo the cut actually shows (from each photo's licence record), the music track, and the sound
effects. Paste the block into the video description: CC BY material must be credited wherever the video is published.
"""
import sys, os, json

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def main():
    a = sys.argv[1:]
    project = a[0]
    cut = a[a.index("--cut") + 1] if "--cut" in a else "full"
    pdir = os.path.join(ROOT, "projects", project)
    tm = json.load(open(os.path.join(pdir, "build", cut, "timings.json")))
    script = json.load(open(os.path.join(pdir, "script.json")))
    used = []
    for s in tm["scenes"]:
        if s.get("template") not in ("photo", "clip"):
            continue
        shots = s["props"].get("shots") or [s["props"]]
        used += [sh.get("clip") or sh["photo"] for sh in shots]
    L = []
    if used:
        L.append("Photos and footage:")
        for key in dict.fromkeys(used):
            c = tm["photos"].get(key)
            if not c:
                raise SystemExit(f"The photo \"{key}\" has no licence record. Run: python pipeline/media/commons.py fetch {project}")
            L.append(f"- {c['title'].replace('File:', '')}: {c['credit']}. {c['page']}")
    mcfg = {**script.get("music", {}), **script.get("cuts", {}).get(cut, {}).get("music", {})}
    tracks = json.load(open(os.path.join(ROOT, "pipeline/audio/library/music/tracks.json")))
    names = [mcfg.get("track"), (mcfg.get("then") or {}).get("track")] + [p.get("track") for p in (mcfg.get("parts") or [])]
    played = [k for k in names if k and os.path.exists(os.path.join(ROOT, f"pipeline/audio/library/music/{k}.mp3"))]
    credited = [k for k in dict.fromkeys(played) if tracks.get(k, {}).get("credit")]  # music made for the channel needs no credit
    if credited:
        L += ["", "Music:"] + [f"- {tracks[k]['credit']}" for k in credited]
    srcs = " ".join(json.dumps(tm["photos"].get(k, {})) for k in used)
    if "Pixabay" in srcs:
        L += ["", "Stock footage and photos from Pixabay (pixabay.com)."]
    if "Pexels" in srcs:
        L += ["", "Stock footage and photos from Pexels (pexels.com)."]
    L += ["", "Sound effects: SFX Kit by Wyzowl (CC0, no credit required).", "Maps: made with Natural Earth (public domain)."]
    name = project if cut == "full" else f"{project}-{cut}"
    out = os.path.join(ROOT, "out", f"{name}-credits.txt")
    open(out, "w").write("\n".join(L) + "\n")
    print(f"credits: {out}")


if __name__ == "__main__":
    main()
