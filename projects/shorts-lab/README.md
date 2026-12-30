# Shorts lab

Two demo Shorts and the 100-idea list, made 30 December 2026 at the owner's request. Nothing here is approved for upload.

- `ideas.py`: the 100 ideas and the best ten with scripts (the one source; the page and `docs/21-shorts-ideas.md` are built from it: `python3 ideas.py --doc`).
- `page/`: the owner's page. `python3 page/build.py OUT_DIR`, put the videos and pictures beside it, publish to the same link (in docs/21). Picks are in its database, document `answers/shorts`.
- `script.json`: the words of both demos (`rome`, `penny`). Voice: `.venv/bin/python pipeline/voice/tts.py shorts-lab --cut rome` (cached, so rebuilding is free).
- `daft/`: the stickman kit. `draw.js` draws people, `rome.js` is the full story, `hooks.js` the five-second openings. In that folder: `python mix.py rome OUT.wav`, then `node render.mjs rome OUT.mp4 --audio OUT.wav`. A 45-second Short renders in minutes.
- `penny3d/`: the 3D scene (Blender as a Python package: `pip install bpy` in a Python 3.13 environment). `python scene.py FRAMES_DIR 540 8` carries on where it stopped; a second copy with `REV=1` works from the end. Around 50 minutes for 36 seconds at half size. Then `node daft/render.mjs penny OUT.mp4 --bg FRAMES_DIR --audio OUT.wav`.
- Both loop: the last line leads into the first, the last picture is the first picture, and the ends of the music and sounds wrap round to the start.
- Cost: 1,122 ElevenLabs credits for both. The five files in `audio/` were made with ElevenLabs (see `pipeline/audio/LICENCES.md`). The API key can't make sound effects, so those came from the ElevenLabs connector.
- Fonts: Permanent Marker (Apache 2.0), Patrick Hand (OFL).
