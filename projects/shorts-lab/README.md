# Shorts lab

**Newest: "$1 a day for 50 years" (1 January), in `dollar/`, read by Drew, the owner's pick for the Shorts voice. Read `dollar/README.md` first.** The Cash Machine series (31 December) is in `wish/`; the owner called it "okay", so don't make more of it unless asked.

**Topics (owner, 1 January 2027):** only ideas that make you think "that's interesting", no silly what-ifs. The short list is `SHORT` in `ideas.py`.

Where the Shorts house style lives (docs/05). Two demo Shorts were made on 30 December 2026; on 31 December the owner chose the penny (3D) look and dropped the Roman paper one. Nothing here is approved for upload.

- `ideas.py`: the ideas and the first eleven with scripts (the one source; the page and `docs/21-shorts-ideas.md` are built from it: `python3 ideas.py --doc`).
- `page/`: the owner's page. `python3 page/build.py OUT_DIR`, put the videos and pictures beside it, publish to the same link (in docs/21). Picks are in its database, document `answers/shorts`.
- `script.json`: the words of both demos (`rome`, `penny`). Voice: `.venv/bin/python pipeline/voice/tts.py shorts-lab --cut rome` (cached, so rebuilding is free).
- `penny3d/stills.py`: one opening picture per topic in the house look (`python stills.py OUT_DIR 720 28 rats wee ...`), then add the hook words with `daft/render.mjs hook_rats DIR --stills 0 --bg DIR` (the picture must be called `f00000.jpg`).
- `daft/`: the dropped stickman kit; `penny.js`, `render.mjs` and `mix.py` in it are still used for captions and sound. `draw.js` draws people, `rome.js` is the full story, `hooks.js` the five-second openings. In that folder: `python mix.py rome OUT.wav`, then `node render.mjs rome OUT.mp4 --audio OUT.wav`. A 45-second Short renders in minutes.
- `penny3d/`: the 3D scene (Blender as a Python package: `pip install bpy` in a Python 3.13 environment). `python scene.py FRAMES_DIR 540 8` carries on where it stopped; a second copy with `REV=1` works from the end. Around 50 minutes for 36 seconds at half size. Then `node daft/render.mjs penny OUT.mp4 --bg FRAMES_DIR --audio OUT.wav`.
- Both loop: the last line leads into the first, the last picture is the first picture, and the ends of the music and sounds wrap round to the start.
- Cost: 1,122 ElevenLabs credits for both. The five files in `audio/` were made with ElevenLabs (see `pipeline/audio/LICENCES.md`). The API key can't make sound effects, so those came from the ElevenLabs connector.
- Fonts: Permanent Marker (Apache 2.0), Patrick Hand (OFL).
- **Trying voices (31 December):** `bash voices.sh NAME VOICE_ID` records the penny Short in another ElevenLabs voice (about 280 credits; no need to add the voice to the account first), `python3 quicken.py NAME 33` speeds it up without changing the pitch, and `BUILD=penny-NAME-q` with `daft/mix.py` plus `daft/render.mjs penny OUT.mp4 --build penny-NAME-q --bg FRAMES_DIR` lays it over the existing 3D frames. Tried: Axell 2mltbVQP21Fq8XgIfRQJ, Ad DEFpwxCUkrj3WAbTDRTZ, Verity oW8bn5YtBB89X2nJ0DT9, Liam VCgLBmBjldJmfphyB8sZ, Drew q0IMILNRPxOgtBTS4taI. All of them speak about as slowly as James on `eleven_v4`, so the pace comes from quickening.
