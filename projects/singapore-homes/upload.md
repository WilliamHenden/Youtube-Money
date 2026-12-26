# Singapore video: upload checklist

*Prepared 22 December 2026. Only after you have watched the final video and are happy with it.*

**Two ways to upload.** By hand, with the steps below. Or, once YouTube is connected on the HQ dashboard, Claude uploads it (`tools/yt_upload.py`, details in `upload.json`) and you do only two things in Studio: the end screen (step 7), and each Short's related video (`shorts.md`).

## Dates proposed to the owner (26 December 2026, not agreed yet)
| What | UK time | US Eastern |
|---|---|---|
| Main video | Sun 27 Dec, 15:00 | 10:00 |
| Short: fire | Sun 27 Dec, 20:00 | 15:00 |
| Short: payday | Tue 29 Dec, 20:00 | 15:00 |
| Short: 99 years | Fri 1 Jan, 20:00 | 15:00 |

Why: write-ups of Buffer's 2026 study (1.8M videos) put long videos best on Sunday at 10:00 and Shorts on Friday at 16:00; other studies (SocialPilot, 301k videos) prefer weekday afternoons, so this is a starting guess, not a proven time. The channel is too small (1,367 views) for its own figures to say. The three Dubai Shorts went out within 40 minutes of each other; spacing them follows `shorts.md`.

The owner's steps in YouTube Studio, on a computer (they want to do them ahead of time where possible, 26 December):
1. **As soon as it's uploaded and scheduled:** the end screen. (No thumbnail or title test: the owner picks one, 26 December.)
2. **After the main video goes live, before the first Short at 20:00:** the related video on all three Shorts in one go (YouTube only accepts a public or unlisted video).

## Before uploading
- [ ] Watch `singapore-homes.mp4` (in the project thread and Library) and the three Shorts. If you want changes, tell Claude first: small line or picture changes are quick.
- [ ] Listen for these names: Bukit Ho Swee, Tiong Bahru, Central Provident Fund.
- [ ] Save the video to the Drive folder "YouTube Business - Videos".

## Upload (YouTube Studio → Create → Upload video)
1. **File:** `singapore-homes.mp4` (9:24, 1080p).
2. **Title:** Singapore Made Everyone a Homeowner. There's a Catch. (other options in `packaging.md`).
3. **Description:** paste all of `projects/singapore-homes/description.txt` (in the project thread and Library): the summary, the chapters, the sources and the credits.
4. **Thumbnail:** the one the owner picks from `out/singapore-homes-thumbnails/` (asked 26 December). Set it as `thumbnail` in `upload.json` before uploading the main video.
5. **Audience:** "No, it's not made for kids."
6. **Show more:**
   - **Paid promotion:** leave unticked.
   - **AI use (altered or synthetic content):** **No** (owner's preference, 26 December). Checked against YouTube's help page, "Disclosing use of GenAI content":
     - Music: the rule covers AI music that's "the main focus of the video"; ours sits behind the narration. (An example lower on the page just says "AI generated music", so this is a fair reading, not a certainty.)
     - Pictures: all 43 clips and photos are marked by Pixabay as not AI-made; the rest is our own graphics. The AI-made thumbnail backgrounds are exempt.
     - Voice: James is ElevenLabs' licensed copy of a real narrator's voice, not presented as any named person. The page only mentions copying your *own* voice (exempt), so it doesn't settle this case.
     - YouTube can still add a label itself. The files in the shared folder carry a content-credentials tag naming Claude (it says "may have created or modified", origin "unknown"; it doesn't say AI-generated). YouTube says a label from such a tag can't be removed. Don't strip the tag to avoid a label.
   - **Tags:** Singapore, Singapore housing, HDB, public housing, 99-year lease, CPF, home ownership, economics, money.
   - **Language:** English. **Captions:** let YouTube make them, then check "Bukit Ho Swee", "HDB" and "CPF".
   - **Category:** Education.
   - **Chapters:** already in the description.
7. **Video elements → End screen:** the end card is on screen for the last 8 seconds. Add **Subscribe** over the round box and **Video → Best for viewer** over the big box.
8. **Visibility:** Unlisted (or Schedule). Wait until the checks finish and the HD version is ready, then publish.

## After publishing
- [ ] Upload the Shorts (steps in `shorts.md`), each with this video as its **Related video**.
- [ ] Pin a comment if you like (for example: "Would you buy a home that goes back to the state after 99 years?").
- [ ] After 2 weeks, check the click-through rate. Below about 3%: tell Claude, and we try a new title or thumbnail.
