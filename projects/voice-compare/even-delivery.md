# A more even narrator (2 January 2027)

The owner said James goes "up and down" too much and wants emphasis only on the interesting bits. Tested on the "credit card" passage of the Fake Rockefeller (347 characters, about 20 seconds). One take each, so a small sample. Movement is the pitch travel in semitones per second of voiced speech, measured by autocorrelation.

| Take | Model and settings | Movement | 10–90% range (semitones) |
|---|---|---|---|
| James as now, line by line | `eleven_v4`, his own settings (stability 0.1) | 33.9 | 9.8 |
| James, line by line | `eleven_v4`, stability 0.5 / 0.8 / 1.0 | 31.9 / 38.1 / 35.6 | 9.8 / 10.2 / 11.3 |
| James, whole passage in one go | `eleven_v4`, 0.5, no tag / 0.8 with `[calm, level voice]` | 30.2 / 29.5 | 10.7 / 9.9 |
| **James, whole passage** | **`eleven_multilingual_v2`, stability 0.75, style 0** | **21.5** | **7.5** |
| Jack, same settings | v2 | 22.5 | 7.9 |
| Frederick, same settings | v2 | 24.2 | 7.6 |
| Nathaniel, same settings | v2 | 30.5 | 10.1 |

- **What works:** the older model with high stability. On `eleven_v4`, raising stability made no clear difference.
- **Cost:** ElevenLabs charged 139 credits for 347 characters on v2 (0.4 a character), so a 9-minute script is about 3,500.
- **How to use it:** give the script one line per paragraph (`|` splits the captions), so the voice doesn't start afresh on each sentence. James on v2 reads faster: pace 0.92 matched the other clips.
- Clips: project files, `fake-rockefeller/voice-test/`.
