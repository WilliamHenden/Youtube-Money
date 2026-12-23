# Owner's feedback log

*Every note the owner has given on a script or video, in one place, with where the rule now lives and how it is checked. Before anything goes to the owner, Claude goes through this list. Add a row every time the owner gives a new note, so the same note never has to be given twice.*

**How it's checked:** **auto** = `pipeline/check.py` flags it (scripts and every build); **facts** = the `fact-checker` agent; **eye** = Claude checks stills or the contact sheet by eye before sending; **ear** = the owner's read-through or a real listener.

| Date | The owner's note | Rule now | Checked |
|---|---|---|---|
| 17 Nov | Some people only listen: the video must work with the screen off | docs/13 §2 | eye |
| 1 Dec | Too many questions, and the puzzled "how on earth?" delivery | Question → pause at most twice; statements instead (docs/13 §2) | auto |
| 1 Dec | Don't ask the opening question again before the answer | docs/13 §1.7 | auto |
| 1 Dec | No chapters or part cards: one continuous story | docs/13 §1.6b | auto |
| 1 Dec | More ambitious explainer graphics | docs/05 | eye |
| 3 Dec | Stills held too long (15–25 s); lean towards footage; 3–4 images in sequence | No photo over about 7 s; footage first; `shots` (docs/05) | auto |
| 3 Dec | The outro ran into the story | "Thanks for watching." alone, a beat, then the sign-off (docs/05, docs/13 §1.7) | auto |
| 3 Dec | Thumbnails: research what works; 1–3 words, one strong picture | docs/05 thumbnail rule | eye |
| 3 Dec | Don't mention the AI voice in the description | `upload.md` | eye |
| 4 Dec | Shorts: 1–3 per long video, only if the material is good; they should funnel viewers to the long video; catchy, looping | docs/05 Shorts rule | auto (under 60 s) + eye |
| 5 Dec | Fixed sign-off: "Subscribe to keep up with the latest money stories." | docs/05, docs/13 §1.7 | auto |
| 5 Dec | Talk to the viewer, not like a documentary: react, relate it to their life, at the start and key moments | docs/13 §4 | ear |
| 5 Dec | Don't overuse the title's hook word ("glitch") | Say it once, in the hook (docs/13 §4) | ear (count it) |
| 23 Dec | Mid-video subscribe line: one fixed line in every video, short and dry (replaces the 5 December wish for new words each time) | docs/05 §5; owner picks from four recordings in docs/subscribe-page | eye (same line as last video) |
| 5 Dec | Hard parts need help on screen (didn't follow the credit-rating part) | Picture or labelled graphic for every idea a viewer could lose; name cards, not logos (docs/05) | eye |
| 5 Dec | Explain technical words, or use plain ones | docs/13 §4; jargon list | auto (lists jargon) + eye |
| 5 Dec | Footage is judged by watching the draft, not from a picks sheet | Skip the veto sheet; pick footage and show it in the draft (docs/05) | n/a |
| 5 Dec | One music track under the whole video sounds like a loading screen or an advert, so the words feel unimportant | Owner preferred no music (6 Dec). Now: no music under the main story; music only in the cold open, subscribe moment, one or two 30–50 s feature stretches and the ending (docs/05) | ear + sound report |
| 6 Dec | The music worked because each piece suited its moment ("really appropriate"); keep doing this | Each music stretch gets its own piece written for that moment's mood (tension for the hook, period feel for history, reflective for the ending), never a generic bed (docs/05) | ear |
| 6 Dec | Approved the America draft ("another significant upgrade") | Final render, thumbnail, description, Shorts | n/a |
| 6 Dec | Thumbnails: a clean, striking picture beat a busy one; adding a glitch effect on top of the Capitol thumbnail made it worse | Keep thumbnails clean: one picture, the words, no piled-on effects (docs/05 thumbnail rule) | eye |
| 6 Dec | A Short that starts mid-thought ("Now, if you had to guess who America owes…") gives a stranger no idea what it is about | Every Short's first line states the topic on its own (e.g. "America owes more than $40 trillion."); never open on a line that leans on the long video (docs/05 Shorts rule) | eye + ear |
| 6 Dec | Two Shorts from one video started with the same line, and a "$3 billion a day" hook sat over a "$40 trillion" clock: "no point uploading shorts that are pretty much identical" | Every Short from a video starts with a different line and covers different ground; the hook words never sit over a different number on screen (docs/05 Shorts rule) | eye |
| 6 Dec | Short captions half over the small source and credit text, and low enough to sit under the Shorts buttons and title on a phone | Tall layout: content ends at 1200 px, captions at 1225–1380 px (clear of the Shorts overlay), source notes end above the captions and grow upwards (`kit.tsx`, `ui.tsx`); check a Short's contact sheet for overlaps | eye |
| 6 Dec | The hook words over a dimmed busy scene "look terrible" | The hook now sits on a clean background of its own for about 2 s, then the scene appears | eye |
| 6 Dec | A Short that ends on a stray fact ("America owes $40 trillion") or stops dead feels unfinished | A Short ends on a line that closes its own story, with the music running on a moment and a fade (`ending=True` in `make_script.py`), unless it loops naturally | ear |
| 6 Dec | Liked the $3-a-day clock; wanted per hour and per second for emphasis | New `rates` template: day, hour, second (each bigger), and a live meter of the interest paid since the Short began | eye |
| 18 Dec | Singapore draft 1: idea good if people want it; don't link everything back to Britain (broaden the audience); sentences too stop-start ("…homeowner, when Britain, with far more room, can't"); say what CPF stands for and explain it; keep James as the narrator; apply the quality review | Draft 2 in projects/singapore-homes/brief.md; rules in docs/05 (Britain) and docs/13 §3 (flow, abbreviations); demand checked with yt_search | read aloud; `check.py` sentence length; fact-checker |
| 18 Dec | Shorts feel fragmented and convert no subscribers: each needs a clear hook and answer, and a very short "subscribe for more money stories" outro; make them almost their own video. Also: what would most improve the videos before going to 3 a week? | Review in docs/19; Shorts rule in docs/05 and docs/13 §10 (6–8) | `check.py` to add: Short has the outro line; manual: first frame is a moving picture |
| 18 Dec | "Soon I want to be doing 3 videos a week" | Voice budget worked out: about 11,000 credits a video with its Shorts, so about 140,000 a month at 3 a week; Creator (121,000) covers about 11 videos a month, Pro (600,000) covers it all. No change made yet | plan: raise when the owner moves to 3 a week |
| 18 Dec | "Approve draft 2" (Singapore script) | Production started: `make_script.py` checks every word against the brief | `make_script.py` word check; `check.py --built` |
| 23 Dec | Singapore, final video: "overall, I think this video is good". But the same B-roll shows at about 1:05 and 1:24 with a different clip in between, "like the video just ran out of B-roll"; for future videos, never switch away and back | docs/05 (visuals): never cut away from a clip and back to it | `check.py --built` (fails if a clip or photo returns within 60 s) |
| 23 Dec | Singapore: fix the repeated B-roll, "and if you're going to do one, we should probably do all of them" | Every repeat swapped for new footage: 12 places in the video, one in the payday Short; no clip now returns within 70 s | `check.py --built` on every cut |
| 22 Dec | The swoosh between every scene is too repetitive and annoying; remove it altogether | Scene changes are now silent: `director.py` no longer asks for a transition sound and drops any request for one; rule in docs/05 §3.1 | sound report lists every dropped transition |
| 22 Dec | Likes the Singapore cold-open music: "ominous and intriguing" before the intro | Kept as the model for cold opens: `el-sg-hook` prompt (low string drone, soft deep pulse, ember-like crackle, sparse plucked melody, building tension) noted in docs/05 | reuse the prompt style for each new hook |
| 22 Dec | Singapore draft: some B-roll looked like London or other places; was it relevant or random? | Every Singapore shot is tagged Singapore on Pixabay. The generic shots (fire, construction, classroom, calculator) aren't place-specific; one fire shot was an aerial of a European town, now swapped for smoke over hills. The owner then realised it was the Singapore Flyer (big wheel), which looks like the London Eye | before picking footage, check each clip's location; no recognisable other city in a place-specific video |
| 22 Dec | Singapore draft: "no that's it" (no more changes) | Full-quality render, Shorts, thumbnails and upload pack started | owner approves the finished video |
| 22 Dec | Subtitles are not always centred (Singapore 8:39: the line ran off the right edge) | Long subtitles (22 in Singapore, none in earlier videos) were forced onto one line. They now wrap onto two balanced lines; highlighted names stay together (`Captions` in `components/ui.tsx`); rule in docs/05 §6 | stills of the longest subtitles before each render |
| 22 Dec | Are the Singapore thumbnails consistent with earlier ones? Then: "Remake backgrounds" | Words already match (font, white and yellow, black outline); backgrounds were flat real photos. Remade in the cinematic, colour-rich style of Dubai and America (done 22 Dec) | compare new thumbnails side by side with the earlier videos' before sending |
| 16 Dec | "Did the Short videos get updated with what I said I didn't like about the script?" They hadn't: Shorts 2 and 3 still had "quietly" and "add it all up" | Eight lines rewritten (also to the full-sentence rule), Shorts 2 and 3 re-voiced and re-rendered | `check.py --built` on every cut (banned phrases); when the owner flags a phrase, fix every cut and Short that uses it, not just the long video |
| 16 Dec | "The description is 185 characters too long" (Dubai; YouTube allows 5,000) | Pixabay username list replaced by a short Pixabay credit (4,856 characters); upload page updated | `check.py` (description.txt over 5,000 fails, over 4,900 warns) |
| 16 Dec | Every voiceover line must be a full sentence a real person would say; keep the joining words; never clip lines (from the HQ) | docs/13 §3 | ear (read aloud) |
| 16 Dec | A thumbnail must hook on its own, without the title: one subject, one big idea, 2–4 big words that add to the title, readable at phone size, the channel's look; up to 3 different ideas for a test, shown small in a phone feed next to past thumbnails (from the HQ) | docs/05 (thumbnails) | manual: phone-size check on the upload page |
| 10 Dec | HQ: keep STATUS.md queue lines dated (`since`, `due`, `on`) with `review:` paths, one line per Short, owner tasks as `- Owner: …` (from the HQ) | STATUS.md | manual |
| 9 Dec | Why was the Dubai video sent at full quality before a half-resolution draft was approved? | Rule: always a half-resolution draft first (`render.mjs --scale 0.5`), and the full-quality render only after the owner approves it, even with a deadline. If a deadline seems to need skipping it, ask, or write the decision in the morning report | manual |
| 9 Dec | Some lines still sound AI-written ("and it quietly charges you", "add it all up"); a person would say "once it's all added up" | Added to the banned list in docs/13 §5 and `pipeline/check.py`; new rules on personified things and the read-aloud test. Offered: the owner records a voice memo of the story and the script keeps their words | auto (banned phrases) + ear |
| 9 Dec | Shorts cut from the documentary feel like random snippets, not complete videos | Each Short has its own 30–50 s script (hook in 1–2 s, one story, payoff, reason to watch on), its own voiceover, and tall visuals changing every 1–3 s (docs/05 Shorts rule) | eye + ear |
| 9 Dec | Hooks: open with one specific question or surprising fact in the first 10–15 s, and pay it off at the end | docs/13 §1 (rule 1) | eye (time the question) |
| 9 Dec | Catchier scripts: shorter sentences, more tension and curiosity, some personality or light humour, still accurate | docs/13 §3 and §4 | auto (sentence length) + ear |
| 9 Dec | A slightly more upbeat delivery, if the voice allows | James is already on his most expressive settings and `eleven_v4` ignores speed; the gaps between lines are a little shorter instead (0.32 s, was 0.38). A new voice is planned from video 4 | ear |
| 5 Dec | A "first-time listener" agent wouldn't beat a real person | Not built. Real listeners and YouTube's retention graph instead (docs/15) | n/a |

## Earlier decisions that still apply
- Narrator: ElevenLabs "James", calm British storyteller (owner's pick).
- Channel: Money Stories Forever; the B4 intro sting; quiet music bed.
- Every fact sourced in the project's fact sheet; no false endorsements.
- The owner approves the topic, the script and the finished video.
