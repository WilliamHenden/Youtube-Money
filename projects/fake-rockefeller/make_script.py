"""Builds script.json for the listening copy (voice only) straight from brief.md, so the words can't differ.

Each paragraph is a scene and each line is one sentence, with very short sentences joined to the next one.
Keep the same line splits when the storyboard is added: then the recorded voice is reused and costs nothing.
"""
import json, os, re
D = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(D, "brief.md")).read()
t = re.search(r"^## 3\. Script.*?\n(.*?)^## 4\.", t, re.S | re.M).group(1)
scenes, sec = [], ""
for p in [x.strip() for x in re.split(r"\n\s*\n", t) if x.strip()]:
    if p.startswith("### "):
        sec = re.sub(r"\W+", "-", p[4:].lower()).strip("-")
        n = 0
        if sec == "intro-sting":
            scenes.append({"id": "ident", "template": "placeholder", "hold": 3.2})
        continue
    if not re.match(r'[A-Z"]', p):
        continue  # stage directions
    beat = "`[beat]`" in p
    p = p.replace("`[beat]`", "").strip()
    sents = re.findall(r'.+?[.!?]"?(?=\s+[A-Z"]|$)', p)
    assert re.sub(r"\s", "", "".join(sents)) == re.sub(r"\s", "", p), p
    lines, cur = [], ""
    for s in sents:
        cur = (cur + " " + s.strip()).strip()
        if len(cur.split()) >= 9:
            lines.append({"say": cur}); cur = ""
    if cur:
        if lines:
            lines[-1]["say"] += " " + cur
        else:
            lines.append({"say": cur})
    if beat:
        lines[-1]["beat"] = 1.2
    n += 1
    scenes.append({"id": f"{sec}-{n}", "template": "placeholder", "lines": lines})
json.dump({"id": "fake-rockefeller", "title": "The Fake Rockefeller's Deadly Secret", "channel": "MONEY STORIES FOREVER",
           "status": "Listening copy of script draft 1 (voice only). Not approved yet.",
           "voice": {"engine": "elevenlabs", "voice": "GrVxA7Ub86nJH91Viyiv", "model": "eleven_v4", "pace": 1.08},
           "pauses": {"line": 0.32, "scene": 0.55, "beat": 1.2}, "leadIn": 0.5, "tail": 1.0, "scenes": scenes},
          open(os.path.join(D, "script.json"), "w"), indent=1, ensure_ascii=False)
L = [l["say"] for s in scenes for l in s.get("lines", [])]
print(len(scenes), "scenes", len(L), "lines", sum(len(x.split()) for x in L), "words", sum(map(len, L)), "characters")
