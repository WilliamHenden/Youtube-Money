# Video 4 (draft 2): Singapore Made Everyone a Homeowner. There's a Catch.

> **Finished (22 December 2026):** full-quality video, three Shorts and remade thumbnails are with the owner for a last look. Two crowded labels fixed after the render ("Does it work?" at 5:55, the lease clock at 7:14). **Next:** the owner uploads (`upload.md`).
>
> **Earlier (22 December 2026):** the owner watched the draft: no more changes. Fixed: no swoosh between scenes (now the rule for every video), long subtitles wrap onto two lines, one fire shot of a European town swapped for smoke over hills. Shorts narrated (about 1,700 credits), payslip graphic moved clear of the Shorts' subtitles. Upload pack done: `description.txt`, `packaging.md` (thumbnails in `out/singapore-homes-thumbnails/`), `shorts.md`, `upload.md`. Full-quality render and the three Shorts rendering. **Next:** send them to the owner.
>
> **Earlier (18 December 2026):** draft 2 approved. Done: `make_script.py` → `script.json` (50 scenes and three Shorts; it stops if a word differs from sections 3 and 5); new graphics `leaseclock` and `cpf` in `pipeline/video/src/storyboard/templates-g.tsx`; Pixabay footage and photos (fire clips are graded black and white and captioned "Illustrative footage": no archive film of the 1961 fire is free to use); four music pieces made with ElevenLabs Music (`el-sg-hook`, `el-sg-sub`, `el-sg-clock`, `el-sg-ending`, about 1,125 credits). **One line changed after approval (18 Dec):** "not a fortune to pass on to your children" → "and that the land must one day be freed up for the next generation", because gov.sg says the 99-year lease is meant to "serve the needs of owners and their children" (row 29). Fact rows 12, 16, 17 and 29 are now read on the pages themselves. The National Library (NLB), 99.co, OECD and IPS pages block automated readers, so rows 1b, 5, 11b, 11c, 15b, 23, 26, 27, 28, 30, 32 and 34 stay at search level (⚠). Narrated with James (9:24; about 8,600 credits). **Half-resolution draft sent to the owner (18 Dec)** (`out/singapore-homes-draft.mp4`, not in the repo). **Next:** the owner's notes; then the Shorts, thumbnails, full render, upload pack.
>
> **Script progress (18 December 2026):** the owner read draft 1 and likes the idea. **Draft 2** applies the owner's notes: no comparisons with Britain (the channel is for a wider audience); smoother sentences that read in one breath, not stop-start; every abbreviation said in full first (Central Provident Fund, Housing and Development Board); narrator stays **James**. It also applies the quality review (docs/19): the best twist (the lease clock) is planted in the hook, the hook goes straight into the story (no title card), more footage and fewer number screens, and three Shorts written to the new Shorts rule (hook, one idea, answer, subscribe outro). Draft 1 is in `archive/brief-draft-1.md`. **Next:** the owner approves or changes draft 2; then the `fact-checker` agent and the ⚠ rows; then production.

**Status: SCRIPT APPROVED (owner, 18 December 2026): IN PRODUCTION.**

- **Demand (checked 18 December with `tools/yt_search.py`):** "How Singapore Solved Housing" (PolyMatter) 2.7M views; Bloomberg 2.3M and 512K; Money & Macro 171K in six days. The 99-year-lease angle has far less coverage (the biggest, 81K and 92K), so our catch is the fresh part. Lead with it in the packaging.
- **Title options (best first):**
  1. **Singapore Made Everyone a Homeowner. There's a Catch.**
  2. Singapore's Homes Have an Expiry Date
  3. Why 9 in 10 Singaporeans Own Their Home (For Now)
