"""Compares voices for the long videos on the same passage of the Pepsi script. Usage: .venv/bin/python projects/voice-compare/make.py OUT_DIR
Writes OUT_DIR/NAME.wav. Recordings are cached in voice-cache/, so a repeat is free. James comes from Pepsi's own recordings."""
import json, os, shutil, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(H, "../pepsi-riots"); R = os.path.join(H, "../..")
VOICES = {"james": "GrVxA7Ub86nJH91Viyiv", "nathaniel": "z7i51AlFqQJ8JzM16o7e", "frederick": "j9jfwdrw7BRfcR43Qohk", "jack": "xPJ01HVyAnwIcYIyG50D"}
s = json.load(open(P + "/script.json")); by = {c["id"]: c for c in s["scenes"]}
json.dump({"id": "voice-compare", "title": "Voices for the long videos, compared", "voice": s["voice"], "pauses": s["pauses"], "leadIn": .1, "tail": .4, "scenes": [by["t-dreams"], by["g-days"]]}, open(H + "/script.json", "w"), indent=1)
os.makedirs(H + "/build/voice-cache", exist_ok=True); os.makedirs(sys.argv[1], exist_ok=True)
for f in os.listdir(P + "/voice-cache"):
    shutil.copy(f"{P}/voice-cache/{f}", H + "/build/voice-cache/"); d = H + "/build/voice-cache/" + f[:-5] + ".wav"
    if not os.path.exists(d): subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", d[:-4] + ".flac", d], check=True)
for n, v in VOICES.items():
    subprocess.run([R + "/.venv/bin/python", R + "/pipeline/voice/tts.py", "voice-compare", "--voice", v, "--no-listen"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", H + "/build/full/narration.wav", "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000", f"{sys.argv[1]}/{n}.wav"], check=True)
