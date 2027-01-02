# Production Standards

*Started 12 November 2026 from the owner's feedback on the Costco demo. Every video and every pipeline change should follow this file. Update it whenever a decision changes.*

## 1. Channel direction (decisions so far)

- **Theme:** business explainers. Self-improvement comes in as the takeaway of each video ("what this teaches you about money, work or decisions"), not as standalone motivation videos. **Since 2 January 2027 (owner) the takeaway is optional:** leave it out when it would feel forced (docs/13).
- **Format:** long-form videos of 8+ minutes, each also producing vertical Shorts.
- **The Shorts house style (owner, 31 December 2026; replaces the older Shorts rules below wherever they differ).** Every new Short, including the one that goes with a long video, looks and works the same, so viewers recognise it in the feed and on the channel page:
  - The polished toy-like 3D look of the penny demo (`projects/shorts-lab/penny3d/`), with the same little man playing every part in costume. No paper stickmen.
  - Opens on a quick question over one huge, clear object. One surprise, no wasted words, 25 to 45 seconds, captions on screen the whole time.
  - **Loops:** the last line leads into the first and the last picture is the first. No spoken subscribe outro, no end card, no fade. A small subscribe sign appears mid-Short instead.
  - **No waffle, and the picture acts the story out (owner, 2 January 2027).** Cut every line that doesn't add a new fact: about 70 words, under 30 seconds where the story allows. The little man does something in every shot (carries, runs, rides, ducks, climbs) and something visibly changes on every line; a man walking past a graph is too dull. Numbers sit in one solid sign at the top, so nothing behind them gets in the way.
  - Funny through the situation, never daft: the facts are true and the narrator stays calm, so it doesn't make a mockery of the serious long videos.
  - **Steady light.** Never show time passing by dimming and brightening the picture (it flickers); use something that grows or changes, like his beard.
  - The story must make sense to someone who knows nothing: few names, no history lesson.
  - Topics can be our own ideas; they don't have to be proven by other channels first.
  - **Voice: Drew** (owner, 1 January 2027; ElevenLabs `q0IMILNRPxOgtBTS4taI`, American, casual and curious). Shorts only. James stays for the long videos.
  - **Topics: real curiosity (owner, 1 January 2027).** The viewer should think "that's interesting": what time does to money, true stories, how things really work, relatable things. Money related if possible. No silly what-ifs ("a billion pennies in your room"). Short list: `docs/21-shorts-ideas.md`.
  - **The Cash Machine series (31 December):** the owner called it "okay". Don't make more unless asked. Format: `projects/shorts-lab/wish/README.md`.
  - **One Short for each long video (owner, 1 January 2027: "yes one short per long"),** with its own question and a link to the video. All other Shorts stand alone.
