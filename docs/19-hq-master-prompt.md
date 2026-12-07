# Master prompt: YouTube HQ

*Written 7 December 2026 with the owner, from their own draft (made in a voice call with Claude), reviewed and adjusted: Money Stories Forever added as the first channel, a private GitHub repo so laptop and phone stay in sync, phone access on home Wi-Fi with a PIN plus the GitHub app, channel status read live from each channel repo's STATUS.md (no copying), statuses for faceless channels, and low ongoing usage. Paste everything below the line into a fresh Claude Code session on the laptop, opened in an empty folder such as `~/YouTube-HQ`.*

---

I run YouTube channels, and my ideas, plans and to-dos are scattered across lots of separate Claude sessions. I want one organised home for all of it: a "YouTube HQ". I'm not a developer: explain things in plain English and keep replies short.

Build it in this folder, in two parts:
1. **A knowledge base of plain Markdown files**: the single place for the big picture (what's important now, to-dos, ideas, each channel's video queue).
2. **A local dashboard website** on my laptop that shows those files as clickable sections and updates live when a file changes.

I'll keep chatting with Claude in the Claude desktop app (and sometimes from my phone). The dashboard is my organised view, not a chat window. Do NOT use the Claude Agent SDK or any API key; everything must work on my existing Claude subscription.

