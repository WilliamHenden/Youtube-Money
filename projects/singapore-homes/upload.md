# Singapore video: upload checklist

*Prepared 22 December 2026. Only after you have watched the final video and are happy with it.*

**Two ways to upload.** By hand, with the steps below. Or, once YouTube is connected on the HQ dashboard, Claude uploads it (`tools/yt_upload.py`, details in `upload.json`) and you do only three things in Studio: Test & Compare (step 4), the end screen (step 7), and each Short's related video (`shorts.md`).

## Before uploading
- [ ] Watch `singapore-homes.mp4` (in the project thread and Library) and the three Shorts. If you want changes, tell Claude first: small line or picture changes are quick.
- [ ] Listen for these names: Bukit Ho Swee, Tiong Bahru, Central Provident Fund.
- [ ] Save the video to the Drive folder "YouTube Business - Videos".

## Upload (YouTube Studio → Create → Upload video)
1. **File:** `singapore-homes.mp4` (9:24, 1080p).
2. **Title:** Singapore Made Everyone a Homeowner. There's a Catch. (other options in `packaging.md`).
3. **Description:** paste all of `projects/singapore-homes/description.txt` (in the project thread and Library): the summary, the chapters, the sources and the credits.
4. **Thumbnail:** Test & Compare with all three in `out/singapore-homes-thumbnails/` (`test-1-99-years.jpg`, `test-2-9-in-10.jpg`, `test-3-expiry.jpg`). If Test & Compare isn't offered, use `test-1-99-years.jpg`.
5. **Audience:** "No, it's not made for kids."
6. **Show more:**
   - **Paid promotion:** leave unticked.
   - **Altered or synthetic content:** **No**, as for the earlier videos: real footage, our own graphics and an AI voice reading our own script. (The fire footage is labelled "Illustrative footage" on screen.) Ticking "Yes" is allowed if you'd rather be extra safe.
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