- **Shorts per long video (owner, 3 December 2026; replaced on 1 January 2027 by one per video, above):** 2 or 3 when the video has enough strong, self-contained moments; 1 is fine when it doesn't. Quality over count. Each Short is a complete mini-story (its own hook in the first second, one payoff, under 60 seconds), and its first spoken line states the topic on its own, so a stranger knows what it is about (owner, 6 December 2026: a Short that opened mid-thought, "Now, if you had to guess who America owes…", gave no context). Shorts from the same video never start with the same line and each covers different ground, and the hook words never sit over a different number on screen (owner, 6 December 2026). The hook words get a clean background of their own; captions sit at 1225–1380 px of the 1920 px height, clear of the Shorts buttons and title, and no small text runs into them. A Short ends on a line that closes its own story (a fade with the music running on), never on a stray fact or a dead stop, uses the long video's cached voice where it can, and links to the long video with YouTube's "related video" setting so it funnels viewers to it. Pick the Short moments when the script is written, not after.
- **Every Short: hook, answer, subscribe outro (owner, 18 December 2026; permanent).** A clear hook in the first second over a striking moving picture (never a dark text card), one idea with two or three numbers at most, a clear answer, then a 3-second outro: "Subscribe for more money stories." with a Subscribe button on screen, then the loop. 25 to 45 seconds. On upload, set the full video as the Short's related video and pin a comment pointing to it. Details and reasons: docs/13 §10 and docs/19.
- **Shorts are their own mini-videos, not clips (owner, 9 December 2026; replaces the "uses the long video's cached voice" part of the rule above).** The Norway and America Shorts were cut from the documentary and felt like random snippets. From the Dubai video on, every Short is made like this:
  - **Its own script, written for Shorts:** 30 to 50 seconds (about 85 to 140 words). A hook in the first 1 to 2 seconds (a surprising fact or a claim the viewer needs explained, said in the first line and shown as the hook words), one clear story or surprising fact, a satisfying payoff in the last line, and a reason to watch the full video or to watch again (a loop back to the first line, or a last line that points to the bigger story). Facts only from the project's fact sheet. Written in the brief's Shorts section when the long script is written, and checked like the long script.
  - **Its own voiceover:** every line is voiced for the Short (new lines in the cut, about 600 to 800 credits each). Lines are short and punchy, with tighter gaps than the long video (`"pauses"` inside the cut, e.g. 0.22 s between lines).
  - **Visuals built for 9:16:** something changes on screen every 1 to 3 seconds (a new scene for almost every line, cue words inside lines for cuts within a scene), numbers, maps and graphics in their tall layouts, vertical (1440×2560 or 1080×1920) footage where it exists, and big captions. Reuse the documentary's graphics where they genuinely fit, but build new scenes for the Short where they don't.
  - Built as a cut in the script with its own scene objects (`projects/dubai-tax/make_script.py`, the `CUTS` at the end, is the model): `pipeline/build.sh <id> --cut <short>`.
- **Name: Money Stories Forever** (@MoneyStoriesForever), chosen by the owner on 2 December 2026. Earlier shortlists and handle checks are in `09-roadmap-and-decisions.md`.
- **Mascot: parked.** The owner didn't like the three sketches in `design/mascots/` (too clunky). No mascot runs through the videos. If one returns later, with a better design, it is only for the intro, the outro and the short subscribe moment. The first 8-minute video is made without one.
- **AI-generated cinematic clips:** not for now. Revisit only if the first 8-minute video feels flat.
- **Quality bar:** nobody who watched the demo suspected it was AI-made. Keep it that way.

## 2. Story and script

*The working method, the banned-phrase list and the rules for writing for the ElevenLabs voice are in `13-script-playbook.md`. Read both.*

The demo's weakness was the story, not the look. Viewers said "I already knew that", and the narration told them facts without making them want the answer first.

**One question that builds to an answer (owner, 31 December 2026; permanent).** Every long video is built round one important question, asked in the hook, held open while each section raises the stakes, and answered near the end. The full rule and its checklist: docs/13 section 0.

### 2.1 Topic test (before any script is written)
- **The "already knew that" test:** if a typical viewer could guess the answer from the title, the topic needs a sharper angle or gets dropped.
- Every idea must state: the central question, the surprising answer, and why a viewer would care.

### 2.2 The core device: question → beat → payoff
- Pose a real question the viewer wants answered, hold it for a moment, then deliver the answer with emphasis (a pause in the narration, the biggest visual, a reserved sound).
- Example: "So how does Costco really earn six billion dollars a year?" … pause … "Not from anything on the shelves."
- **Use it sparingly: twice per video at most** (the opening, and one big reveal in the middle). Overused, it becomes a tic. *Changed 1 December 2026: the owner found the Norway draft's questions repetitive (four of them, plus the opening question asked again at 8 minutes). The answer near the end follows straight on, without re-asking the opening question; see `13-script-playbook.md`.*
- The pause is real: the script marks it and the pipeline inserts the silence.

### 2.3 Blueprint for an 8-minute video (about 1,400 spoken words with the channel's voice, which reads at about 190 words a minute)