## Ground rules (important)
- **This HQ is an extra, not a replacement.** Never change, move or delete anything outside this folder, and never edit my channels' own repositories from here: only link to them. If I stop using the HQ, everything else must carry on exactly as before.
- **Keep my Claude usage low.** The dashboard itself must cost no Claude usage to run (it's ordinary code on my laptop). Sessions read only `now.md` and `todo.md` at the start, keep every file short, and never read the whole HQ unless I ask.
- No external services, no database, no tracking. The only outside service is the private GitHub repo below.

## 1. Sync: a private GitHub repo
- Make this folder a git repository and create a **private** GitHub repo for it called `youtube-hq` (use the `gh` command if it's installed and logged in; otherwise walk me through making it on github.com, step by step).
- Laptop sessions and cloud sessions (when I'm on my phone) both read and write this repo, so it stays in sync. Every session that files something commits and pushes at the end of its reply. Never force-push. If a push or pull conflicts, stop and tell me plainly.
- On my phone, away from home, I'll read the files in the GitHub app; Markdown there must look tidy.

## 2. Folder structure
Markdown files, with short frontmatter where useful (title, status, date, channel):

```
YouTube-HQ/
  CLAUDE.md          # filing rules for every session (section 4)
  now.md             # what matters right now: top priorities, this week's focus (keep under ~30 lines)
  todo.md            # master checklist with - [ ] / - [x] (move done items to done.md weekly)
  done.md            # finished to-dos, newest first
  ideas/
    inbox.md         # quick capture: one line per idea, sorted into a channel later
  channels/
    money-stories-forever/
      channel.md     # frontmatter: name, repo URL, branch; plus a line on what the channel is
      notes.md       # what's working, performance notes I add by hand
    _template/       # copy of the above, used to add a channel quickly
  repos/             # git-ignored: the dashboard's own read-only copies of each channel repo
  dashboard/         # the website code
  README.md          # how to start the dashboard and use the HQ day to day
```

**Video statuses** (my channels are faceless, made by Claude with a code pipeline; there's no filming): `idea` → `scripting` → `script approved` → `in production` → `draft review` → `scheduled` → `published`.

**Each channel's own repository is the source of truth for that channel.** Every channel repo has a short `STATUS.md` at its top (frontmatter: channel, handle, repo, ideas, updated; sections: Now, Video queue, Next steps, Ideas). Queue lines look like `- stage: Title (short note)`, using the stages above. The channel's sessions keep it current. **The HQ never copies a channel's queue, ideas, rules or scripts: it reads them from the repo** (section 5). Money Stories Forever's `STATUS.md` already exists in its repo; use it as the format. A new channel repo gets one from `_template`.

## 3. Seed content (real, not placeholders)
**Channel: Money Stories Forever** (@MoneyStoriesForever). Faceless money-story documentaries, about 9–10 minutes, plus 2–3 Shorts per video. Repository: `github.com/WilliamHenden/Youtube-Money`, branch `claude/blissful-cannon-vqzf8t` (its default branch). Its queue, next steps and ranked ideas come from its `STATUS.md` and `docs/18-video-ideas.md`: don't copy them in.

**now.md:** (1) read and approve the Dubai script (video 3); (2) check the America thumbnail test and both videos' click-through rates around 20 December; (3) decide the character channel's name and character.

**todo.md:** add the America video to the Norway video's end screen (if not done); approve the Dubai script; check A/B test results (~20 Dec).

**Second channel: not decided yet.** Put it in `ideas/inbox.md`, not in `channels/`: a comedy channel fronted by a simple character who teaches viewers silly things the wrong way (e.g. "how to kiss a girl": snogging the mirror; "how to pee in the snow"). The character should be very simple, or have one or two really weird features (an extremely big bum, not sexual). Name and character undecided (an alien called Leon, or Bob). It gets its own repository and its own `channels/` folder once I decide.

## 4. Root CLAUDE.md: filing rules for every session
- At the start, read only `now.md` and `todo.md`.
- File things as we go: a new idea for an existing channel → tell me to note it in that channel's repo (or put it in `ideas/inbox.md` if we're not in that repo); a cross-channel or new-channel idea → `ideas/inbox.md`; a task → `todo.md`; a change in priorities → `now.md`.
- Channel queues and ideas live in each channel's own repo (`STATUS.md`); never copy them into the HQ. For production work on a channel, open that channel's repository and follow its CLAUDE.md.
- Keep files short; update existing entries rather than adding duplicates.
- End a reply that filed something with one line saying what went where, then commit and push.
- Never touch anything outside this folder.

## 5. The dashboard
A lightweight local web app in `dashboard/`:
- **Stack:** a small Node server with few dependencies (for example chokidar to watch files, a Markdown renderer, a frontmatter parser) and a plain page that updates live (server-sent events). No build step if it can be avoided.
- **Layout:** dark mode, clean, easy to scan, and works on a phone screen too. Left sidebar: Now, To-do, Ideas, then "Channels", listing every folder in `channels/` automatically (except `_template`).
- **Channel repos:** for each `channels/*/channel.md`, keep a read-only clone of its repo and branch in `repos/` (git-ignored) and `git pull` it every 5 minutes (the clone uses my normal GitHub login; if it can't, say so on the page). The dashboard never writes to these clones.
- **Channel page:** tabs for Now and Next steps (from the repo's `STATUS.md`), Video Queue, Ideas (the file named in `STATUS.md`'s `ideas:`), Notes (the HQ's own `notes.md`), and a link to the repository. Show when the status file was last updated.
- **Video Queue:** cards grouped by stage (a simple kanban), parsed from the `- stage: Title (note)` lines in `STATUS.md`.
- **Overview page (home):** every channel's "Now" side by side, then my `now.md` and `todo.md`, so one glance shows everything.
- **To-do:** real checkboxes; ticking one updates `todo.md`.
- **Quick capture:** a box to add an idea or a to-do, choosing where it goes; it writes to the right file.
- **Sync:** when I tick or add something on the dashboard, commit and push it automatically. Pull the HQ from GitHub every 2 minutes, so things filed from my phone appear. If a pull or push fails, show a small warning banner; never force anything.
- **Running it:** `npm run hq` starts it on my laptop only (localhost). `npm run hq:phone` also lets my phone open it on the same home Wi-Fi, protected by a PIN I choose (stored in a local file that is git-ignored); print the address to type into my phone.
- **README:** how to start it, how to open it on my phone, and how to stop it.

## 6. How to work
- **Build stage 1 only (sections 1–5).** Section 7 is stage 2, for a later session: don't build it now, but keep the dashboard's layout ready for a chat box at the bottom of each page.
- Ask me only questions you genuinely need, then build.
- Build in stages and commit after each: files and CLAUDE.md first, then the dashboard, then test it end to end (edit a file and confirm the page updates live; tick a to-do and confirm the file changes; add an idea from the dashboard; confirm Money Stories Forever's queue shows from its repo's `STATUS.md`; check the phone mode works with the PIN).
- When done, give me the start command and a short guide to using it day to day, in plain English.

## 7. Stage 2 (a later session): talk to Claude from the dashboard
*Only when I say "build stage 2".* A chat box on the dashboard that sends my message to a Claude Code session and shows the reply, so the dashboard becomes my command centre on the laptop.
- **How:** the dashboard server runs the Claude Code command line in headless mode (`claude -p`, streaming JSON output), which uses my existing Claude subscription. No API key and no Agent SDK.
- **Which project it talks to:** the page I'm on decides. On a channel's page it runs in that channel's working folder; on the overview page it runs in the HQ folder, for things that apply to everything. A small dropdown next to the box shows the target and lets me change it. Don't guess the project from my words.
- **Working folders:** a separate writable clone per channel in `workspaces/` (git-ignored), not the read-only copies in `repos/`. The session follows that repo's own CLAUDE.md, including how it saves and merges its work.
- **Conversations:** one ongoing conversation per target (resume it by its session id), a "New conversation" button, and the reply streamed in as it's written, with a one-line note for each action Claude takes (for example "edited STATUS.md").
- **Permissions:** headless sessions can't ask me to approve actions, so give them a safe allowed set (read files, search, edit files, and git commands to save and push) and no more. If Claude needs anything else (installing things, running scripts, deleting), it should say so in the reply and I'll do it in the Claude app.
- **What it's for:** planning, ideas, scripts and file edits. Video production (voice, footage, renders) stays in cloud sessions, which hold the voice key and the video tools; if I ask for that here, say so instead of trying.
- **Usage:** it costs the same as chatting in the app. Suggest a new conversation when one gets long, since long conversations cost more per message.
- **Test it:** send a message from the overview page and from a channel page, and check each reply came from the right folder.
