# Sound and music licences

Every sound file the pipeline can play is listed here with where it came from and what its licence allows.
Add a line whenever a file is added. Nothing goes into `library/` without one.

## Sound effects: `library/sfx/`

**All 27 files are from "SFX Kit" by Wyzowl, version 1.0.0.**

- Source: https://huggingface.co/datasets/wyzowl/sfx-kit (also https://github.com/wyzowl/sfx-kit)
- Licence: **CC0 1.0** (public domain dedication). Free for any use including commercial, no credit required. Full text in `library/sfx/LICENSE-SFX-KIT.txt`.
- Downloaded 13 November 2026.
- **How they were made:** the kit's own notes say every sound is synthesised by code, modelled on how real things make sound, and listened to and approved by Wyzowl before release. They are **not microphone recordings**. They replace the demo's home-made synthesised set with a designed, level-matched library, but if recorded sounds are wanted the roles in `library/sounds.json` can point at any other files.

| Role | Files |
|---|---|
| transition (scene changes) | whoosh-medium-soft, whoosh-slow-soft, reverse-whoosh-medium-soft, whoosh-medium-medium, swish-soft |
| pop (something appears) | pop-medium-in, pop-small-in, pop-medium-bubble, impact-light-firm, zip-in-soft |
| impact (something lands) | impact-medium-soft, impact-medium-firm, impact-heavy-soft, boom-hit-soft |
| reveal (major moments only) | shimmer-medium-bright, boom-hit-medium, sting-minimal-short, tone-ding-mid |
| tick (a small step, a number landing) | data-number-land, writing-pen-tick, click-tap-firm, impact-light-hard |
| draw (a line being drawn) | writing-marker-draw, zip-in-medium, swish-medium |
| riser (optional build before a reveal) | riser-1s-soft, riser-2s-soft |

`library/sounds.json` holds each file's length, sync point and level, copied from the kit's own data.

**Channel sting: `library/sfx/channel-sting.wav`** (the only file in the `sting` role since 2 December 2026, used for the intro and end card). Made for this channel with ElevenLabs Music v2.5 on the owner's paid Starter plan; ElevenLabs' music terms allow commercial use, monetised YouTube included, on paid self-serve plans. Owner's pick B4 from `design/channel/sting/` (`options/el-b3.mp3`), cut to 3.2 s with a fade. Don't register it with Content ID. The four old Wyzowl stings stay in the folder, unused.

## Music: `library/music/`

| File | Track | Author | Licence | Source |
|---|---|---|---|---|
| deliberate-thought.mp3 | Deliberate Thought | Kevin MacLeod | CC BY 4.0 | [incompetech.com](https://incompetech.com/music/royalty-free/music.html), downloaded 13 November 2026 |
| thinking-music.mp3 | Thinking Music | Kevin MacLeod | CC BY 4.0 | [incompetech.com](https://incompetech.com/music/royalty-free/music.html), downloaded 13 November 2026 |
| dreamer.mp3 | Dreamer | Kevin MacLeod | CC BY 4.0 | [incompetech.com](https://incompetech.com/music/royalty-free/music.html), downloaded 2 December 2026 (owner's pick for the Norway video's second half) |
| lightless-dawn.mp3 | Lightless Dawn | Kevin MacLeod | CC BY 4.0 | [incompetech.com](https://incompetech.com/music/royalty-free/music.html), downloaded 31 December 2026 (Pepsi video: cold open) |
| impact-prelude.mp3 | Impact Prelude | Kevin MacLeod | CC BY 4.0 | [incompetech.com](https://incompetech.com/music/royalty-free/music.html), downloaded 31 December 2026 (Pepsi video: subscribe moment) |
| rising-tide.mp3 | Rising Tide | Kevin MacLeod | CC BY 4.0 | [incompetech.com](https://incompetech.com/music/royalty-free/music.html), downloaded 31 December 2026 (Pepsi video: the night of the number) |
| bittersweet.mp3 | Bittersweet | Kevin MacLeod | CC BY 4.0 | [incompetech.com](https://incompetech.com/music/royalty-free/music.html), downloaded 31 December 2026 (Pepsi video: ending) |

- The four tracks added on 31 December are cut to their first 1 to 2.5 minutes with a fade.
- **CC BY means credit is required.** The exact credit lines are in `library/music/tracks.json`, and every build writes them into `out/<video>-credits.txt` for the YouTube description. A video using these tracks must carry that credit.
- CC BY 4.0 allows commercial use and monetised videos. The licence is stated on the composer's site: https://incompetech.com/music/royalty-free/licenses/ (he also sells a no-credit licence, which isn't needed while the credit is given).
- The YouTube Audio Library is still the safest free source, but its tracks can only be downloaded by signing in to YouTube Studio. To use one: download the MP3, put it in `library/music/`, add it to `tracks.json` and to the table above, and name it in the script's `"music": { "track": "..." }`.

## Older files: `sfx/`

The twelve files in `pipeline/audio/sfx/` were synthesised by `make_audio.py` for the Costco demo. They are the project's own work, so there is nothing to license. Only the demo uses them.

## Photos and maps

- Photos are fetched per project by `pipeline/media/commons.py`, which records each one's licence and credit in `projects/<id>/photos/credits.json`. It only accepts public domain, CC0 and CC BY.
- Map shapes come from Natural Earth (public domain) through the `world-atlas` package.

**America video music, 5–6 December 2026:** `library/music/el-us-hook.mp3`, `el-us-explain.mp3`, `el-us-history.mp3` and `el-us-ending.mp3` were made for this channel with ElevenLabs Music v2.5 on the owner's paid Starter plan, under the same terms as the channel sting (commercial use, monetised YouTube included). They are the only music in the America video (cold open, subscribe moment, the 1944–1971 story and the ending). No credit is needed, so the Kevin MacLeod credit is not needed in that video's description. Don't register them with Content ID.

**Dubai video music, 9 December 2026:** `library/music/el-du-hook.mp3` (cold open), `el-du-explain.mp3` (subscribe moment), `el-du-2009.mp3` (the 2009 debt story) and `el-du-ending.mp3` (the ending) were made for this channel with ElevenLabs Music v2.5 on the owner's paid Starter plan, same terms as the America pieces (commercial use, monetised YouTube included, no credit needed). The Shorts reuse them. Don't register them with Content ID.

**Singapore video music, 18 December 2026:** `library/music/el-sg-hook.mp3` (cold open), `el-sg-sub.mp3` (subscribe moment), `el-sg-clock.mp3` (the lease-clock stretch) and `el-sg-ending.mp3` (the ending) were made for this channel with ElevenLabs Music v2.5 on the owner's paid Starter plan, same terms as the Dubai pieces (commercial use, monetised YouTube included, no credit needed). The Shorts reuse them. Don't register them with Content ID.

**Shorts demos, 30 December 2026:** the music and sound effects in `projects/shorts-lab/audio/` (`daft-rome`, `wonder-penny`, `grunts`, `grunts-2`, `coins`) were made for this channel with ElevenLabs on the owner's paid Starter plan, same terms as the pieces above. No credit needed. The same goes for `caper-wish1` (music) and `be-specific-raw` (the machine's voice), made 31 December for the Cash Machine Short.