- **Thumbnail (docs/05: it must hook without the title):** a tall government block of flats at dusk with a huge countdown clock face on it, the hands near the end, and **"99 YEARS"**. The words add the catch the title only hints at. Second idea for Test & Compare: the 1961 fire on the left fading into a wall of flats on the right, **"9 IN 10 OWN"**.
- **The question the video answers:** How did one small island make almost everyone a homeowner, and what happens when the clock runs out?
- **The answer, in two sentences:** The government built the homes itself, bought most of the land, and let people pay with compulsory savings (20% of pay goes into the Central Provident Fund, and employers add 17%). But the flats are sold on 99-year leases that go back to the state when they run out, and the oldest now have fewer than 40 years left.
- **Who it's for:** anyone who has wondered why homes cost so much and whether there's a better way. Singapore is the country people point to; this shows how it really works and the catch nobody mentions.
- **Narrator:** James (owner, 18 December 2026).

## 1. What changed from draft 1, and why

| Change | Why |
|---|---|
| Every comparison with Britain, England and London is gone (hook, the payslip line, the ownership bars) | Owner: broaden the audience; the video is about Singapore |
| Sentences rewritten to flow, with fewer commas and asides. For example, "How did a small, crowded island make almost everyone a homeowner, when Britain, with far more room, can't?" is now "So how did one small island make almost everyone a homeowner, and what happens when the clock runs out?" | Owner: draft 1 was too stop-start |
| Abbreviations said in full first: "the Central Provident Fund, or CPF for short", "the Housing and Development Board, known as the HDB", and a line on what the CPF is ("It works like a pension…") | Owner: say what CPF stands for and explain it |
| The hook goes straight into the story: no title card after the question. The channel sting stays, as a short bumper | Quality review (docs/19): the first 30 seconds decide who stays |
| "Across town, at Tiong Bahru" became "At Tiong Bahru" | Tiong Bahru is next to Bukit Ho Swee, not across town |
| "Nine-tenths of the land" is now "most of the land, by some estimates around nine-tenths" | Only secondary sources for the figure (row 23) |
| The Shorts were rewritten: fire, CPF, countdown (the million-dollar flat stays in the long video only, so no two Shorts cover the lease) | New Shorts rule (docs/13 §10, 6–8) |

The owner's rules still apply: two questions at most, the opening question isn't asked again, full sentences, no banned phrases, the fixed outro.

## 2. Outline

| Time | Section | Words |
|---|---|---|
| 0:00 | Hook: the fire, nine in ten, the clock, the question | 95 |
| 0:38 | Sting (short) | |
| 0:40 | 1959–60: the crisis; the HDB is formed | 120 |
| 1:25 | The fire and the rebuild; the first answer (the state builds) | 270 |
| 3:10 | 1964: flats nobody could afford; 1968: the CPF; 37% | 250 |
| 4:50 | Subscribe moment | 25 |
| 5:00 | The land: 1966 law, a third of the island, most of it today | 140 |
| 5:55 | Does it work? Three in four, 91%, million-dollar flats | 170 |
| 7:00 | Feature stretch (music): the 99-year clock, the two schemes, the two sides | 300 |
| 9:00 | Answer, lesson, the last line | 125 |
| 9:50 | Outro (fixed) | 13 |

## 3. Script draft 2 (18 December 2026): APPROVED by the owner, 18 December

*`[beat]` marks a pause of about a second. Numbers are written as they will be spoken. Every fact is in the fact sheet (section 6); ⚠ rows must be checked before narration.*

### Hook

In May nineteen sixty-one, a fire swept through Bukit Ho Swee, a village of wooden houses in Singapore, and left around sixteen thousand people without a home.

Today, nine in ten households in Singapore own the home they live in, in one of the most crowded countries on the planet.

But there's a catch that most people outside Singapore never hear about. Every government-built flat comes with a clock, and when that clock runs out, the flat goes back to the state.

So how did one small island make almost everyone a homeowner, and what happens when the clock runs out? `[beat]`

### Intro sting

*(The channel sting as a short bumper. No title card.)*

### The crisis

In nineteen fifty-nine, Singapore got its first government that could run its own affairs, and with it came a housing crisis. The old colonial housing body had built about twenty-three thousand homes in thirty-two years. That was nowhere near fast enough for a city where people lived in wooden houses that could burn down in a single day.

