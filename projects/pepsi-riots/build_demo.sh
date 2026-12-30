#!/usr/bin/env bash
# The silent sample of the opening (cut "demo"): captions, music and graphics, no voice, no credits used.
# Kokoro (free, on this machine) only times the captions; its voice is then muted before the sound is mixed.
#   projects/pepsi-riots/build_demo.sh            words, timing and sound (check stills after this)
#   projects/pepsi-riots/build_demo.sh --render   the half-resolution video, out/pepsi-riots-demo.mp4
set -euo pipefail
cd "$(dirname "$0")/../.."
if [ "${1:-}" != "--render" ]; then
  pipeline/build.sh pepsi-riots --cut demo --no-render
  .venv/bin/python - <<'PY'
import json, soundfile as sf
b = "projects/pepsi-riots/build/demo/"
x, sr = sf.read(b + "narration.wav"); sf.write(b + "narration.wav", x * 0, sr, subtype="PCM_16")
m = json.load(open("projects/pepsi-riots/script.json"))["music"]; m["underVoice"] = 4
json.dump(m, open(b + "music-only.json", "w"))
PY
  .venv/bin/python pipeline/audio/director.py pepsi-riots --cut demo --music projects/pepsi-riots/build/demo/music-only.json --out projects/pepsi-riots/build/demo/audio.wav
else
  (cd pipeline/video && node scripts/render.mjs pepsi-riots --cut demo --scale 0.5)
  pipeline/master.sh pepsi-riots-demo
fi
