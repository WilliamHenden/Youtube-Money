# Catchiness playbook (from video 4 onwards)

*Written 9 December 2026, overnight, at the owner's request ("the videos are professional but lack catchiness"). **Everything here is PROPOSED: waiting for the owner's OK.** Nothing in it applies to video 3 (Dubai), which is in production. The matching rules for script sessions are in `docs/13-script-playbook.md` section 9, marked the same way. Once the owner approves, add a row to `docs/16-owner-feedback-log.md`.*

**The three biggest changes, in one line each:**
1. **A 30-second hook that starts in a moment, not a statistic,** and promises the video's best story.
2. **A story spine with a forward promise every 60–90 seconds,** instead of explanation followed by explanation.
3. **A livelier voice** (one of three new options, below) **and one wry line every 90 seconds or so.**

---

## 1. What's holding the videos back

*Evidence: the three scripts (Norway, America, Dubai draft 1), their briefs and the owner's notes in docs/16. There is **no performance data in the repo yet** (no click-through rate, no retention graph), so this is a reading of the scripts, not of viewer behaviour. The retention graphs due around 20 December should be added to this file and will overrule anything here.*

| Area | What's happening | Why it costs viewers |
|---|---|---|
| **Hook** | The hooks run **117–139 words, about 46–55 seconds** at James's pace. Our own blueprint (docs/05 §2.3) says 20. Norway's opens like an encyclopedia ("Norway has the largest sovereign wealth fund in the entire world, currently valued at…"). Dubai's question arrives at about 50 seconds. | Most people decide in the first 15–30 seconds. A hook made of figures confirms the title but adds nothing the viewer didn't already click for. |
| **The best story is hidden** | Dubai's strongest material (the 2009 crash, Abu Dhabi's $10 billion, the tower renamed on opening night) starts at about 5:45 and isn't hinted at before. America's Nixon and Bretton Woods story isn't teased either. | A viewer can't stay for a story they don't know is coming. |
| **Lecture transitions** | Straight after the sting, both America and Dubai say "To understand how / To see why, it helps to know…". | It's the sound of a teacher starting a lesson, at the exact moment viewers check whether to stay. |
| **Structure** | Explanation, then more explanation. Dubai's fee section is five fees in a row (330 words) with nothing at stake. Re-hooks exist but are rare (Norway's "To see how easily, you only have to look across the water" is a good one). | Tension only comes from wanting to know what happens next. Lists and background don't create it. |
| **Flat tension** | The narrator is always calm, fair and even. The "economists can't agree" paragraphs are honest but end with no edge. | Fairness is right for the channel; flatness isn't. Disagreement can be a fight with stakes. |
| **Voice** | James read the Dubai sample at **about 153 words a minute** (measured tonight), slower than the 190 noted for Norway, with an even, bedtime-story tone. | Calm is credible but sleepy. Faster, warmer narrators are the norm in popular money explainers. |
| **Humour** | Some good lines ("Which isn't the best start in life", the gift-voucher comparison, "Sadly, the rest of us don't get to print our own currency", the relative who bailed you out), but they're rare and bunched near the end. | A smile every minute or two is what makes a documentary feel like a person talking. |
| **Visuals** | Strong graphics, stock footage, no photo over 7 s. Judged from the storyboards only. What's missing is a **recurring visual device** (a running tally, a receipt that grows, a map that fills in) that tracks the story's question. | A device the viewer can watch build up is a reason to keep watching. |
| **Titles and thumbnails** | Good, and researched each time. Titles are clear questions; thumbnails are clean. The gap is the link to the hook: the first 5 seconds don't show the thumbnail's picture or say its words. | Viewers who click a picture want to see it straight away. |

---

## 2. Voice: three new options

**Listen on your phone:** https://claude.ai/artifact/LMfaWxRoE5U7zDoVdrApXt (private page, one play button per voice), or the files in `design/voice-options/` (open them in the Claude app or on GitHub). All four read the same 104 words, the opening of the Dubai script, on the channel's model (`eleven_v4`), at the same loudness, so only the voice differs.

| File | Voice | Pace on the sample | Saved in ElevenLabs as |
|---|---|---|---|
| `0-current-James.mp3` | Current: James, calm British storyteller | about 153 words a minute | (preset) |
| `A-bright-londoner.mp3` | British man, early 30s, warm, bright, London accent, explainer-YouTuber energy | about 176 | MSF option A - Bright Londoner (`F37lcYrtawB6dUhUiQFy`) |
| `B-wry-presenter.mp3` | British woman, mid 30s, lively, dry wit, radio-presenter style | about 166 | MSF option B - Wry Presenter (`dkjcZDav3282x7K6VQe5`) |
| `C-scottish-storyteller.mp3` | Scottish man, 40s, warm, slightly gravelly, gentle Edinburgh accent, dry wit | about 167 | MSF option C - Scottish Storyteller (`kYwHd1LpmtQ8DS7JQlf0`) |