So in February nineteen sixty, the new government set up the Housing and Development Board, known as the HDB. It had one job, which was to build homes, and to build them fast. Fifteen months later, Bukit Ho Swee burned, and the new board faced its first real test.

### The fire, and the first answer

The day after the fire, the prime minister, Lee Kuan Yew, made a promise. The families would be moved into new flats across the island, even though some of them were still being built. While the builders worked, nearby schools were turned into shelters. At Tiong Bahru, nine hundred and four one-room flats were already half built on an old cemetery site. They were finished that September, and more than seven hundred of them went to families who had lost their homes in the fire. By February nineteen sixty-two, the last of the families had been rehoused, and on the burnt ground itself, the HDB started building a whole new estate.

Not everyone was grateful, though. Historians who later spoke to the families found that many of them were unhappy with the cramped emergency flats. They also found that most of the people who eventually moved into the new estate on the fire site had never lived there before. The government got a showcase for its new housing, but not every family got back the home it had lost.

That's the first part of the answer. Singapore didn't wait for private builders to decide that cheap homes were worth building. The government simply built them itself. In its first five years, the HDB finished more than fifty-four thousand flats, which is more than twice what the old housing body had managed in thirty-two years.

There was a problem, though. Almost all of those flats were for rent, and renting a home isn't the same as owning one. Singapore's leaders wanted people to own their homes, so that they would have a real stake in the country they were building.

### Owners, and the pay-packet trick

In nineteen sixty-four, the HDB started selling its flats on ninety-nine-year leases, at prices meant for people on low incomes. Even so, hardly anyone could afford to buy one, because saving up for a deposit while you're paying rent is hard on any wage. In the first five years, it sold only about eight and a half thousand flats.

Then, in nineteen sixty-eight, came the change that made the whole system work. Singapore already had a compulsory savings scheme called the Central Provident Fund, or CPF for short. It works a bit like a pension. Every month, part of your pay goes into your own CPF account, and your employer adds more on top. The government changed the rules so that people could use those savings to buy a flat. Suddenly, the deposit and the monthly payments could come out of money that never reached your pay packet in the first place. In nineteen sixty-nine alone, about eight thousand people signed up to buy.

Today, the numbers are much bigger. If you're fifty-five or under, twenty percent of your pay goes into your CPF account, and your employer adds another seventeen percent on top. That's thirty-seven percent in all, saved every single month whether you like it or not. Imagine opening your payslip and finding that a fifth of it has already been set aside for you. In most countries, that would be a very hard sell. In Singapore, it's simply how most people buy their home.

But there was still one problem that money alone couldn't solve.

### Subscribe moment

If you're enjoying this story, subscribing really helps a small channel like this one grow. Now, back to Singapore.

### The land

Singapore is tiny. Today, about six million people live on an island of around seven hundred and thirty-six square kilometres, which works out at more than eight thousand people for every square kilometre. On an island that small, land was always going to be the most expensive part of any home. So in nineteen sixty-six, a year after independence, the government passed the Land Acquisition Act. It gave the state sweeping powers to buy private land for any public purpose, whether the owner wanted to sell or not.

Between nineteen fifty-nine and nineteen eighty-four, the government acquired about a third of the entire country. Today, the state owns most of Singapore's land, and by some estimates, around nine-tenths of it. This is the part that other countries find hardest to copy. Cheap homes need cheap land, and Singapore got its land by having the government buy most of the island.

### Does it work?

So does it work? By the numbers, it clearly does. About three in four Singapore residents live in a flat that the HDB built, and in twenty twenty-five, ninety-one percent of households owned the home they lived in. For a country where a single fire once left sixteen thousand people homeless, that's a remarkable turnaround.

But over the years, those flats have turned into something the planners of nineteen sixty might not recognise, and that's an investment. In twenty twenty-five, one thousand five hundred and ninety-four HDB flats were resold for a million Singapore dollars or more. That was a record, and more than half as many again as the year before. A million-dollar flat built by the government sounds like a joke, and for the people selling, it's been a very good year. But for the people buying, it raises an awkward question about what exactly they're paying for.

