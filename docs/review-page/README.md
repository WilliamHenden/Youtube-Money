# The owner's review page

https://claude.ai/artifact/GGXPmRDayUNuZRAWoqyrxW (private; slug `7ba3f76c-af7e-46ac-b0ae-5891af2992b7`). One place where the owner watches every finished video and Short, then presses **Approve** or **Ask for changes** (23 December 2026). Every finished video goes here, whichever chat made it. The link never changes.

The page (`index.html`) reads everything from its own database, so adding a video needs no change to it. Use the claude-artifacts tools.

## Add a video or a new version
1. `python3 docs/review-page/make_parts.py <video.mp4> /home/user/review-assets/<name>` makes web-sized parts under 32 MB and a poster. (Files under /tmp are refused when uploading.)
2. `upload_asset` the parts, the poster and any thumbnails (64 MB a call). Keep each `opaque_id`.
3. Write `items/<id>` (`db_write_files`; read it first if it exists, for `ifVersion`):
   - `title`, `description`, `kind` (`video` or `short`), `channel`, `order` (list position), `added`
   - `state`: `ready` (the owner can answer), `redoing` (nothing to play or approve; `note` says why), `uploaded` (on YouTube)
   - `seconds`, `parts`: `[{id, seconds}]` in order, `poster`: id, `thumbs`: `[{id, label}]`
   - `version`: 1, then **add 1 for each new version**, which asks the owner again and shows their last note
   - To keep an earlier draft for comparing, copy it to its own item with `state: uploaded` and a `note` saying so: it plays, but asks for no answer.
4. Tell the owner in one line that it's on the page.

## Read the answers
`db_list` collection `answers`: `{verdict: "approved" | "changes", note, version, at}`. Only an answer whose `version` matches the item's counts. The page doesn't wake Claude: the owner says "I've reviewed them" in the chat.

Approved means ready to go out, but only if what the owner watched was the finished file: an approved draft still needs the finished version put here and approved (owner, 2 January 2027). The upload still needs a date the owner has agreed to (`tools/yt_upload.py`). After uploading, set `state: uploaded`.