| Time | Section | Job |
|---|---|---|
| 0:00–0:20 | **Hook** | The central question, one concrete surprising fact, and what's at stake. Confirms what the title and thumbnail promised. No logo, no "welcome back". |
| 0:20–1:15 | **Context** | Just enough background to make the question matter: who, what, how big. Plant one or two open loops ("we'll come back to why that nearly destroyed them"). |
| 1:15–3:00 | **Act 1: the obvious answer, and why it's wrong** | First mini-payoff by about 2:00, then a complication ("but…"). The silent subscribe sign goes after this payoff. |
| ~3:00 | **Re-hook** | Restate the bigger question with higher stakes. Retention commonly dips here. |
| 3:00–5:30 | **Act 2: how it really works** | The mechanism, step by step. Second mini-payoff. Include a setback, a rival or a counter-argument. |
| 5:30–7:15 | **Act 3: the main payoff** | The answer the viewer came for, delivered as question → beat → payoff, with the video's strongest visual. |
| 7:15–7:50 | **The answer and takeaway** | Answer the opening hook's question plainly, summing up the whole video in a few sentences. Add a lesson for the viewer only if it comes naturally (owner, 2 January 2027); otherwise end on the story. If there is one, it goes here, never in the outro. |
| 7:50–8:10 | **Lead-out (outro)** | The channel's fixed ending (owner, 5 December 2026): "Thanks for watching.", a held pause, then "Subscribe to keep up with the latest money stories." over the end screen. The same words every video, so James voices it once and it costs nothing after. No lesson, no recap. End screen: a Subscribe element plus a video element set to "Best for viewer" (YouTube picks one of the channel's videos). |

**Audio first (owner, 17 November 2026).** Some viewers only listen, so the narration is close to continuous and the video must make sense with the screen off. Scripted pauses are about a second; the only longer gap is the three-second intro sting, which has music. A silence of five to ten seconds is allowed only where the picture is strong enough to carry it, and the default is not to have one.

**Don't tie every video back to Britain (owner, 18 December 2026; permanent).** The channel is for a wide, international audience. A video is about its own subject; compare with another country only when the comparison is the story (as Norway against Britain was), never as a habit. **The subject is the star (owner, 17 November 2026).** The hook is about what makes the subject itself remarkable, not about a comparison with someone else. A comparison (Britain, in the Norway video) is a segment inside the story.

**Order of the opening:** hook and its question, a short pause, the intro sting, the title, then straight back into the story.

**One continuous story, no chapters (owner, 1 December 2026).** An 8 to 9 minute video has no room for sections. No chapter or "part" cards, and no section titles on screen: the owner found the Norway draft's four part cards ("The fright, and the rule" and so on) broke the video up and sounded AI-written. The script reads as one straight-through story; the acts in the blueprint above are for planning only, never shown or announced. A break is allowed only where it is clearly earned (the intro sting is the one fixed break). Changes of scene come from the pictures, not from title cards.

### 2.4 Writing rules
- **"But" and "therefore", never "and then".** Each beat must be caused by, or clash with, the one before.
- **Every section ends on an open loop** that the next section closes.
- **Something new every 20–40 seconds:** a fact, a turn, a visual mode change.
- **Specifics beat generalities:** names, dates, exact numbers.
- **One main idea per sentence,** but sentences flow into each other. Written to be spoken, not read.
- **Cut anything that doesn't serve the central question.**
- **No abbreviations with dots** ("the US", never "the U.S."), and numbers written the way they're spoken.

### 2.5 Sound like a person telling a story

Owner feedback: AI-written narration is often too sharp and clipped, as if an AI is talking to itself. The audience is ordinary people who want a story, not eight minutes of facts thrown at them.

