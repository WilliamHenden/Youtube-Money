# Master prompt: YouTube HQ

*Written 7 December 2026 with the owner, from their own draft (made in a voice call with Claude), reviewed and adjusted: Money Stories Forever added as the first channel, a private GitHub repo so laptop and phone stay in sync, phone access on home Wi-Fi with a PIN plus the GitHub app, no copying of channel repos, statuses for faceless channels, and low ongoing usage. Paste everything below the line into a fresh Claude Code session on the laptop, opened in an empty folder such as `~/YouTube-HQ`.*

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
      README.md      # what the channel is, audience, goals, link to its repo
      queue/         # one file per video
      ideas.md       # this channel's ideas
      notes.md       # what's working, performance notes I add
    _template/       # copy of the above, used to add a channel quickly
  dashboard/         # the website code
  README.md          # how to start the dashboard and use the HQ day to day
```

**Video statuses** (my channels are faceless, made by Claude with a code pipeline; there's no filming): `idea` → `scripting` → `script approved` → `in production` → `draft review` → `scheduled` → `published`.

**Each channel's detailed rules stay in that channel's own repository.** The HQ's channel README links to it and says which repo a session should open for production work. Don't copy production rules, scripts or fact sheets into the HQ.

## 3. Seed content (real, not placeholders)
**Channel: Money Stories Forever** (@MoneyStoriesForever). Faceless money-story documentaries, about 9–10 minutes, plus 2–3 Shorts per video. Production repository: `github.com/WilliamHenden/Youtube-Money` (its own CLAUDE.md has all the rules). Queue:
- "Norway's $2.3 Trillion Vs Britain's Nothing": published (4 Dec 2026), with 2 Shorts published.
- "America's Infinite Money Glitch": published (6–7 Dec 2026). Shorts: 2 published, "The Only Year America Owed Nothing" scheduled. Thumbnail A/B test running (results about 20 Dec).
- Video 3: `idea`. Front-runner "Dubai Charges No Income Tax. So Who's Paying?"; also Venezuela, and "The $100 Trillion Banknote".

Ideas (into the channel's `ideas.md`, each one line with its twist): Dubai (no income tax, so who pays?); Venezuela (most oil, went broke: the opposite of Norway); Japan (owes more than America, why it doesn't matter); Ireland (the economy that "grew" 26% in a year); Singapore (swamp to richer than Britain); tax-haven islands with more companies than people; Iceland (let its banks fail, jailed bankers); Zimbabwe's $100 trillion note; De Beers (diamonds aren't rare); the one company behind most glasses. Note: these figures are unchecked; facts get checked in the channel's repo before any script.

**now.md:** (1) pick video 3's topic; (2) check the America thumbnail test and both videos' click-through rates around 20 December; (3) decide the character channel's name and character.

**todo.md:** add the America video to the Norway video's end screen (if not done); check A/B test results (~20 Dec); choose video 3.

**Second channel: not decided yet.** Put it in `ideas/inbox.md`, not in `channels/`: a comedy channel fronted by a simple character who teaches viewers silly things the wrong way (e.g. "how to kiss a girl": snogging the mirror; "how to pee in the snow"). The character should be very simple, or have one or two really weird features (an extremely big bum, not sexual). Name and character undecided (an alien called Leon, or Bob). It gets its own repository and its own `channels/` folder once I decide.

## 4. Root CLAUDE.md: filing rules for every session
- At the start, read only `now.md` and `todo.md`.
- File things as we go: a new idea → the right channel's `ideas.md` (or `ideas/inbox.md` if unsure); a task → `todo.md`; a video I commit to → a new file in that channel's `queue/`; a change in priorities → `now.md`.
- For production work on a channel, open that channel's own repository and follow its CLAUDE.md; the HQ only gets a short status update.
- Keep files short; update existing entries rather than adding duplicates.
- End a reply that filed something with one line saying what went where, then commit and push.
- Never touch anything outside this folder.

## 5. The dashboard
A lightweight local web app in `dashboard/`:
- **Stack:** a small Node server with few dependencies (for example chokidar to watch files, a Markdown renderer, a frontmatter parser) and a plain page that updates live (server-sent events). No build step if it can be avoided.
- **Layout:** dark mode, clean, easy to scan, and works on a phone screen too. Left sidebar: Now, To-do, Ideas, then "Channels", listing every folder in `channels/` automatically (except `_template`).
- **Channel page:** tabs for Overview, Video Queue, Ideas, Notes, and a link to the channel's repository.
- **Video Queue:** cards grouped by status (a simple kanban), read from each file's frontmatter; click a card to open it.
- **To-do:** real checkboxes; ticking one updates `todo.md`.
- **Quick capture:** a box to add an idea or a to-do, choosing where it goes; it writes to the right file.
- **Sync:** when I tick or add something on the dashboard, commit and push it automatically. Pull from GitHub every 2 minutes, so things filed from my phone appear. If a pull or push fails, show a small warning banner; never force anything.
- **Running it:** `npm run hq` starts it on my laptop only (localhost). `npm run hq:phone` also lets my phone open it on the same home Wi-Fi, protected by a PIN I choose (stored in a local file that is git-ignored); print the address to type into my phone.
- **README:** how to start it, how to open it on my phone, and how to stop it.

## 6. How to work
- Ask me only questions you genuinely need, then build.
- Build in stages and commit after each: files and CLAUDE.md first, then the dashboard, then test it end to end (edit a file and confirm the page updates live; tick a to-do and confirm the file changes; add an idea from the dashboard; check the phone mode works with the PIN).
- When done, give me the start command and a short guide to using it day to day, in plain English.
