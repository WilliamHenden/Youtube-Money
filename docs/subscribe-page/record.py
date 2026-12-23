"""Record the subscribe-line options with the channel's narrator, exactly as the videos do.

Usage: .venv/bin/python docs/subscribe-page/record.py
Reads lines.json. Paid takes are kept in takes/ under the same key tts.py uses, so the picked one can be
copied into a project's voice-cache/ and never costs credits again. Writes listening copies to audio/, all at
the same loudness so none wins just by being louder.
"""
import hashlib, json, os, subprocess, sys
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../pipeline/voice"))
import engines, tts
from scipy.signal import resample_poly

os.makedirs(HERE + "/takes", exist_ok=True)
os.makedirs(HERE + "/audio", exist_ok=True)
eng = engines.make("elevenlabs", voice="GrVxA7Ub86nJH91Viyiv", model="eleven_v4")
for l in json.load(open(HERE + "/lines.json")):
    key = hashlib.sha1(f"{eng.id}|{l['say']}".encode()).hexdigest()[:16]
    kept = f"{HERE}/takes/{key}.flac"
    if not os.path.exists(kept):
        x, sr = eng.synth(l["say"])
        sf.write(kept, x, sr, format="FLAC", subtype="PCM_16")
    x, sr = sf.read(kept, dtype="float32")
    x = resample_poly(x, tts.OUT_SR, sr).astype("float32")
    y = tts.polish_voice(x, HERE + "/audio", target_lufs=-17.0)
    wav = f"{HERE}/audio/{l['id']}.wav"
    sf.write(wav, y, tts.OUT_SR)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", wav, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "44100", "-b:a", "128k", wav[:-3] + "mp3"], check=True)
    os.remove(wav)
    heard = tts.hear(x, tts.OUT_SR)
    print(l["id"], key, f"{len(x) / tts.OUT_SR:.1f}s", "heard:", " ".join(w for w, *_ in heard) if heard else "(no check)")