- **Full, flowing sentences.** No strings of clipped fragments. The demo's "The cheap groceries. The cheap fuel. The one-fifty hot dog." is the style to avoid.
- **Talk to one person.** Say "you", use contractions and everyday words, the way you'd explain it to a friend.
- **Carry the facts inside the story.** Who did what, why they did it, and what happened next. People and decisions first, figures second.
- **Go easy on numbers:** one or two per passage, each one given a moment to land.
- **Vary the rhythm.** Mostly medium-length sentences. A short one for emphasis is fine when it's rare.
- **No stock AI phrases:** "here's the thing", "but here's the strange part", "let that sink in", "it's not X, it's Y", and lists of three punchy items.
- **Read-aloud test:** every script is checked line by line. If a line wouldn't sound natural said out loud to a friend, it's rewritten.
- **The voice follows the writing:** natural pace, commas where a person would breathe, and no rushing between sentences.

### 2.6 Process
1. Claude proposes ideas with the three statements from 2.1. The owner picks one.
2. Claude writes **five hook options** and an outline against the blueprint. The owner picks a hook.
3. Claude writes the full script and fact sheet (every claim sourced). The owner approves or edits.
4. Only then does production start.

*These timings are working rules drawn from widely used creator practice, not YouTube-published figures. The channel's own retention graphs replace them once videos are live. A common creator benchmark is 65–70% or more of viewers still watching at 30 seconds.*

## 3. Sound

Owner feedback: the sounds worked as emphasis, but the same few were repeated until they became annoying (the "ding", the counter "cranking", the transition "swoosh"). More variety, less repetition, and let pauses and timing do more of the work.

### 3.1 Rules
- **Fewer sounds overall.** Roughly one accent sound every 6–8 seconds at most. Many moves get no sound.
- **Reserve the big sounds.** The "reveal" sound plays only on the 2–4 biggest moments in a video. If everything dings, nothing does.
- **Silence is a tool.** Drop the music and effects for the beat before a major payoff.
- **Counters are quiet or silent** by default. No rattling on every number.
- **Cold-open music that works (owner, 22 December 2026):** the owner liked Singapore's hook music as "ominous and intriguing". Use it as the model for every cold open: a low string drone, a soft deep pulse, a light crackle or texture, a sparse melody that hints at the place, building tension and settling before the sting (the prompt is in `pipeline/audio/library/music/tracks.json`, `el-sg-hook`).
- **No transition sounds (owner, 22 December 2026).** The swoosh between scenes was too repetitive and annoying, so scene changes are silent. The pipeline drops any request for a transition sound. Sound is kept for the few moments that earn it (reveals, the sting, the subscribe pop, a landing number).
- **Cooldown:** the same sound file cannot play twice within 30 seconds.

### 3.2 How the pipeline enforces it (built 13 November 2026)
- Sounds are requested by **role** (reveal, pop, impact, tick, draw; transition is switched off), not by file. Each role has 3–5 variants and the pipeline rotates them.
- `pipeline/audio/director.py` applies the rules on every build: at most one effect every 6 seconds, a 30-second cooldown per file, the reveal sound only in scenes marked `major` (4 a video at most), nothing during a scripted beat (the music drops out too), and silent counters. When two sounds collide, the less important one is dropped.
- Every build prints a **sound report** and saves it to `out/<video>-sound-report.txt`: what played, what was dropped and why, and a pass or fail for each rule. A build that breaks a rule fails.