And that's where the clock comes in.

### Feature stretch: the clock

*(Music: the feature stretch, 30–50 s, under the start of this section.)*

Remember those ninety-nine-year leases. A flat in Singapore isn't owned forever. It's owned until the lease runs out, and then it goes back to the HDB with nothing paid to the owner. A minister told parliament as much back in twenty fourteen.

For decades, that felt like a problem for the far future, but it isn't far away anymore. The oldest flats still being sold today have fewer than forty years left on their leases. Those leases began in the mid-nineteen-sixties, so they'll run out in the twenty-sixties.

The government's answer has come in two parts. The first was a buy-back scheme. Every so often, it picked an old estate, bought the flats back at market value and offered the owners a new flat nearby. But only about four percent of flats were ever picked, and the government has since said it has no plans to pick any more.

The second part is newer. When an estate reaches about seventy years old, its owners may get to vote on selling it back early, though for less than the old scheme paid. The first of those votes isn't expected until the early twenty-thirties. So for now, if you buy one of the older flats, you're buying a home with a fixed end date and no promise of what happens before it.

There are two clear sides to the argument. The government's view is that a flat was always meant to be a home for life, and that the land must one day be freed up for the next generation. Its critics point out that many families have put most of their savings into these flats. If the government is right, Singapore has simply been honest about what a home is for. If the critics are right, a lot of people's retirement money is sitting in flats with a countdown.

### The answer, and the takeaway

So that's how Singapore did it. The government built the homes itself, and it built them fast. It bought up most of the land. And it let people pay for their flats with savings they were made to put aside. A fifth of their pay goes there every month, before they ever get the chance to spend it.

There's a lesson in that for your own money, wherever you live. Whether it's a flat, a pension or an investment, check what you're really buying, and check when it ends. Leases, fixed-rate mortgages and savings bonuses all have an end date somewhere in the small print, and the headline price never tells you that.

The fire took a single day to destroy Bukit Ho Swee. The flats that replaced it were built to last a lifetime, and not a day longer.

### Outro

Thanks for watching. `[beat]`

Subscribe to keep up with the latest money stories.

## 4. Visual plan (short; to expand once the script is approved)

Footage first, graphics that explain, fewer number screens, bigger text (docs/05, docs/19). No photo longer than about 7 seconds.

- **Hook:** opens on the strongest moving picture (archive film or photos of the 1961 fire, with a slow push-in; National Archives of Singapore or Wikimedia, licence to check), never a blank or dark frame. Then HDB towers (footage), then the **lease clock** (a 99-year dial on a block of flats that starts ticking) on "comes with a clock".
- **1959–60:** archive street scenes; race bars: 23,000 homes in 32 years against 54,000 in 5.
- **The fire's rebuild:** before and after of Bukit Ho Swee (archive, if licensable).
- **CPF:** the payslip graphic from Dubai: 20% and 17% slide off the top, "37%" stamped.
- **The land:** the island map shading to "about a third, 1959–1984", then "most of it today".
- **Does it work?:** one big number, 91%, over footage of estates; then a price tag "S$1,000,000" stamped as the count climbs to 1,594.
- **The clock:** the lease dial again, at 60 years gone; a timeline 1966 → 2066; "about 4%" as a grid; "about 70 years" marked on the dial.
- **Ending:** the fire photo cross-fades into the towers; the dial completes one turn on "and not a day longer".

## 5. Shorts (new rule: hook, one idea, two or three numbers at most, answer, subscribe outro; 25–45 s; docs/13 §10)

Each opens on a moving picture with the hook words, never a dark card. On upload, the full video is set as each Short's related video, with a pinned comment pointing to it.

**Short 1: "One fire, sixteen thousand homeless"** (about 35 s). Hook words: "16,000 HOMELESS IN ONE DAY"

In nineteen sixty-one, a single fire left sixteen thousand people in Singapore without a home. It tore through Bukit Ho Swee, a village of wooden houses. The next day, the prime minister promised every family a new flat, even though some of those flats were still being built. Within months, the first families were moving into brand-new flats. That fire was the first big test for Singapore's new public housing board. Today, nine in ten households in Singapore own their home. Subscribe for more money stories.

