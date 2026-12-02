# Youtube-Money: notes for Claude

A faceless YouTube business channel made with a code-based video pipeline. The owner is not a developer and often works from a phone: explain things in plain English and keep replies short.

## Read first
- `docs/05-production-standards.md`: the rules every video follows (story, writing, sound, voice, visuals). Follow it exactly and update it when the owner changes a decision.
- `docs/09-roadmap-and-decisions.md`: where the project stands, what's next, every decision the owner has made, and known risks.
- `docs/08-build-plan.md`: the current build plan and what each session should do.
- `projects/norway-fund/brief.md`: the first real video (script draft v3 from 18 November, fact sheet, status). Drafts 1 and 2 are in `projects/norway-fund/archive/`. `storyboard-plan.md` is the visual plan for draft 3. The sample's `script.json`, the thumbnails and `packaging.md` were made for draft 1 and need redoing once draft 3 is approved.
- `pipeline/README.md`: how the video pipeline works, how to write a storyboard, and the list of scene templates.
- `docs/10-session-1-review.md`: what session 1 built, the sample's weak points, and what the owner still has to decide.
- **The owner's decisions for the Norway video** are collected on a private page: https://claude.ai/artifact/WMPHgDruLbBt3KHd3kSWPs (script draft v3, title, sound and music choices). When the owner says they've answered, read the document `norway-script-v3` in the page's `decisions` collection with the ArtifactData tool (earlier answers, if any, are in `norway-script-v2` and `norway-video`). Page source: `docs/decision-page/` (run `build.py` after the script in `brief.md` changes, then republish to the same link).
- `docs/11-prep-notes.md`: what was prepared after session 1 (fact checks, intro and outro options, thumbnails, the storyboard plan, video 2 groundwork) and what is still waiting on the owner.
- `docs/13-script-playbook.md`: how scripts are written for this channel (structure, writing for the ear, phrases to avoid, writing for the ElevenLabs voice, word budget). Follow it for every script.
- `docs/12-voice-workflow.md`: how ElevenLabs fits in (text to speech or the owner's recording re-voiced), what it costs, the order of work, and Spotify.
- `docs/14-footage-options.md`: free against paid footage (Pexels, Artlist, Storyblocks, AI clips), what can be automated, and the plan (free for video 1).
- Background, only if needed: `docs/01` (strategy), `02` (tools), `04` (demo review), `06` (channel setup), `07` (topic shortlist).

## First thing next session: build the Norway draft video
The owner approved script draft 3 on 24 November and wants the full video built now.

**Progress (24 November, session 2):** steps 1 to 3 are done and pushed. `script.json` holds the whole of draft 3 (52 scenes, words checked word for word against `brief.md`), narrated by James: **9 min 5 s**, about 8,200 credits used. A `placeholder` template was added (16 placeholder scenes). The storyboard was then reviewed against the script, `storyboard-plan.md` and the standards, and the clear problems fixed (see "As built in the draft" at the end of `storyboard-plan.md`, and the `notes` in `script.json`). The contact sheet (a frame every 2 seconds) is `out/norway-fund-contact-sheet.jpg`, also in four pages (`-1` to `-4`). **Step 4's half-resolution draft render is done** (24 November): `out/norway-fund-draft.mp4`, 960×540, 9:05, mastered to -14 LUFS, 25 minutes to render. It was sent to the owner and is not in the repo (64 MB, and it changes with every line edit); its contact sheet is `out/norway-fund-draft-contact-sheet.jpg`. **Owner's verdict on the draft (1 December): happy with the video.** Two line changes made since, rebuilt but not yet re-rendered (the final full-quality render will include them): the 1958 letter line now reads "They wrote that the chances of finding coal, oil or sulphur could be discounted" (about 100 credits), and the opening question is no longer asked again before "The oil was only the start" (a deletion; no credits). On 1 December the four part cards were also removed (owner: no chapters, one continuous story); their narration now plays over the next or previous scene. The video is now **8 min 57 s**. Clips of both are in `out/clips/`. **Next: step 5** (the Pixabay key is now in the environment), plus the channel sting music the owner asked for (see below). The voice is cached in `projects/norway-fund/voice-cache/`, so rebuilding costs nothing unless a line's words change. The listening check now works (the Whisper model had to be downloaded by hand with `curl`; `pipeline/setup.sh` does the same). It heard "kroner" as "corona" and "Ekofisk" as "echofisc": the owner should check those two and al-Kasim by ear in the draft. IPPR is read as letters.

**Progress (2 December, session 3): picks done and wired in.** The owner picked on https://claude.ai/artifact/7EWdqEeQKqDZkDENYTEN7X (answers in its `decisions/norway-stock-and-sting`; source `docs/picker-page/`). All 9 stock slots now use real Pixabay media (`clips`/`photos` in `script.json`; clips are git-ignored and re-download with `pixabay.py fetch norway-fund`, which `build.sh` runs). The 1960s rig photos use the photo template's new `old: true` (black-and-white grade). Britain (b-fair): the owner rejected all three and asked for "the more industrial busy side of England"; Pixabay has little that is clearly England, so foundry workers pouring steel (687087) was used. Offer a Wikimedia search if the owner wants real 1980s Britain. Stills of the 9 scenes: `out/norway-fund-picks-sheet.jpg`. **Intro sting: the owner picked B4** (ElevenLabs), cut to 3.2 s as `pipeline/audio/library/sfx/channel-sting.wav`, now the only sound in the `sting` role (licence in `pipeline/audio/LICENCES.md`; options in `design/channel/sting/`). **Second-half music: the owner picked "Dreamer"** (Kevin MacLeod, CC BY 4.0) to replace "Thinking Music" from a2-boom; it is in the library and the script (it starts again once, as before). **Graphics built (2–3 December, overnight while the owner slept, at the owner's go-ahead):** no placeholder scenes remain. New templates in `pipeline/video/src/storyboard/templates-d.tsx`: `grid` (78% tax, 1.5% share with a zoom-out to many companies, 27% budget), `document` (the 1958 letter: only the sourced sentence is legible, the rest blurred, labelled "Extract, in English"), `growth` (first deposit ≈2 bn kroner against 22,683 bn at 30 June 2026, two thirds shaded as earnings), `scalemap` (world map, dots country by country, counter to 7,000+; dot density is illustrative and labelled so, because NBIM's holdings list couldn't be reached; Norway outlined, since the fund invests abroad), `drill` (cross-section, oil struck on "Ekofisk"). The oil crash uses the existing `chart` with BP's North Sea crude prices (fact sheet row 40). Regent Street got a 25% ring (`badge` on `photo`) on the words "a quarter-share", rather than highlighting a physical part of the street, which would mislead. New cues `{wrote}` and `{quarter}` cost no credits (cue markers don't change the voice cache). **Full-quality render done (3 December):** `out/norway-fund.mp4`, 1920×1080, 8:57, -14 LUFS, 345 MB, 32 minutes to render (it survived a container restart; only `pipeline/master.sh norway-fund` had to be re-run). Not in the repo. It was sent to the owner in the chat, because the Google Drive connector only uploads files up to 10 MB: the owner saves it to the Drive folder by hand. Contact sheet: `out/norway-fund-contact-sheet.jpg`; credits for the description: `out/norway-fund-credits.txt`. **Next:** the owner watches it and approves it (the last approval gate), then the title, thumbnail and description, and the upload. The environment now also allows `elevenlabsusercontent.com` (ElevenLabs downloads).

**Owner's requests, 1 December:**
- **A signature music sting for the 3-second channel intro**, the same in every video, so it sticks in viewers' minds. The current sting is a generic one from the free effects pack. **Approved 1 December:** make 3 or 4 options for the owner to pick by ear (ElevenLabs' music generator, after checking its licence allows channel use, and a few composed in code).
- **Music in the second half ("Thinking Music", from "Now, back to Norway"):** the owner said it may be music "we didn't like", but said to leave it as is since it is already in the draft. Nothing on file says the owner rejected it. Ask once when the music comes up.
- **YouTube channel setup:** the owner is doing it now, from a checklist page: https://claude.ai/artifact/UuM2jaSRmPT43rGXVwvmq5 (source `docs/channel-setup-page/`, from `docs/06-channel-setup.md`). Decision restated there: the spare Google account, a brand channel, the main account added as second owner. The channel is Money Stories Forever (@MoneyStoriesForever).
- **Channel set up and published (2 December):** profile picture, banner, watermark and description from `design/channel/` (re-make with `node design/channel/make_branding.cjs`; the published description is `design/channel/description.txt`). Credits (music, photos, Pixabay) go in each video's description, from the build's credits file. At the first upload, answer YouTube's "altered or synthetic content" question carefully: the narration is an AI voice.
- Script and visual feedback for future videos is in `docs/05` and `docs/13` (fewer questions, never re-ask the opening question, more ambitious explainer graphics).