### 3.3 Better sounds (status 13 November 2026)
- **Effects:** the demo's home-made set is replaced by 27 sounds from the SFX Kit by Wyzowl (CC0, free for commercial use, no credit needed). Honest note: this library is synthesised by code and curated by an explainer-video company; it is not microphone recordings. The recorded libraries (Pixabay, Freesound) could not be reached from the build machine. If the owner wants recorded sounds after hearing the sample, files downloaded by hand can be dropped into the same roles.
- **Music:** two Kevin MacLeod tracks (CC BY 4.0, credit required in the description) replace the synthesised loop. The YouTube Audio Library remains the safest source, but its tracks have to be downloaded by the owner from YouTube Studio.
- **Music only in chosen places (owner, 6 December 2026; replaces the steady bed of 18 November).** No music under the main story: a bed under everything sounded like "loading screen music" and made the words feel unimportant, and with none the owner paid more attention. Music plays only in: the cold open (cut on its last big line, before the question and the sting), one or two feature stretches of 30–50 seconds where an interesting setup is answered by a story (for example 1944–1971 in the America video), and the ending (from the answer through the end card). Each stretch has its own piece written for that moment's mood, never a generic bed: the owner's verdict on the America video was that it worked because each piece was "really appropriate" to its place (6 December). For example: tension under the hook, a period feel for a history story, reflective for the ending. Made with ElevenLabs Music, commercial use allowed on the paid plan), about 21 LU under the voice, and the music drops out just before key lines (`rests`). Built as `parts` and `rests` in a script's `music` (`pipeline/audio/director.py`). *The old rule, kept for the record: **Music stays a quiet, steady bed (owner, 18 November 2026).** One calm track under the narration, about 22 LU below the voice, as in the demos. No changing the music for each section. An 8-minute video is longer than one track, so the bed switches once to the second licensed track part-way through (at a section break, with a crossfade) rather than audibly looping the same three minutes. *Built 24 November 2026 (`"then"` in a script's `music`). The two licensed tracks are 2:57 and 3:16, so in a 9-minute video each still starts again once. A third calm track would remove that; the owner hasn't decided.**
- Every file's source and licence is in `pipeline/audio/LICENCES.md`.

## 4. Voice

- **Fixed:** "U.S." was read as "U. … S." with a sentence-length pause. The narrator now converts dotted abbreviations before speaking, and warns when a line has more long pauses than punctuation.
- **Pauses are scripted.** Each line can set its own gap, which is how the question → beat → payoff timing is made. This works with any voice engine.
- **Voice engine: undecided, test clips ready.** The same 30-second passage (with a scripted beat) is in `out/voice-tests/`:
  1. Kokoro "Heart" (current, free, US female) and Kokoro "George" (free, UK male)
  2. Chatterbox (free, more expressive, two settings). It runs here at about a third of real-time speed, so an 8-minute video takes about 25 minutes to speak.
  3. ElevenLabs (paid, about £17/month) is not in the clips; samples can be heard on their site.
  The owner chooses by ear. The pipeline times everything from the audio, so switching engines doesn't affect the visuals.
- **Listening check.** After speaking, the pipeline listens to its own narration with a speech recogniser and lists words it didn't hear back as written, so likely mispronunciations are flagged for the owner's ear.
- **One consistent narrator voice** per channel. **James reads 8% quicker than he was recorded (owner, 2 January 2027):** `"pace": 1.08` in the script's `voice`. A second voice is allowed only for the subscribe ritual.

## 5. Calls to action and the outro

