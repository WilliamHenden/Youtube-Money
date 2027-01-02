#!/usr/bin/env python3
"""Standards check: tests a script or a built video against the channel's written rules
(docs/05-production-standards.md and docs/13-script-playbook.md), so the owner doesn't have to.

  pipeline/check.py <project>                 the script in projects/<id>/brief.md (script stage)
  pipeline/check.py <project> --built [--cut] the storyboard and timings after a build (build.sh runs this)

Prints PASS / WARN / FAIL lines. Exit code 1 if anything FAILs. It never changes a file.
Rules it can't judge (is the story good? is a fact true?) stay with the owner and the fact check.
"""
import argparse, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# docs/13 section 5: phrases that give a script away. Lower-case; matched on word boundaries.
BANNED = [
    "here's the thing", "here's the strange part", "that said", "it's important to note", "let that sink in",
    "fast forward to", "fast-forward to", "little did they know", "you won't believe", "in today's video",
    "stop scrolling", "what happened next", "delve", "dive into", "game-changer", "game changer", "supercharge",
    "changed everything", "something remarkable", "as you can see", "this chart shows",
    "quietly", "add it all up", "add it up",
]
ONE_WORD_Q = re.compile(r"(?:^|[.!?]\s+)(?:The|And the|So the)?\s*\w+\?(?=\s|$)")
NUMBER_WORDS = re.compile(r"\b(hundred|thousand|million|billion|trillion|percent|nineteen|twenty|eighteen|seventeen)\b", re.I)
# Finance jargon a general viewer may not know (owner, 5 Dec 2026). Listed, not failed: each must be
# explained in plain words the first time it's said, or swapped for a plain word.
JARGON = ["securities", "security", "default", "deficit", "fiscal", "monetary", "yield", "liquidity",
          "central bank", "reserves", "sovereign", "gdp", "bond", "treasury", "trust fund", "inflation",
          "interest rate", "credit rating", "quantitative easing", "dividend", "equity", "portfolio"]
SUBSCRIBE_LINE = "If you're enjoying this, you could always subscribe. It'll be the cheapest thing you do all day."
PHOTO_MAX = 7.5     # seconds a still may stay on screen (owner, 3 Dec 2026: "about 7 seconds")
PHOTO_FAIL = 10.0   # over this it is a clear breach (the Norway review: 15-25 s stills)
REPEAT_GAP = 60.0  # seconds before the same clip or photo may be seen again
SCENE_MAX = 20.0    # any single picture longer than this is flagged
WORDS_MIN, WORDS_MAX = 1330, 1550   # docs/13 section 7: 8 minutes is the advert floor

results = []
def out(level, msg):
    results.append(level)
    print(f"  {level:<4}  {msg}")


def sentences(text):
    return [s for s in re.split(r"(?<=[.?!])\s+", text.strip()) if s]