**Short 2: "A fifth of your pay, gone before payday"** (about 35 s). Hook words: "20% GONE BEFORE PAYDAY"

In Singapore, a fifth of your pay is gone before you ever see it. If you're fifty-five or under, twenty percent of your pay goes into a savings account called the Central Provident Fund. Then your employer adds another seventeen percent on top. You can't spend that money on whatever you like, but you are allowed to spend it on a home. So most people pay their deposit and their mortgage with money that never reached their pay packet. That's how most people in Singapore end up owning a home, paid for with money they never had the chance to spend. Subscribe for more money stories.

**Short 3: "Every flat has a countdown"** (about 40 s). Hook words: "YOUR HOME HAS AN EXPIRY DATE"

Almost everyone in Singapore owns their home, but one day the state will take it back. Government flats in Singapore are sold on ninety-nine-year leases. When the lease runs out, the flat goes back to the state, and the owner gets nothing for it. For decades, that seemed a long way off, but the oldest flats on sale today have fewer than forty years left. The government plans to let some owners vote to sell their estates back early, but the first of those votes isn't expected until the early twenty-thirties. So in Singapore, you can own your home, but you can't own it forever. Subscribe for more money stories.

## 6. Fact sheet

Researched 10 December 2026 by web search (the search read and quoted each named page; pages were not opened directly). "Official (search)" = the search quoted a government page or law; "Secondary" = a news site, blog or guide. **⚠ = check on the page itself before narration**, and run the `fact-checker` agent on the approved script.