- **No ask in the first 30 seconds.**
- **Pictures explain the hardest parts (owner, 5 December 2026).** When the narration names an organisation or an idea most viewers won't know (a credit rating agency, a central bank, a bond), the screen shows what it is: its name, a one-line label ("Credit rating agencies: they grade how safe a borrower is") and, for a mechanism, a simple diagram. Plan these at the script stage by marking the lines a viewer could lose. Use our own name cards rather than company logos, so nothing looks like an endorsement.
- **The mid-video subscribe moment is a small silent sign (owner, 1 January 2027, approved with Pepsi draft 3; replaces the spoken line of 23 December).** About a third of the way in, a small Subscribe sign sits top right for four seconds while the story carries on. Nothing is said and the story doesn't stop. In `script.json`, on a scene: `"subscribeSign": {"cue": "name", "after": 0.6, "dur": 4}`. The spoken ask comes only at the very end, in the fixed outro. Why: Singapore lost viewers around its spoken ask (`docs/22-viewer-numbers.md`). The old line's recording stays in `pipeline/voice/fixed-lines/`, unused.
- **No "press the bell".**
- **Intro: B, the channel sting (owner, 17 November 2026).** Order: the hook and its question, the pause, then a short, clear channel sting (about three seconds), then the title. Keep it simple, but the owner wants it more polished, with more effects. Demo: `out/intro-outro.mp4` at 0:11 to 0:18.
- **The outro must sound separate from the story (owner, 3 December 2026).** In the first Norway render the tease came straight after the takeaway and sounded like one more sentence of the video. Now: the takeaway ends, then "Thanks for watching." on its own (shown alone on screen), a short beat, then the sign-off line, with the end card arriving on those words. The `end` template does this with `thanks` and `titleCue`. **5 December 2026:** the owner replaced the "Next time on…" tease with the fixed line "Subscribe to keep up with the latest money stories." (a tease of a video that isn't out yet can't be clicked, and a fixed line lets the end screen use "Best for viewer"). The Norway video keeps its original tease.
- **Outro: A, the simple version (owner, 17 November).** The outro holds no lesson and no summary; those come just before it, in the answer and takeaway. Straight from the takeaway to the end screen, with one or two spoken lines that tease the next video. Demo: `out/intro-outro.mp4` at 0:30 to 0:38 (the layout was liked; the words and the voice were not).
- **How to write the tease:** under about ten seconds. Lead with the next video's most surprising fact, ask its central question, then send the viewer to it ("Watch the next video to find out"). Punchy and curious, never a summary. Every fact in it is sourced like the rest of the script. Owner's examples of the tone: "So how come the US is so successful when it's $40 trillion in debt? Watch now to find out."
- **Order of making a video: script first, then voice, then pictures.** The narration is recorded or generated once the script is approved, and the visuals are timed to it word by word. Changing words after the voice is made means remaking that audio.
- **The ending sells the next video.** Narration runs to the end and teases a specific video ("Tomorrow: how … became …") over YouTube's end screen (next video + subscribe button). The end-card layout is identical in every video.
- Check the retention graph at the ritual's timestamp after the first few videos, and shorten or move it if viewers drop there. **31 December 2026:** Singapore fell from 30.2% to 25.8% around its spoken ask (4:31 to 5:05; the cause is a guess). From Pepsi on, a small silent sign replaces it; compare Pepsi's numbers (`docs/22-viewer-numbers.md`).

## 6. Visuals

- **Subtitles always fit and stay centred (owner, 22 December 2026).** A long subtitle wraps onto two balanced lines instead of running off the edge, and a highlighted name ("Bukit Ho Swee") is never split across the lines.
- **Rotate between visual modes** so the kind of image changes every 20–40 seconds:
  1. Data graphics (charts, counters, comparisons)
  2. Maps and timelines
  3. Real photos, cut out and animated with depth
  4. Bold text moments (the question, the answer, a key quote)
