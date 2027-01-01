"""Speeds a voice take up a little without changing its pitch (free). Usage: quicken.py NAME TARGET_SECONDS  -> build/penny-NAME-q; quicken.py wish1 38.5 -> build/wish1-q"""
import json, os, shutil, subprocess, sys
name, target = sys.argv[1], float(sys.argv[2]); a = f"build/{name}" if name.startswith(("wish", "dollar")) else f"build/penny-{name}"; b = a + "-q"
os.makedirs(b, exist_ok=True); t = json.load(open(a + "/timings.json")); k = t["duration"] / target
TIMES = {"duration", "start", "end", "firstWord", "lastWord"}
def fix(x, key=None):
    if isinstance(x, dict): return {q: ({c: v / k for c, v in w.items()} if q == "cues" else fix(w, q)) for q, w in x.items()}
    if isinstance(x, list): return [fix(w) for w in x]
    return x / k if key in TIMES and isinstance(x, (int, float)) else x
json.dump(fix(t), open(b + "/timings.json", "w"), ensure_ascii=False)
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", a + "/narration.wav", "-af", f"atempo={k:.5f}", b + "/narration.wav"], check=True); print(name, f"{k:.2f}x")