| # | Claim in the script | Status | Source |
|---|---|---|---|
| 1 | Fire at Bukit Ho Swee on 25 May 1961; some 16,000 left homeless | Official (search): "destroyed a 100-acre area, leaving some 16,000 kampong dwellers homeless" | [NLB Infopedia: Bukit Ho Swee fire](https://eresources.nlb.gov.sg/infopedia/articles/SIP_825_2004-12-30.html), [SG101](https://www.sg101.gov.sg/resources/archives/bukithosweefire/) |
| 1b | "a village of wooden houses" | Official (search): a kampong (village) of attap and wooden houses. ⚠ confirm "wooden" wording | as row 1 |
| 2 | 91.2% of resident households owned their home in 2025 ("nine in ten") | Official (search), General Household Survey 2025 | [SingStat: GHS 2025, households and housing](https://www.singstat.gov.sg/publication-resources/general-household-survey-2025-households-and-housing) |
| 3 | England: owner occupiers about 65% of households (2024-25); London 51% | Official (search) | [English Housing Survey 2024-25, headline report](https://www.gov.uk/government/statistics/chapters-for-english-housing-survey-2024-to-2025-headline-findings-on-demographics-and-household-resilience/chapter-1-profile-of-households-and-dwellings). ⚠ a 2025-26 edition exists; use its figure if newer |
| 4 | A typical home in England costs more than seven years' pay (median price £300,000 against median full-time earnings £39,300: ratio 7.6, 2025) | Official (search) | [ONS: Housing affordability in England and Wales, 2025](https://www.ons.gov.uk/peoplepopulationandcommunity/housing/bulletins/housingaffordabilityinenglandandwales/2025) |
| 4b | London: typical home more than ten years' pay (10.6); Kensington and Chelsea over 25 (25.2), 2025 | Official (search) | ONS (row 4) |
| 5 | HDB flats are sold on 99-year leases and go back to HDB when the lease ends; the owner gets nothing; said in parliament | Secondary (search): a 2014 parliamentary answer by Minister Khaw Boon Wan, cited by 99.co; gov.sg says flats are sold on a 99-year lease so land can be redeveloped. ⚠ find the Hansard answer itself | [gov.sg: A home for everyone](https://www.gov.sg/article/a-home-for-everyone-maintaining-the-quality-and-value-of-your-flat), [99.co: Are HDB flats 99-year time bombs?](https://www.99.co/singapore/insider/are-hdb-flats-99-year-time-bombs/) |
| 6 | 1959: self-government ("its first government that could run its own affairs") | Official (search): HDB "formed in February 1960, shortly after Singapore attained self-government" | [NLB Infopedia: HDB](https://eresources.nlb.gov.sg/infopedia/articles/SIP_1589_2009-10-26.html) |
| 7 | The old body (Singapore Improvement Trust) built about 23,000 homes in 32 years | Official (search) | as row 6 |
| 8 | HDB set up in February 1960 to deal with the housing shortage | Official (search) | as row 6 |
| 9 | "Fifteen months later": Feb 1960 → May 1961 | Arithmetic | rows 1, 8 |
| 10 | The day after the fire, Lee Kuan Yew (then prime minister) announced the families would go to flats in Queenstown, Tiong Bahru, St Michael's, MacPherson and Kallang, some still being built | Official (search) | [SG101: Bukit Ho Swee fire](https://www.sg101.gov.sg/resources/archives/bukithosweefire/), NLB Infopedia (row 1) |
| 11 | Schools (along Kim Seng Road) became temporary shelters | Official (search) | as row 10 |
| 11b | 904 one-room emergency flats at the Tiong Bahru cemetery site, partly built at the time of the fire, completed September 1961; more than 700 allocated to fire victims | Official (search) | NLB Infopedia (row 1), SG101 (row 10). ⚠ confirm "cemetery site" wording |
| 11c | Historians found many victims unhappy with the emergency flats; most (two-thirds) of those who moved into the new Bukit Ho Swee estate were not fire victims | Secondary (search): Loh Kah Seng's research, *Squatters into Citizens* (2013) | [LSE Review of Books on *Squatters into Citizens*](https://blogs.lse.ac.uk/lsereviewofbooks/2013/10/23/book-review-squatters-into-citizens-the-1961-bukit-ho-swee-fire-and-the-making-of-modern-singapore), [Pacific Affairs](https://pacificaffairs.ubc.ca/?p=9486). ⚠ confirm both points in the review |
| 12 | By February 1962, all the remaining families were rehoused | Official (read on SG101, 18 Dec): "By Feb 1962, they were given new homes in Queenstown, Tiong Bahru and Kallang" | as row 10 |
| 13 | HDB built a new estate on the fire site (first phase completed November 1962; 12,500 flats by 1970) | Official (search) | NLB Infopedia (row 1); ⚠ the 1970 figure from a historian's account, not used in the script |
| 14 | HDB's first five-year programme: 54,430 flats ("more than fifty-four thousand"), more than twice the SIT's 23,000 | Official (search). Other sources say 53,000; the script's "more than twice" holds for both | NLB Infopedia (row 6); [BiblioAsia: Public housing, private lives](https://biblioasia.nlb.gov.sg/vol-12/issue-3/oct-dec-2016/publichouse-pvtlives/) |
| 15b | The 1964 scheme was aimed at lower-income buyers ("prices meant for people on low incomes") | Secondary (search). ⚠ | [gov.sg: Evolution of public housing](https://www.gov.sg/explainers/evolution-of-public-housing-in-singapore/) |
| 15 | Early HDB flats were almost all for rent; selling began in 1964 (Home Ownership for the People), on 99-year leases | Official (search): "Initially, the HDB built flats only for rental, but in 1964 it began selling flats" | NLB Infopedia (row 6); [gov.sg: Evolution of public housing](https://www.gov.sg/explainers/evolution-of-public-housing-in-singapore/) |
| 16 | Leaders wanted people to have "a stake in the country" | Official (read in the CPF chapter, 18 Dec): "he also knew that people needed to have a personal stake in the country… A crucial solution… was letting them own a piece of real estate – their home" | [CPF: Chapter 3, A Stake in Singapore](https://www.cpf.gov.sg/content/dam/web/member/infohub/cpf70/Chapter%203-%20A%20Stake%20in%20Singapore.pdf) |
| 17 | About 8,500 flats sold in the five years 1964–1968; about 8,000 registered to buy in 1969 alone | Official (read in the CPF chapter, 18 Dec): "The next year in 1969, about 8,000 people registered to buy flats… comparable to the 8,500 flats HDB sold in five years from 1964 to 1968" | [Mothership: CPF for public housing since 1968](https://mothership.sg/2018/05/cpf-public-housing-scheme-history), CPF chapter (row 16) |
| 18 | From 1968 (CPF Amendment Act, in force 1 September 1968) CPF savings could be used to buy HDB flats | Official (search) | NLB Infopedia (row 6), CPF chapter (row 16) |
| 19 | CPF: employee 20% + employer 17% = 37% for those 55 and under (2026). Only the 20% comes out of pay, so the script says "a fifth" of pay; contributions stop above a monthly wage ceiling (S$8,000) and don't apply to foreign workers | Official (search; fact-checker confirmed 18 Dec) | [CPF Board: contribution rates](https://www.cpf.gov.sg/member/infohub/educational-resources/new-cpf-contribution-rates-for-senior-workers) |
| 20 | "Imagine…over a third of it already spoken for": 37% is over a third | Arithmetic | row 19 |
| 21 | Land Acquisition Act 1966, a year after independence (9 August 1965); broad powers to acquire land "for any public purpose" | Official (search) | [NLB Infopedia: Land Acquisition Act 1966](https://eresources.nlb.gov.sg/infopedia/articles/SIP_2014-04-09_112938.html), [Singapore Statutes Online](https://sso.agc.gov.sg/Act/LAA1966). ⚠ add a source row for independence (Infopedia) |
| 21b | About six million people (6.11 million, June 2025) on about 736 km² (736.3 km², June 2025); density about 8,300 per km² | Official (search) | [SingStat: Population Trends 2025](https://www.singstat.gov.sg/-/media/files/publications/population/population2025.ashx), [SingStat environment data](https://www.singstat.gov.sg/find-data/explore-data-themes/society/environment/latest-news-data). ⚠ 6.21 million at June 2026 is out; use the newer figure if it says "about six million" still |
| 22 | 1959–1984: the government acquired 43,713 acres, about a third of Singapore's land at the time | Official (search) | NLB Infopedia (row 21) |
| 23 | The state owns around nine-tenths of the land today (up from 44% in 1960) | **Secondary only.** ⚠ needs an official figure (SLA or a ministry speech); if none is found, say "most of the land" | [OECD: land value capture, Singapore](https://www.oecd.org/en/publications/global-compendium-of-land-value-capture-policies_4f9559ee-en/full-report/singapore_5472e89d.html), [Progress.org](https://www.progress.org/articles/singapore-economic-prosperity-through-innovative-land-policy/) |
| 24 | About three in four residents live in HDB flats (75.7%, FY2025) | Official (search) | [HDB Key Statistics (Annual Report 2025/2026)](https://www.hdb.gov.sg/-/media/hdb-pulse/reports/annual-reports-and-financial-statements/HDB-KeyStats-2026.pdf) |
| 25 | 1,594 HDB resale flats sold for S$1 million or more in 2025, a record, up 54% on 2024 ("over half as many again") | Secondary (search, press) | [EdgeProp: over 1,500 million-dollar HDB flats in 2025](https://www.edgeprop.sg/property-news/over-1500-million-dollar-hdb-resale-flats-sold-2025). ⚠ confirm with HDB or a second outlet |
| 26 | The oldest flats on sale have under 40 years left (leases from 1966–67, ending mid-2060s) | Secondary (search). ⚠ | [99.co: a 39-year lease and still in demand](https://www.99.co/singapore/insider/a-39-year-lease-and-still-in-demand-why-are-these-hdb-flats-still-selling-so-well/) |
| 27 | SERS: HDB picks estates, pays market value and offers a replacement flat nearby; only about 4% of flats ever picked (since 1995) | Official (search) for how it works; "about 4%" secondary ⚠ | [gov.sg: SERS and VERS, what's the difference](https://www.gov.sg/article/sers-and-vers-whats-the-difference), [HDB press release, July 2022](https://www.hdb.gov.sg/cs/infoweb/about-us/news-and-publications/press-releases/02072022-HDB-Offers-Two-Additional-Rehousing-Options-for-Flat-Owners-Under-SER) |
| 28 | VERS: offered to estates about 70 years old; owners vote; compensation lower than SERS; first not before the 2030s | Official (search) for 70 years and the vote; "not before the 2030s" ⚠ secondary | gov.sg (row 27), [MND oral answer on VERS](https://www.mnd.gov.sg/newsroom/speeches/view/oral-answer-by-ministry-of-national-development-on-voluntary-early-redevelopment-scheme-(vers)), [99.co: VERS in the 2030s](https://www.99.co/singapore/insider/vers-sers-chee-hong-tat-2030s/) |
| 29 | The government's view: a flat is a home for life, and the land must be freed up for future generations | Official (read on the page, 18 Dec): "HDB flats are sold on a 99-year lease to serve the needs of owners and their children, while ensuring that land can be redeveloped and new flats which cater to the needs of future generations can be built on them"; a lease to age 95 "would cover most of us for life". The approved line said "not a fortune to pass on to your children", which the page doesn't support, so it was changed (18 Dec) | gov.sg (row 5) |
| 30 | Critics: many families have most of their savings in their flat | Secondary. ⚠ find an IPS or academic source that says this | [IPS: Getting VERS right](https://lkyspp.nus.edu.sg/ips/publications/details/getting-vers-right-is-crucial-to-preserving-the-singaporean-idea-of-home) |
| 31 | "Sixty-five years": 1961 → 2026 (used in planning, not said) | Arithmetic | |
| 32 | The CPF is compulsory savings for retirement, housing and healthcare ("works a bit like a pension") | Official (search; fact-checker, 18 Dec). ⚠ add the page itself | Ministry of Manpower / CPF Board, "What is CPF" |
| 33 | Singapore is about the third most densely populated country (after Macau and Monaco) | Secondary (fact-checker, 18 Dec): UN figures via the World Economic Forum. Script says "countries", not "islands" (tiny islands such as Malé are denser) | [WEF: the world's most densely populated places](https://www.weforum.org/stories/urban-transformation/these-are-the-world-s-most-densely-populated-places/) |
| 34 | The government said in August 2025 it has no plans for more SERS; "about 4%" is Lawrence Wong's figure (2017) | Secondary (fact-checker, 18 Dec). ⚠ find the minister's statement or HDB's page | [ERA: SERS and VERS](https://www.era.com.sg/sers-vers/), [PropertyGuru, 2017](https://www.propertyguru.com.sg/property-management-news/2017/3/149316/wong-not-all-old-hdb-flats-are-eligible-for-sers) |

## 7. Notes for the owner

- **Draft 2 is ready to approve or change.** It keeps James as the narrator, as you asked.
- **Careful with the truth:** "the owner gets nothing" (row 5) is what the minister told parliament, but the voting scheme (row 28) means many owners will be paid something before the end; the script says both. The nine-tenths land figure (row 23) is from secondary sources only, so the script says "by some estimates".
- **Fact check done (18 December):** five fixes applied: the buy-back scheme is now in the past tense (the government said in 2025 it plans no more); the voting scheme pays "less than the old scheme", not "less than a new flat"; "a minister told parliament as much" instead of "exactly that"; the oldest leases began in the mid-1960s; and the pay is "a fifth" (only 20% comes out of pay; the employer's 17% is on top), not "more than a third". "Islands" became "countries" (Singapore is about the third most densely populated). Short 1 no longer says every family was rehoused within a year. Rows still ⚠: 5 (Hansard), 11b, 11c, 12, 15b, 16, 17, 23, 29, 30, 32, 34; most need the NLB, SG101 and 99.co sites, which are blocked here.
- **Britain:** rows 3, 4 and 4b are no longer used.
- **Not done yet:** the `fact-checker` agent and the ⚠ rows; a listen to the hook in James's voice.