- **No mascot in the body of the video** (see section 1).
- **Scene templates first.** Most scenes come from reusable templates filled in from the script. Custom scenes are saved for the two or three key moments. The 17 templates and their settings are listed in `pipeline/README.md`; `projects/template-gallery` shows each one.
- **No template twice in a row.**
- **Every template has a vertical layout** so Shorts are rendered properly for phones, not cropped.
- **Real imagery, often (owner, 13 November 2026):** the sample had one real photo in 77 seconds, which is too few. An 8-minute video needs at least 4 to 6 breaks from graphics into real photos or real footage, spread through the video, so the viewer isn't watching charts the whole way. Plan these in the storyboard first, not last.
- **Visuals explain, they don't decorate (18 November 2026, from a review the owner ran).** When the narration gives a figure, show what it means (1.5% as one and a half squares in a hundred, not a stock-exchange photo). Never use generic stock-market footage. Leave important graphics on screen long enough to read. Show company names rather than logos, and never imply the fund controls a company it only part-owns. Prefer real archive photos to anything AI-generated.
- **Visuals carry the mood of each moment (owner, 18 November 2026).** A moment about scale has to feel vast: Norway's 7,000-plus companies are thousands of points spreading across a world map with the count climbing, not a single number on a card. Serious moments (a crash, a mistake, Britain's lost fund) use slower moves, darker tones and fewer effects. Big reveals get the biggest, brightest graphic in the video.
- **Footage over photos, and no long holds on one picture (owner, 3 December 2026).** In the Norway video a single photo stayed up for about 25 seconds and it felt like looking at a still. From now on: prefer real video footage to photos; use a photo only when it is the right picture (a named place, a real archive shot). **No one photo stays on screen for more than about 7 seconds.** When a stretch of narration needs more real imagery than that, move through 3 or 4 shots (mostly clips), each cut on a cue word: the photo template's `shots` list does this. Fill the rest with coded graphics, and keep pushing those to be more ambitious.
- **Never cut away from a clip and back to it (owner, 23 December 2026).** In the Singapore video one building-site clip showed at 1:03, cut to other footage, then came back at 1:22, and it looked as if the video had run out of B-roll. Either stay on the clip or change once and move on. The same clip or photo doesn't return within a minute, even at a different point in the clip; fetch enough different footage before the draft. `check.py --built` fails a video that does this with other footage in between, and warns if only graphics are in between.
- **Thumbnails (research, 3 December 2026; details in `projects/norway-fund/packaging.md`):** 1 to 3 huge words, one strong picture (a lit-up map, a dramatic real photo or a flag), never repeating the title's words. Busy thumbnails with arrows, money bags and several lines of text are what small channels that flop use. Make three, so the owner picks one and YouTube's Test & Compare tries the other two.
- **The owner picks the thumbnail; no A/B test (owner, 26 December 2026).** Still make up to three different ideas, show them side by side at phone size, and upload the one the owner picks.
- **A thumbnail hooks on its own, without the title (owner, 16 December 2026; permanent).** People see the picture first and only read the title if the picture grabs them, and in Test & Compare the thumbnail is the only thing that changes. So every thumbnail has **one clear subject and one big idea**, makes you curious with no title beside it, and carries **at most 2–4 big words** that add to the title rather than repeat it. **Check it at phone size** (about 360 px wide in the home feed and about 168 px in search and suggested); if it doesn't read when tiny, it doesn't work. **Keep the channel's look** (the Norway and America thumbnails): a dramatic photo-real scene at dusk or under a big sky, one landmark or object, heavy white or yellow capitals (Inter Display Black) with a black outline and shadow. For a test, make **up to 3 different ideas** (YouTube's Test & Compare takes 3), not three versions of one design, and show them to the owner small, as in a phone feed, next to the past thumbnails.
- **The owner approves the real imagery (17 November 2026).** For each photo or footage slot, Claude offers two or three candidates on a picker page and the owner chooses, because a person judges better whether a clip fits the line.
- **Real footage:** not built yet. Free stock video (Pexels, Pixabay: free for commercial use) is the first source to try; it needs a video-clip template and free API keys from the owner.
- **Real photos:** only public domain, CC0 or CC BY, each with its credit shown on screen and collected for the description. Captions say what the photo really shows, including its date if it isn't from the time being described.
- **More ambitious explainer graphics (owner, 1 December 2026, after the Norway draft).** The owner liked the video as a whole but wants the explanatory animations to be more adventurous and detailed in future videos. The Norway "tank" (oil money filling a jar, a tap letting 3% out) is the example: it works, but it is too simple. Plan richer, more detailed versions of these key mechanism graphics from the storyboard stage.
- Style guide (colours, fonts, motion) stays as built in `pipeline/video/src/lib/theme.ts`.

## 7. Sources consulted for section 2
- [OutlierKit: YouTube script template for long-form and Shorts](https://outlierkit.com/resources/youtube-script-template/)
- [OutlierKit: hooks and holding retention mid-video](https://outlierkit.com/resources/youtube-hooks-and-retention/)
- [OutlierKit: scriptwriting methods compared](https://outlierkit.com/resources/youtube-scriptwriting-methods-compared/)
- [OverseerOS: hook framework, seven openings](https://www.overseeros.com/blog/youtube-hook-framework-7-openings-that-keep-viewers-watching)
- [Hooked: writing a script that hooks viewers](https://www.hooked.so/blog/script-for-youtube-video)

These are creator blogs and template vendors, so their timings are heuristics, not measured facts.