**Waiting on the owner (none blocks the draft render):** a third calm music track (the two tracks total 6:13, so each starts again once); the name wall of real companies (needs NBIM's holdings list); the US shot before the end card.

The task, in order:

1. **Narration with James.** Use the `elevenlabs` engine (`"voice": {"engine": "elevenlabs", "voice": "GrVxA7Ub86nJH91Viyiv", "model": "eleven_v4"}`). The key is a network secret on the environment and already works. It costs about 8,200 credits (Starter plan, 40,000 a month, about 1,150 used). Lines are cached, so only changed lines cost again.
2. **Storyboard.** Rewrite `projects/norway-fund/script.json` for the whole of draft 3 (in `brief.md`), following `projects/norway-fund/storyboard-plan.md` and the mood rules in `docs/05-production-standards.md`. Replace the old draft-1 scenes and cuts.
   - Captions (`show`) use digits ("$2.3 trillion", "1965").
   - Use cues `{name}` for anything that must land on a word.
   - Opening order: hook, question, `[beat]`, the `ident` sting, title. Then the subscribe moment, and outro A on the `end` template.
3. **Placeholders (owner's request).** Every real footage or photo slot, and every graphic not built yet (`grid`, `document`, map dots, the three custom scenes), is a plain dark screen with a small icon and a label saying what is meant to go there (for example "FOOTAGE: offshore oil rig in a storm"). A `placeholder` template may need adding. This lets the owner judge what imagery fits while watching.
4. **Check one contact sheet,** then do a **draft render at half resolution** (`render.mjs --scale 0.5`, about 20 minutes) and send it to the owner. Line changes happen at this stage.
5. **Then:**
   - fetch real clips with `pipeline/media/pixabay.py`, using specific search words ("offshore oil rig", not "oil platform"), and let the owner pick
   - build the remaining graphics
   - one full-quality render, saved to the Google Drive folder

**Also to know:**
- **Pixabay key:** saved by the owner as the environment variable `PIXABAY_API_KEY` on the youtube-money environment (1 December 2026), so every new session has it. Not yet tested: check it with one `pipeline/media/pixabay.py` search at the start of step 5. Pexels keys are paused.
- **Model:** the owner may use Fable for steps 2 and 3, then Opus for the rest.
- **Still open, not blocking:** the title (working title "How Norway Built the Biggest Wealth Fund on Earth"); whether the sample's sound effects are fine; channel artwork.
- **Music:** keep the quiet bed. It now switches once, at the "back to Norway" part card (`"then"` in the script's `music`).

## Standing instructions from the owner

### Saving work (owner's instruction, 13 Nov 2026)
- The repo's **default branch** is the main line and must always hold the complete, latest work. It is currently `claude/blissful-cannon-vqzf8t`; the owner may rename it, so check which branch is the default.
- Commit and push as you go to the session's own branch.
- **At the end of each session, open a pull request from the session's branch into the default branch and merge it without asking the owner.** This is pre-approved. If the session is already working on the default branch, pushing to it is enough.
- If the merge has conflicts or fails, do not force anything. Leave the pull request open and tell the owner plainly what happened.
- Never force-push or rewrite history on the default branch.

### Working style
- **Keep usage down.** The owner's Claude limit is tight. Check still frames before rendering, avoid repeat full renders, don't redo research that's already in the docs, and stop cleanly with a progress note if the limit is close.
- **Approval gates:** the owner approves the topic, then the script, then the finished video. Don't start production on an unapproved script.
- **Facts:** every claim in a script needs a source in that project's fact sheet. Never state a figure from memory as verified.
- **No false endorsements.** Don't write claims that the channel uses products it doesn't use.

## Practical notes
- Use the **youtube-money** cloud environment. It installs the pipeline tools at session start and allows the stock-photo, voice-model and YouTube sites.
- Files over 100 MB can't go in the repo. The Google Drive connector only uploads files up to 10 MB, so send finished videos to the owner in the chat (SendUserFile) and ask them to save it to the Google Drive folder "YouTube Business - Videos" (ID `1LdoEe4r0zkBtsIfB1xwNxtO8sE35HYvY`) and commit only small previews.
- Render with the default graphics setting in `pipeline/video/scripts/render.mjs`. The "swangle" setting is about ten times slower on this machine.
- A video is `projects/<id>/script.json` only: words plus a storyboard naming a template per scene. Build with `pipeline/build.sh <id> [--cut name]`; add `--no-render` while storyboarding, and check one contact sheet (`render.mjs --sheet 2`) before any render.
- New tools since the environment was made: run `pipeline/setup.sh` if the listening check or a voice model is missing (`pipeline/setup.sh chatterbox` for the 3.3 GB expressive voice).
- Wikimedia Commons throttles this machine's shared address hard. Search sparingly, and expect downloads to need retries.
- Sound and music licences: `pipeline/audio/LICENCES.md`. Music is CC BY, so the credits file from each build must go in the video description.
- Research tools: `tools/yt_search.py` (YouTube view counts for a topic) and `tools/yt_handle_check.sh` (handle availability).
- Channel: **Money Stories Forever**, handle **@MoneyStoriesForever** (owner, 2 December 2026). The Norway video already uses it (the `ident` sting and the corner mark); the sting shrinks long names to fit one line. Narrator: ElevenLabs "James - English Story Teller" (the owner's choice; final once heard on the full script). Parked: mascot, AI-generated cinematic clips.