def check_words(paras, label, long_form=True):
    outro_rule = long_form
    """Checks on the spoken words alone. paras: list of (section, text)."""
    text = " ".join(t for _, t in paras)
    sents = sentences(text)
    words = len(text.split())
    if long_form:
        lvl = "PASS" if WORDS_MIN <= words <= WORDS_MAX else "WARN"
        out(lvl, f"Length: {words} words (aim {WORDS_MIN} to {WORDS_MAX}, about 8 to 9 minutes)")
    lens = [len(s.split()) for s in sents]
    long = [s for s in sents if len(s.split()) > 30]
    out("PASS" if not long else "WARN", f"Sentence length: average {sum(lens)/max(1,len(lens)):.1f} words, {len(long)} over 30"
        + "".join(f"\n          > {s[:100]}" for s in long))
    low = text.lower()
    hits = [p for p in BANNED if re.search(r"(?<![\w'])" + re.escape(p) + r"(?![\w'])", low)]
    out("PASS" if not hits else "FAIL", "Banned phrases (docs/13 section 5): " + (", ".join(hits) if hits else "none"))
    dashes = [s for s in sents if " - " in s or "—" in s or " – " in s]
    out("PASS" if not dashes else "WARN", f"Dashes used as pauses: {len(dashes)}" + "".join(f"\n          > {s[:100]}" for s in dashes))
    found = [j for j in JARGON if re.search(r"\b" + re.escape(j) + r"s?\b", low)]
    if found:
        out("WARN", "Jargon: check each is explained the first time it's said: " + ", ".join(found))
    one = [m.group(0).strip() for m in ONE_WORD_Q.finditer(text)]
    out("PASS" if not one else "FAIL", "One-word rhetorical questions: " + (", ".join(one) if one else "none"))
    # Questions: the question -> beat device at most twice (owner, 1 Dec 2026). The outro's tease doesn't count.
    story = [(sec, t) for sec, t in paras if not sec.lower().startswith("outro")]
    qs = [s for _, t in story for s in sentences(t) if s.endswith("?")]
    out("PASS" if len(qs) <= 2 else "FAIL", f"Questions in the story: {len(qs)} (2 at most)" + "".join(f"\n          > {q}" for q in qs))
    if qs:
        first = set(re.findall(r"[a-z']+", qs[0].lower())) - {"so", "how", "did", "the", "a", "of", "it", "to", "on", "does", "with", "end", "up", "get", "away"}
        rep = [q for q in qs[1:] if len(first & set(re.findall(r"[a-z']+", q.lower()))) >= max(2, len(first) // 2)]
        out("PASS" if not rep else "FAIL", "The opening question is never asked again" + "".join(f"\n          > {q}" for q in rep))
    # Chapter announcements (owner, 1 Dec 2026: one continuous story).
    chap = [s for s in sents if re.match(r"(part|chapter) (one|two|three|four|\d)\b", s.lower())]
    out("PASS" if not chap else "FAIL", "No chapter announcements" + "".join(f"\n          > {s}" for s in chap))
    # No forced lesson (owner, 2 Jan 2027).
    les = [s for s in sents if re.search(r"\b(there's|here's) (a|the|one) lesson\b|\blesson (in (it|this|that)|for (you|us|the rest))", s.lower())]
    out("PASS" if not les else "WARN", "No forced lesson for the viewer (docs/13 section 1)" + "".join(f"\n          > {s}" for s in les))
    # No spoken ask mid-video (owner, 1 Jan 2027): a small silent sign instead. A warning, because earlier videos have one.
    if outro_rule:
        out("PASS" if SUBSCRIBE_LINE.lower() not in low else "WARN", "No spoken subscribe ask mid-video (docs/05 section 5: a silent sign instead)")
    # Separate outro (owner, 3 Dec 2026). Long videos only; a Short loops instead.
    if not outro_rule:
        return
    outro = " ".join(t for sec, t in paras if sec.lower().startswith("outro"))
    # The channel's fixed ending (owner, 5 Dec 2026). The Norway video, made before, used "Next time on…".
    ok = outro.startswith("Thanks for watching.") and ("Subscribe to keep up with the latest money stories." in outro
                                                      or "Next time on Money Stories Forever:" in outro)
    out("PASS" if ok else "FAIL", "Outro: \"Thanks for watching.\", a beat, then \"Subscribe to keep up with the latest money stories.\"")


def brief_paras(path):
    """The spoken script from a brief: the '## 3. Script…' section, minus headings, stage notes and [beat] lines."""
    md = open(path, encoding="utf-8").read()
    m = re.search(r"^## \d+\. Script[^\n]*\n(.*?)(?=^## )", md, re.S | re.M)
    if not m:
        sys.exit(f"no '## N. Script…' section in {path}")
    paras, sec = [], ""
    for line in m.group(1).splitlines():
        line = line.strip()
        if line.startswith("### "):
            sec = line[4:]
        elif line and not line.startswith(("*", "`", "|", "#")):
            if "subscrib" in sec.lower() or "sting" in sec.lower():
                continue
            paras.append((sec, line.replace("`[beat]`", "").strip()))
    return paras


def check_built(pid, cut):
    script = json.load(open(os.path.join(ROOT, "projects", pid, "script.json"), encoding="utf-8"))
    if cut == "full":
        out("PASS" if any("subscribeSign" in s for s in script["scenes"]) else "WARN", "Silent Subscribe sign on one scene (subscribeSign)")
    tpath = os.path.join(ROOT, "projects", pid, "build", cut, "timings.json")
    if not os.path.exists(tpath):
        sys.exit(f"no timings for cut '{cut}': build it first (pipeline/build.sh {pid} --cut {cut} --no-render)")
    t = json.load(open(tpath, encoding="utf-8"))
    cues = t.get("cues", {})
    tall = t.get("format") == "tall"
    print(f"Built check: {pid} / {cut}  ({t['duration']:.1f} s, {len(t['scenes'])} scenes)")

    # Stills: no photo held more than about 7 seconds; long scenes should move through shots.
    long_stills, long_scenes = [], []
    for sc in t["scenes"]:
        dur = sc["end"] - sc["start"]
        p = sc.get("props", {})
        if sc.get("template") == "photo":
            shots = p.get("shots") or [{"photo": p.get("photo")}]
            starts = [sc["start"]] + [cues.get(s.get("cue"), sc["start"]) for s in shots[1:]]
            ends = starts[1:] + [sc["end"]]
            for s, a, b in zip(shots, starts, ends):
                if "photo" in s and b - a > PHOTO_MAX:
                    long_stills.append(f"{sc['id']}: photo '{s['photo']}' held {b - a:.1f} s")
        elif dur > SCENE_MAX and sc.get("template") not in ("end",):
            long_scenes.append(f"{sc['id']} ({sc.get('template')}): {dur:.1f} s on one picture")
    worst = max([float(re.search(r"held ([\d.]+)", x).group(1)) for x in long_stills] or [0])
    out("PASS" if not long_stills else ("FAIL" if worst > PHOTO_FAIL else "WARN"), f"No still held over about 7 s (use 'shots', footage first)"
        + "".join(f"\n          > {x}" for x in long_stills))
    out("PASS" if not long_scenes else "WARN", f"No scene over {SCENE_MAX:.0f} s without a change of picture"
        + "".join(f"\n          > {x}" for x in long_scenes))

    # Footage over photos (owner, 3 Dec 2026).
    n_clip = sum(1 for sc in t["scenes"] if sc.get("template") == "clip" or any("clip" in s for s in sc.get("props", {}).get("shots", [])))
    n_photo = sum(1 for sc in t["scenes"] if sc.get("template") == "photo" and not any("clip" in s for s in sc.get("props", {}).get("shots", [])))
    if not tall:
        out("PASS" if n_clip >= n_photo else "WARN", f"Footage over photos: {n_clip} scenes with footage, {n_photo} with stills only")

    # Never cut away from a clip or photo and back to it (owner, 23 Dec 2026): it looks like the footage ran out.
    seq = []   # (picture or None for a coded graphic, start, end)
    for sc in t["scenes"]:
        p = sc.get("props", {})
        shots = p.get("shots") or ([p] if p.get("clip") or p.get("photo") else [{}])
        starts = [sc["start"]] + [cues.get(s.get("cue"), sc["start"]) for s in shots[1:]]
        for s, a, b in zip(shots, starts, starts[1:] + [sc["end"]]):
            pic = s.get("clip") or s.get("photo")
            if pic and seq and seq[-1][0] == pic:
                seq[-1] = (pic, seq[-1][1], b)
            else:
                seq.append((pic, a, b))
    mmss = lambda x: f"{int(x) // 60}:{int(x) % 60:02d}"
    back, soon, last = [], [], {}
    for i, (pic, a, b) in enumerate(seq):
        if pic and pic in last:
            j = last[pic]
            line = f"'{pic}' at {mmss(seq[j][1])} comes back at {mmss(a)}"
            if a - seq[j][2] < REPEAT_GAP:
                (back if any(x[0] for x in seq[j + 1:i]) else soon).append(line)
        if pic:
            last[pic] = i
    out("FAIL" if back else ("WARN" if soon else "PASS"), f"No clip or photo comes back within {REPEAT_GAP:.0f} s of cutting away from it"
        + "".join(f"\n          > {x} (other footage in between)" for x in back) + "".join(f"\n          > {x} (only graphics in between)" for x in soon))

    # No chapters / part cards (owner, 1 Dec 2026).
    cards = [sc["id"] for sc in t["scenes"] if sc.get("template") in ("part", "chapter")]
    out("PASS" if not cards else "FAIL", "No part cards" + (": " + ", ".join(cards) if cards else ""))

    # Captions use digits: a caption chunk whose spoken words hold a number word should show a digit.
    bad = []
    for ln in t.get("lines", []):
        for ch in ln.get("chunks", []):
            show = ch.get("show", "")
            if NUMBER_WORDS.search(show) and not re.search(r"\d", show):
                bad.append(show)
    out("PASS" if not bad else "WARN", f"Captions show numbers as digits ({len(bad)} to check)" + "".join(f"\n          > {b[:90]}" for b in bad[:8]))

    # Placeholders left in.
    ph = [sc["id"] for sc in t["scenes"] if sc.get("template") == "placeholder"]
    out("PASS" if not ph else "WARN", "No placeholder scenes left" + (": " + ", ".join(ph) if ph else ""))

    # Words: the cut's own narration.
    paras = []
    for ln in t.get("lines", []):
        sec = "outro" if ln["scene"] in ("end",) else ln["scene"]
        paras.append((sec, re.sub(r"\s+", " ", ln["text"]).strip()))
    if tall:
        out("PASS" if t["duration"] <= 59.5 else "FAIL", f"Short is under 60 s ({t['duration']:.1f} s)")
        check_words(paras, cut, long_form=False)
    else:
        out("PASS" if t["duration"] >= 480 else "WARN", f"Long enough for mid-video adverts ({t['duration']/60:.1f} min, 8 at least)")
        check_words(paras, cut)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--built", action="store_true", help="check the built storyboard and timings instead of the brief")
    ap.add_argument("--cut", default="full")
    a = ap.parse_args()
    if a.built:
        check_built(a.project, a.cut)
    else:
        path = os.path.join(ROOT, "projects", a.project, "brief.md")
        print(f"Script check: {path}")
        check_words(brief_paras(path), a.project)
    desc = os.path.join(ROOT, "projects", a.project, "description.txt")
    if os.path.exists(desc):   # YouTube refuses descriptions over 5,000 characters (Dubai, 16 Dec 2026)
        n = len(open(desc, encoding="utf-8").read().rstrip("\n"))
        out("FAIL" if n > 5000 else ("WARN" if n > 4900 else "PASS"), f"description.txt is {n:,} characters (YouTube's limit is 5,000)")
    f, w = results.count("FAIL"), results.count("WARN")
    print(f"standards check: {len(results) - f - w} passed, {w} to look at, {f} failed")
    sys.exit(1 if f else 0)


if __name__ == "__main__":
    main()