- `design/voice-options/as-designed/` holds each voice's take from the voice designer itself (a different model), in case one sounds better there.
- All ten takes were checked by transcription: every word was heard back as written. One slip: the listening check heard B's "nearly" as "merely", so check that line by ear.
- **My recommendation:** try **A** first for a clear step up in energy while staying British and credible; **C** is the most distinctive and memorable, if the accent suits you. Claude can't listen, so your ear decides.
- **Switching is cheap:** change one `voice` id in the next video's `script.json`. A new voice means re-voicing the whole script (about 9,000 credits), so switch at the start of video 4, not mid-video. The Norway, America and Dubai videos keep James.
- **Cost tonight:** about 3,900 credits (voice design plus four reads). The account has about 15,300 left this month, enough for the Dubai narration (about 9,000).

---

## 3. Hooks: a strong opening for this channel

**The shape (about 80–90 words, about 30 seconds: roughly a third shorter than now):**
1. **A moment, not a statistic.** Start with a person, a scene, an object or a decision ("In 1958, Norway's government asked its geologists…"). The big number comes second, as the stakes.
2. **The stakes, in the viewer's life.** One line that puts the viewer in the story: their phone, their holiday, their pension, their rent.
3. **The contradiction.** The fact that shouldn't be true ("and yet the world keeps lending").
4. **A promise of the best story.** Name, without explaining, the video's most dramatic moment ("…which is why the tallest building in the world isn't called what it was meant to be called"). This is the open loop the climax pays off.
5. **The one question, then the beat.** Short, and the title's question in plain words.

