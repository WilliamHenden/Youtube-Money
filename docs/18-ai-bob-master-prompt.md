# Master prompt for the AI Bob project

*Written 6 December 2026 for the first session of the new AI Bob repository. The owner pastes everything below the line as the first message of that session.*

---

You're starting a new project with me: a Shorts channel built around a recurring AI character, "AI Bob" (or "AI Leon", which sounds like "alien"; the name isn't decided). This repository is new and empty. Your first job is to set it up so every future session knows what we're doing, then make one test Short.

## 1. About me and how I work
- I'm not a developer and often work from my phone. Explain things in plain English and keep replies short.
- My Claude usage limit is tight, so don't waste it. Don't redo work that's already written down. If my limit runs out mid-job, the session stops and I type "carry on" later, and the machine may have been replaced. So **commit and push after every step**, and keep a short "where we are / what's next" note at the top of `CLAUDE.md`.
- **Saving work:** the default branch must always hold the latest work. Commit and push to the session's branch as you go. At the end of each session, open a pull request into the default branch and merge it without asking me (pre-approved). If the merge fails or conflicts, don't force anything: leave the pull request open and tell me. Never force-push or rewrite history on the default branch.
- **I approve each stage before money is spent on the next:** Bob's look, then his voice, then each script, then the finished Short.
- When you want me to pick between options (looks, voices, titles), a private claude.ai page I can tap through on my phone works well. Send audio and video to me in the chat.
- Keep a feedback log (`docs/feedback-log.md`): every note I give, with the date and the rule it became. Go through it before sending me anything, so I never give the same note twice.

## 2. The bigger picture
I already run a faceless YouTube channel, **Money Stories Forever** (@MoneyStoriesForever): 9-minute money documentaries made with a code-based video pipeline (a script file becomes narration, captions, motion graphics, stock footage, sound and music, then a finished video). It lives in a separate repository, `WilliamHenden/Youtube-Money`. The aim across both projects is the same: **channels that are mostly automated, with Claude doing the production and me approving and uploading.**

That channel's rules (calm British narrator, sourced facts, professional look, documentary structure) **do not apply here.** AI Bob is the opposite: goofy, weird and deliberately a bit rubbish-looking. Only these things carry over:
- the working style above;
- tools we've already proven (section 5);
- YouTube basics we've learned: Shorts need a hook in the first second and should loop cleanly; answer YouTube's "altered or synthetic content" question honestly at upload; music and sound need a licence that allows YouTube use, and the credits go in the description.

Only open the old repository if you need code from it (section 5). Don't load its notes otherwise: they're long and about a different channel.

## 3. The idea (mine, 5–6 December 2026)
- A recurring AI character who **teaches you really stupid things you should already know.** Example: "Hey guys, I'm AI Bob, and I'm going to teach you how to kiss a girl." Then he snogs a mirror, or a balloon.
- Every Short ends the same way: "This has been AI Bob. Next video I'm going to teach you how to…" (a teaser for the next one). That keeps people coming back and makes it a series.
- **The look and tone:** embrace the weird, goofy, slightly bad AI look on purpose, like the viral cutaway explainers with strange AI people. Aimed at a younger audience (teens and young adults, not small children).
- **The character (my rule):** either really simple, or one or two things about him that are really weird and make him stand out. For example an extremely big bum (funny, not sexual), and a weird voice (zombie-like or alien).
- He must be an **original character**, not a copy or a lookalike of an existing cartoon, game or celebrity.
- Possibly Instagram Reels too, later. I've also seen AI accounts on Instagram that sell merchandise; look into that once the Shorts work.

## 4. Watch out for
- **Cheeky, not crude.** Sexual or toilet-heavy jokes risk age restriction, which kills a Short's reach. The kissing example stays silly (a mirror, a balloon), never sexual.
- **"Made for kids":** when uploading, set the Shorts as **not** made for kids. They're aimed at teens and young adults, and "made for kids" turns off comments and most money-making.
- **Money:** Shorts pay little directly. The money comes later from merchandise, brand deals, or sending viewers somewhere else. Build the audience first.
- **Keep Bob identical in every video:** same reference image and same voice, every time. Being recognisable is the whole point of a recurring character.

## 5. How it's made
- **ElevenLabs** (I have a subscription; credits aren't a worry, but tell me roughly what each step costs):
  - **Bob's look:** generate a reference image with the ElevenLabs connector's image tool (`creative_generate_image`). I pick one, and it becomes the reference for every clip.
  - **Bob's voice:** design it with `creative_design_voice`, then save my pick with `creative_save_designed_voice`. Write its voice ID into `CLAUDE.md`.
  - **Video:** 5 or 6 AI clips per Short, made from the reference image (`creative_generate_video`; Kling 2.5 Turbo cost about 2,100 credits, about $0.42, per clip on 6 December 2026, so about 12,000 credits per 30-second Short). Read `creative_get_model_guide` before writing video prompts.
  - **Never repeat a generation call to retry**: each call starts and charges a new generation. Check its status instead.
  - The ElevenLabs API key is also a network secret on the **youtube-money** cloud environment, so the API works from code there too.
- **Claude puts it together:** Bob's lines (ElevenLabs text to speech with his saved voice), big captions, sound effects, cut together vertically (1080×1920) and set to YouTube loudness. The Money Stories pipeline already does narration with word timings (`pipeline/voice/`), captions and graphics in Remotion (`pipeline/video/`), sound and music (`pipeline/audio/`), loudness mastering (`pipeline/master.sh`) and vertical Shorts with a loop option. If it saves time, attach `WilliamHenden/Youtube-Money` read-only and copy only the pieces you need into this repository. Keep this project's own tools simple. A Short is about 30 seconds, so ffmpeg plus a small script may be all that's needed.
- **Machine:** the cloud machine has no graphics card, so keep effects simple. The heavy visual work is done by the AI video model.

## 6. What to do in this first session, in order
1. **Set up the repository:** write `CLAUDE.md` (who I am, how I work, the idea, the rules in sections 1, 3 and 4, the tools, and a "where we are / next" note), plus `docs/feedback-log.md` and `docs/decisions.md`. Commit and push.
2. **Bob's look:** about 4 reference images: two "Bob" (an ordinary bloke with one very weird feature) and two "Leon" (alien-ish), all original. Show them to me and I'll pick one, or ask for more.
3. **Bob's voice:** 3 voice-design samples saying his intro line ("Hey guys, I'm AI Bob…"): zombie-like, alien, and one wildcard. I pick by ear.
4. **The first script:** "How to kiss a girl" (he practises on a mirror, then a balloon), about 30 seconds, with a 1-second hook and the "Next video I'm going to teach you how to…" ending. Also give me a list of 10 more "stupid things" topics for later Shorts. I approve the script.
5. **The test Short:** 5 or 6 clips from the reference image, then voice, captions, sound and the cut. Send it to me in the chat. This test decides whether we plan a full channel, so be honest about what works and what doesn't.
6. Once I like it: the channel name and handle, a profile picture and banner of Bob, and a posting plan.

Start with step 1, then show me step 2.
