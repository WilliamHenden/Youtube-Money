"""Builds the stock-footage and intro-sting picker page.
  python3 docs/picker-page/build.py <thumbs-dir> design/channel/sting/options <out.html>
thumbs-dir holds <pixabay-id>.jpg previews; stings-dir holds the levelled <name>.mp3 stings. Both are embedded in the page."""
import json, sys, os, base64, subprocess, html
HERE = os.path.dirname(os.path.abspath(__file__))
thumbs, stings, out = sys.argv[1:4]
p = json.load(open(os.path.join(HERE, "picks.json")))
def img(i):
    src = os.path.join(thumbs, f"{i}.jpg")
    b = subprocess.run(["convert", src, "-resize", "520x>", "-quality", "72", "jpg:-"], capture_output=True, check=True).stdout
    return "data:image/jpeg;base64," + base64.b64encode(b).decode()
def aud(n):
    return "data:audio/mpeg;base64," + base64.b64encode(open(os.path.join(stings, n + ".mp3"), "rb").read()).decode()
E = html.escape
parts = []
for n, s in enumerate(p["slots"], 1):
    cards = []
    for i, cap in s["opts"]:
        page = f"https://pixabay.com/{'videos' if s['kind']=='video' else 'photos'}/id-{i}/"
        watch = f'<a class="ext" href="{page}" target="_blank" rel="noopener">{"Watch the clip" if s["kind"]=="video" else "See full photo"} on Pixabay ↗</a>'
        cards.append(f'''<label class="card"><input type="radio" name="{s['id']}" id="{s['id']}-{i}" value="{i}">
<span class="frame"><img src="{img(i)}" alt="{E(cap)}" loading="lazy">{'<span class="tag">VIDEO</span>' if s['kind']=='video' else ''}</span>
<span class="cap">{E(cap)}</span></label><div class="under">{watch}</div>''')
    alt = s.get("alt")
    extra = f'<label class="chip"><input type="radio" name="{s["id"]}" id="{s["id"]}-alt" value="alt"><span>{E(alt)}</span></label>' if alt else ""
    parts.append(f'''<section id="{s['id']}" class="slot"><div class="sec-head"><span class="eyebrow">Slot {n} of {len(p['slots'])} · {E(s['where'])}</span>
<p class="line">“{E(s['line'])}”</p><p class="help">{E(s['want'])}</p></div>
<div class="cards">{''.join(f'<div class="opt">{c}</div>' for c in cards)}</div>
<div class="chips">{extra}<label class="chip"><input type="radio" name="{s['id']}" id="{s['id']}-none" value="none"><span>None of these: search again</span></label></div>
<input type="text" id="{s['id']}-note" data-note="{s['id']}" placeholder="Optional note, e.g. search for something else"></section>''')
sting_rows = []
GROUPS = {"A1": "ElevenLabs, style A: piano, strings, bell (60 credits each)", "B1": "ElevenLabs, style B: piano, brass, chime (60 credits each)"}
for name, code, title, desc in p["stings"]:
    if code in GROUPS: sting_rows.append(f'<div class="group">{GROUPS[code]}</div>')
    sting_rows.append(f'''<div class="sting"><button type="button" class="play" data-a="a-{code}" aria-label="Play {code}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg></button>
<audio id="a-{code}" preload="none" src="{aud(name)}"></audio>
<label class="sting-pick"><input type="radio" name="sting" id="sting-{code}" value="{code}"><span class="code">{code}</span><span class="st"><b>{E(title)}</b><small>{E(desc)}</small></span></label></div>''')
tpl = open(os.path.join(HERE, "template.html")).read()
page = (tpl.replace("{{SLOTS}}", "\n".join(parts)).replace("{{STINGS}}", "\n".join(sting_rows))
        .replace("{{DOC}}", p["doc"]).replace("{{SLOTIDS}}", json.dumps([s["id"] for s in p["slots"]]))
        .replace("{{TODO}}", json.dumps([[s["id"], s["where"]] for s in p["slots"]])))
open(out, "w").write(page)
print(out, round(len(page) / 1e6, 2), "MB")
