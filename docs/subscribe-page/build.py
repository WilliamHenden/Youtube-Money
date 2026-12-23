"""Fill template.html with the recorded lines and write index.html. Run record.py first."""
import base64, json, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
data = []
for l in json.load(open(HERE + "/lines.json")):
    mp3 = f"{HERE}/audio/{l['id']}.mp3"
    secs = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3]))
    src = "data:audio/mpeg;base64," + base64.b64encode(open(mp3, "rb").read()).decode()
    data.append({**l, "secs": round(secs), "src": src})
html = open(HERE + "/template.html").read().replace("/*DATA*/", json.dumps(data))
open(HERE + "/index.html", "w").write(html)