**Checks:** the first line shows the thumbnail's picture or says its idea; under about 35 seconds when read at the voice's pace (James's 153 words a minute makes 90 words about 35 seconds); one number at most in the first sentence; no "in this video" or greetings; every fact in the fact sheet.

### Five rewritten hooks

*Norway, America and Dubai use only facts already in their fact sheets. Japan and Zimbabwe are planned videos: figures in square brackets are from memory and must be checked and sourced before use.*

**1. Norway (published)**
- *Before (about 46 s):* "Norway has the largest sovereign wealth fund in the entire world, currently valued at around two point three trillion dollars. That's at least six hundred billion dollars more than the next largest fund on the planet…"
- *After (about 30–35 s):* "In nineteen fifty-eight, Norway's government asked its geologists whether there was anything worth finding under the sea. They wrote back that the chances of finding coal, oil or sulphur could be discounted. Eleven years later, an American company drilled one last well, mainly to avoid paying a penalty. If you've bought a phone or filled up a car lately, you've probably made a little money for the fund that well paid for. Britain had oil in the same sea, and it has no fund at all. So what did Norway do that Britain didn't? `[beat]`"
- *Why:* opens on a scene and a mistake, ties it to the viewer, and plants the "last well" story.

**2. America (published)**
- *Before (52 s):* opens "America owes more than forty trillion dollars. Less than ten years ago, it was twenty trillion…"
- *After (about 30–35 s):* "Every day, before it has paved a single road or paid a single soldier, America pays close to three billion dollars in interest. Its debt has doubled in under a decade, to more than forty trillion dollars. If you or I borrowed like that, the bank would have cut us off years ago. And yet the whole world keeps queuing up to lend it more, and part of the reason goes back to a deal struck in a hotel in New Hampshire in nineteen forty-four. So how does America get away with it? `[beat]`"
- *Why:* starts on a daily cost the viewer can feel, and promises the Bretton Woods story.

**3. Dubai (video 3; for comparison only, not a change to its script)**
- *Before (55 s):* four paragraphs, the question at about 50 seconds, the 2009 story not mentioned.
- *After (about 30–35 s):* "In Dubai, you could earn a fortune this year and hand none of it to Dubai in income tax. Yet its government plans to spend about twenty-seven billion dollars in twenty twenty-six, and of the money it expected to collect in twenty twenty-four, only about four percent was oil money. If you've ever stayed in a Dubai hotel, you've paid a little of the bill. And once, when the bills all came due together, the emirate next door paid, which is why the tallest building in the world isn't called what it was meant to be called. So who's paying? `[beat]`"
- *Why:* the viewer is in the story by the third sentence, and the Burj Khalifa payoff at 7 minutes now has a reason to wait for it.

**4. Japan's debt (planned, ranked 3rd)**
- *After:* "Japan owes [about two and a half times] everything it produces in a year, far more for its size than America. When [Greece] borrowed on that scale, it needed a rescue. Japan has borrowed like this for [thirty years], and the crisis everyone predicted never came. Now its interest rates are rising [for the first time in a generation], and the people who'll find out whether the trick still works are Japan's own savers. So how has Japan got away with it for so long? `[beat]`"
- *Why:* picks up where the America video ended ("owing it to yourself"), with a deadline that makes it urgent.

**5. Zimbabwe's $100 trillion note (planned, ranked 4th)**
- *After:* "You can buy a hundred trillion dollar banknote online today for [about the price of a takeaway]. When it was printed, in [two thousand and eight], it wasn't enough for [a bus ticket]. [Thirty years earlier], one Zimbabwe dollar was worth [more than an American one]. That's fourteen zeros in a single lifetime, and every step of the way someone in charge thought printing more was the answer. So how does a country get from there to here? `[beat]`"
- *Why:* starts with an object the viewer can hold and a price they understand.

---

## 4. Script style: keeping people watching

These add to `docs/13-script-playbook.md`; nothing here overrides the owner's earlier rules (few questions, no chapters, plain words, the fixed outro).

**Pacing and sentences**
- **The hook's question by about 0:30, the first answer by 2 minutes.**
- **Vary the length on purpose:** most sentences 10–20 words, then a short one (3–6 words) to land a point, about once a paragraph. Full sentences, never strings of fragments (docs/13 §5).
- **One number per sentence** in the hook and at every reveal.
- **Cut "background" paragraphs** that don't move the story. If the viewer needs context, give it inside a scene ("When the oil was found, Norway had almost nobody who understood the business").

**Tension**
- **Every section has something at stake:** a deadline, a risk, a rival, a person who could lose. Dubai 2009 has a date (14 December) and a bill ($3.5 billion); that is tension. A list of fees has none until you give it one.
- **Turn the fair-minded "both sides" paragraph into a fight with stakes:** name who argues what and what happens to the viewer if each side is right.

**Open loops and re-hooks (every 60–90 seconds)**
- **Plant the climax early** (in the hook, or by 1:00), pay it off late.
- **A forward promise as a statement, not a question** (the owner's two-question rule stays): "That sounds safe enough. It wasn't, and in nineteen eighty-six Norway found out why." "Hold on to that tower; it comes back into the story."
- **Close one loop, open the next** at the end of each part, so there is always one thing the viewer is waiting for.
- Mark each re-hook in the outline with its time, so a script session can see the gaps.

**Humour**
- **One wry line every 90 seconds or so,** never a joke for its own sake. It comes from the facts: an understatement, an everyday comparison, a dry reaction. Our best so far: "Which isn't the best start in life." "Sadly, the rest of us don't get to print our own currency." "Nobody mentions the money, but nobody quite forgets it either."
- **Never at the expense of real, named private people,** and never about suffering (job losses, poverty, hyperinflation's victims).

**Strong endings**
- **Answer in three sentences, then one lesson, then a final line with a twist or a smile,** then the fixed outro. America's last line is the model.
- **The last story beat should be a payoff the viewer was promised,** not a new fact.

### Before and after, from our own scripts

**Lecture transition (America, just after the sting)**
- *Before:* "To understand how, it helps to know what this debt actually is, because it isn't one giant loan from one giant bank."
- *After:* "Most people picture America's debt as one giant loan from one giant bank. It's really millions of small IOUs, and you could buy one yourself this afternoon for a hundred dollars."

**A list with no stakes (Dubai, the fees section opening)**
- *Before:* "Say you fly in for a week's holiday. Every night in a five-star hotel adds a charge called the Tourism Dirham…"
- *After:* "Say you fly in for a week's holiday. You won't pay income tax, but you'll start paying for the city the moment you check in. Watch how it adds up. Every night in a five-star hotel adds a charge called the Tourism Dirham…" (with the running-receipt graphic growing line by line).

**Re-hook as a promise (Dubai, the end of the fees)**
- *Before:* "The money still comes out of people's pockets. It just comes out a little at a time, and some of it comes from people who are only passing through."
- *After:* (keep both sentences, then add) "Fees work well while a city keeps growing. But Dubai's growth was built on borrowed money, and in two thousand and nine, the bill came due."

**Background into a scene (Dubai, the oil myth)**
- *Before:* "To see why, it helps to know that Dubai is one of seven emirates, which together make up the United Arab Emirates."
- *After:* "Dubai did strike oil, in nineteen sixty-six. But almost all of the country's oil lies under its neighbour, Abu Dhabi, which has well over nine tenths of it. Dubai's share was a sliver."

**Fairness with an edge (America, the end of the catch)**
- *Before:* "As for how worried we should be, honestly, economists can't agree."
- *After:* "So should anyone be worried? Economists split into two camps, and which one is right could matter for what your savings are worth one day." (This uses one of the two allowed question moments; otherwise make it a statement: "Economists split into two camps, and which one is right could matter for your savings.")

**Re-hook done well (Norway, keep doing this)**
- "Keeping the money still doesn't explain the fund, though, because money you collect can just as easily be money you waste. To see how easily, you only have to look across the water."

---

## 5. Decisions for the owner

1. **Voice:** A, B, C, or keep James. (Or "try two of them on a full minute", about 2,000 credits.)
2. **Approve the rules** in `docs/13-script-playbook.md` §9 (proposed), all or some, for video 4 onwards.
3. **Dubai (video 3):** leave as is (the default), or take the 25-second hook above before narration. That is the other session's call with you; nothing has been changed.
4. **Humour level:** one wry line every 90 seconds, more, or less.
5. **The running visual device** (tally, receipt, map that fills in) as a standard part of every video's visual plan.
