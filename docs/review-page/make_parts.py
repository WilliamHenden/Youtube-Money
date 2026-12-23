"""Web-sized copies of a finished video for the owner's review page.

Usage: python3 docs/review-page/make_parts.py <video.mp4> <output folder>
Writes part-1.mp4, part-2.mp4... (each under the page's 32 MB limit, cut where the narration pauses),
poster.jpg, and prints the "seconds" and the parts' lengths for the video's entry. See README.md here.
"""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

PART = 95  # aim for this many seconds a part: at most about 25 MB at the rate below
LIMIT = 32 * 1024 * 1024


def probe(path, entries):
    return subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", entries, "-of", "csv=p=0", path],
                          capture_output=True, text=True, check=True).stdout.strip().rstrip(",")


def pauses(path):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-vn", "-af", "silencedetect=n=-38dB:d=0.25", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    return [(a + b) / 2 for a, b in zip(starts, ends)]


def main(src, folder):
    os.makedirs(folder, exist_ok=True)
    total = float(probe(src, "format=duration"))
    width, height = map(int, probe(src, "stream=width,height").split(","))
    cuts = [0.0]
    if total > PART * 1.3:
        quiet, n = pauses(src), round(total / PART + 0.3)
        for i in range(1, n):
            want = total * i / n
            near = [q for q in quiet if abs(q - want) < 12]
            cuts.append(min(near, key=lambda q: abs(q - want)) if near else want)
    cuts.append(total)

    size, rate = ("720:-2", "5M") if height > width else ("-2:720", "2M")

    def encode(i):
        out = os.path.join(folder, f"part-{i + 1}.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{cuts[i]:.3f}", "-i", src, "-t", f"{cuts[i + 1] - cuts[i]:.3f}",
                        "-vf", f"scale={size}", "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-maxrate", rate, "-bufsize", rate,
                        "-profile:v", "high", "-pix_fmt", "yuv420p", "-g", "60", "-c:a", "aac", "-b:a", "128k",
                        "-map_metadata", "-1", "-movflags", "+faststart", out], check=True)
        if os.path.getsize(out) > LIMIT:
            sys.exit(f"{out} is over 32 MB: lower PART and run again.")
        return {"file": out, "seconds": round(float(probe(out, "format=duration")), 2)}

    with ThreadPoolExecutor(2) as pool:
        parts = list(pool.map(encode, range(len(cuts) - 1)))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "0.8", "-i", src, "-frames:v", "1", "-vf", f"scale={size}", "-q:v", "4",
                    os.path.join(folder, "poster.jpg")], check=True)
    print(json.dumps({"seconds": round(total, 1), "parts": parts}, indent=2))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
