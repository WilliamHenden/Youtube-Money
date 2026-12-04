# Pipeline review: what to improve, and where agents help

*Written 4 December 2026, after the Norway video was published. The owner asked whether to bring in "agents" to do or check parts of the work, and to keep only real improvements, not flashy ones.*

## The short answer

The pipeline already does the hard part well: one `script.json` makes the long video, the thumbnails and the Shorts, and every voiced line is cached, so changes cost almost nothing. What went wrong on video 1 was not the machinery. It was **rules being missed until the owner watched the video**: photos held for 15 to 25 seconds, too many questions, the outro running into the story. Those are now written rules, but written rules only help if something checks them every time.

So the two improvements worth making are both **checks**, not more makers:

1. **An automatic standards check** (built, runs on every build, free).
2. **An independent fact-checker agent** (built, run once per script before the owner approves it).

Everything else on the "agents" list would cost usage and add risk without making the videos better. Details below.

## 1. Standards check (built 4 December)

`pipeline/check.py` tests the work against `docs/05` and `docs/13`, and prints PASS, WARN or FAIL for each rule. It costs nothing to run (no AI, no credits).

- **At the script stage:** `pipeline/check.py america-debt` reads the script in the brief: length (1,330 to 1,550 words), long sentences, the banned phrases, dashes, one-word questions, **at most two questions**, **the opening question never asked again**, no chapter announcements, and **the separate outro**.
- **After every build:** `build.sh` now runs it automatically (`out/<name>-standards.txt`). It also checks the picture: **no still on screen over about 7 seconds**, no single picture over 20 seconds, footage against stills, no part cards, captions using digits, no placeholders left, Shorts under 60 seconds, and the long video over 8 minutes (for mid-roll adverts).

**Proof it works:** run against the published Norway video, it flags exactly what the owner spotted, plus a few things nobody had: four stills still held 8 to 11 seconds (the Oslo photo 10.7 s, the bank photo 8.9 s), two graphics held over 20 seconds, and three questions where the rule now allows two. Nothing needs changing in the published video; the point is that video 2 can't repeat them. The America draft passes every script rule.

## 2. Fact-checker agent (built 4 December)

`.claude/agents/fact-checker.md` defines a separate Claude that has **not** seen how the script was written. It lists every claim in the script, matches each one to a fact-sheet row, opens the sources and reports what's wrong, unsupported or overstated, in plain English.

Why this one earns its cost: the writer checking their own facts is the weakest link in any newsroom, and a wrong figure is the one mistake that can hurt the channel publicly. A second reader with fresh eyes catches the claims the writer "knows" are true. It runs once per script (a few minutes of usage), and it never edits anything; it only reports.

It was run on the America script draft 1; its findings and the fixes are in that project's brief (section 9).

## 3. Smaller fixes made tonight

- **The narration step could hang for ever** after a container restart, when the listening-check model was missing and it tried to download it from Hugging Face. It now skips the listening check with a message instead, and `pipeline/setup.sh` downloads the model reliably.
- **Shorts are now part of the same build:** a `cut` with `"format": "tall"`, `"loop": true` (no fade at the end, so the Short repeats cleanly) and `"hook"` (the big opening words in the first second). Re-used lines cost no credits: the two Norway Shorts cost one short new line.

## 4. Ideas considered and turned down

| Idea | Why not |
|---|---|
| A team of agents (writer, editor, director, producer) working in parallel | Each agent starts cold and re-reads the project, so it multiplies usage, which is the owner's tightest limit. The work is sequential anyway (script → approval → voice → pictures), and the approval gates are the owner's. |
| An agent that writes scripts on its own | The scripts are the product. They need the owner's angle and approval, and the playbook already encodes what works. |
| Automatic uploading through the YouTube API | Needs a Google Cloud app with verification, and a mistake publishes in public. Uploading takes the owner 10 minutes with `upload.md`. |
| AI-generated video clips | Costly per clip and risks YouTube's "altered or synthetic content" label. Real footage and our own graphics are working. Parked, as before. |
| A "watcher" agent checking renders | `check.py` and the contact sheet already do this, for free. |

## 5. What would help next (not built yet)

1. **Retention feedback.** After two weeks, a screenshot of the Norway video's retention graph (YouTube Studio → Analytics → Engagement) tells us where viewers leave. That's real data to replace the creator-blog advice in `docs/13`. It costs the owner one screenshot.
2. **A footage shortlist step.** For video 1, picking stock clips took a whole page and a round of owner choices. For video 2, Claude can search Pixabay for every visual slot in one go and show a single picker page, as before, but before the voice is recorded, so it doesn't hold the build up.
3. **Reusable graphic templates.** Video 2 plans five new graphics (debt clock, rating stamps, the 1790 to 2026 debt line, the currency "peg", a one-day interest counter). Building them as general templates means video 3 onwards gets them for free.
