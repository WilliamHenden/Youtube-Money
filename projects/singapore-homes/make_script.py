"""Builds projects/singapore-homes/script.json: script draft 2 (brief.md section 3, approved 18 December 2026),
the storyboard, and the three Shorts (brief section 5).

  python3 projects/singapore-homes/make_script.py projects/singapore-homes/script.json

Words must match brief.md exactly; only caption splits (|), cues ({name}) and highlights (*word*) are added here.
check_words() compares them and stops the build if a word differs.
New graphics for this video are in pipeline/video/src/storyboard/templates-g.tsx (leaseclock, cpf).
"""
import json, re, sys, pathlib

HERE = pathlib.Path(__file__).parent

def L(say, show, **kw):
    d = {"say": say, "show": show}
    d.update(kw)
    return d

S = []
def sc(id, template, lines=None, props=None, tone="navy", **kw):
    d = {"id": id, "template": template, "tone": tone}
    d.update(kw)
    if props is not None: d["props"] = props
    if lines is not None: d["lines"] = lines
    S.append(d)

C = lambda k, cue=None, **kw: dict({"clip": k}, **({"cue": cue} if cue else {}), **kw)
P = lambda k, cue=None, **kw: dict({"photo": k}, **({"cue": cue} if cue else {}), **kw)
ILLUS = "Illustrative footage"

# ---------------- Hook (music: el-sg-hook) ----------------
sc("h-fire", "photo", sound="none", props={"kicker": "Bukit Ho Swee, Singapore · 25 May 1961", "title": "16,000 homeless", "titleCue": "h16",
        "caption": ILLUS, "shots": [C("fire", old=True), C("fire-2", "hwood", old=True), C("fire-3", "h16", old=True)]}, lines=[
    L("In May nineteen sixty-one, a fire swept through Bukit Ho Swee, {hwood}a village of wooden houses in Singapore, | and left {h16}around sixteen thousand people without a home.",
      "In May *1961,* a fire swept through *Bukit Ho Swee,* a village of wooden houses in Singapore, | and left around *16,000 people* without a home.")])
sc("h-today", "photo", enter="fade", props={"kicker": "Singapore today", "title": "9 in 10 own their home", "titleCue": "h9",
        "shots": [C("hdb-block"), P("hdb-green", "h9"), C("flyer", "hcrowd")]}, lines=[
    L("Today, {h9}nine in ten households in Singapore own the home they live in, | in one of {hcrowd}the most crowded countries on the planet.",
      "Today, *nine in ten* households in Singapore own the home they live in, | in one of the *most crowded countries* on the planet.")])
sc("h-clock", "leaseclock", props={"kicker": "Every government-built flat", "from": 0, "steps": [{"to": 62, "cue": "hclock", "dur": 3.2}],
        "endCue": "hback", "endText": "Back to the state", "caption": "Sold on a 99-year lease"}, lines=[
    L("But there's a catch that most people outside Singapore never hear about.", "But there's *a catch* that most people outside Singapore never hear about."),
    L("Every government-built flat comes with {hclock}a clock, | and when that clock runs out, {hback}the flat goes back to the state.",
      "Every government-built flat comes with *a clock,* | and when that clock runs out, the flat goes *back to the state.*")])
sc("h-question", "photo", enter="fade", props={"title": "What happens when the clock runs out?", "titleCue": "hclock2",
        "shots": [C("marina-dusk"), P("hdb-night", "hclock2")]}, lines=[
    L("So how did one small island make almost everyone a homeowner, | {hclock2}and what happens when the clock runs out?",
      "So how did one small island make almost everyone *a homeowner,* | and what happens when *the clock runs out?*", beat=1.2)])
sc("ident", "ident", major=True, sound="sting", hold=3.0, enter="cut", props={"name": "MONEY STORIES FOREVER", "tagline": "How money really works"})

# ---------------- The crisis ----------------
sc("c-1959", "timeline", props={"kicker": "Singapore's housing", "events": [
        {"label": "1927–1959", "text": "The old colonial housing body", "cue": "cold"},
        {"label": "1959", "text": "Self-government", "cue": "c59", "highlight": True},
        {"label": "1960", "text": "A new housing board", "cue": "cnew"}]}, lines=[
    L("In {c59}nineteen fifty-nine, Singapore got its first government that could run its own affairs, | and with it came a housing crisis.",
      "In *1959,* Singapore got its first government that could run its own affairs, | and with it came a *housing crisis.*")])
sc("c-23k", "number", props={"label": "Homes built by the old colonial housing body", "value": 23000, "cue": "c23", "caption": "in 32 years",
        "source": "The Singapore Improvement Trust, 1927 to 1959"}, lines=[
    L("The old colonial housing body had built {c23}about twenty-three thousand homes in thirty-two years.",
      "The old colonial housing body had built about *23,000 homes* in *32 years.*")])
sc("c-wood", "photo", enter="fade", props={"caption": ILLUS, "shots": [C("stilt-houses", old=True, start=2), C("fire-4", "cday", old=True)]}, lines=[
    L("That was nowhere near fast enough for a city where people lived in wooden houses | {cday}that could burn down in a single day.",
      "That was nowhere near fast enough for a city where people lived in *wooden houses* | that could burn down in *a single day.*")])
sc("c-hdb", "photo", props={"kicker": "February 1960", "title": "Housing and Development Board", "titleCue": "chdb",
        "shots": [C("construction-bw"), C("construction", "cfast")]}, lines=[
    L("So in February nineteen sixty, the new government set up {chdb}the Housing and Development Board, | known as the HDB.",
      "So in *February 1960,* the new government set up the *Housing and Development Board,* | known as the *HDB.*"),
    L("It had one job, which was to build homes, | {cfast}and to build them fast.", "It had *one job,* which was to build homes, | and to build them *fast.*")])
sc("c-test", "photo", enter="fade", props={"kicker": "May 1961", "title": "The first real test", "titleCue": "ctest", "caption": ILLUS,
        "shots": [C("fire-5", old=True)]}, lines=[
    L("Fifteen months later, Bukit Ho Swee burned, | and the new board faced {ctest}its first real test.",
      "*Fifteen months later,* Bukit Ho Swee burned, | and the new board faced its *first real test.*")])

# ---------------- The fire, and the first answer ----------------
sc("f-promise", "photo", props={"kicker": "26 May 1961", "title": "A promise", "titleCue": "fpm",
        "shots": [C("rooftop-crew", old=True, start=18), C("construction-2", "fbuilt"), C("school", "fschool")]}, lines=[
    L("The day after the fire, the prime minister, Lee Kuan Yew, {fpm}made a promise.", "The day after the fire, the prime minister, *Lee Kuan Yew,* made a *promise.*"),
    L("The families would be moved into new flats across the island, | {fbuilt}even though some of them were still being built.",
      "The families would be moved into *new flats* across the island, | even though some of them were *still being built.*"),
    L("While the builders worked, {fschool}nearby schools were turned into shelters.", "While the builders worked, nearby *schools* were turned into *shelters.*")])
sc("f-tiong", "split", props={"kicker": "Tiong Bahru, 1961",
        "left": {"label": "One-room flats", "value": 904, "cue": "f904", "caption": "half built on an old cemetery site", "color": "cream"},
        "right": {"label": "Given to fire families", "value": 700, "suffix": "+", "cue": "f700", "caption": "finished September 1961", "color": "yellow"}}, lines=[
    L("At Tiong Bahru, {f904}nine hundred and four one-room flats | were already half built on an old cemetery site.",
      "At *Tiong Bahru,* *904* one-room flats | were already half built on an old cemetery site."),
    L("They were finished that September, | and {f700}more than seven hundred of them went to families who had lost their homes in the fire.",
      "They were finished that *September,* | and more than *700* of them went to families who had lost their homes in the fire.")])
sc("f-rehouse", "timeline", props={"kicker": "After the fire", "events": [
        {"label": "May 1961", "text": "The fire", "cue": "fr0"},
        {"label": "Sept 1961", "text": "Tiong Bahru flats finished", "cue": "fr1"},
        {"label": "Feb 1962", "text": "Last families rehoused", "cue": "fr62", "highlight": True},
        {"label": "Then", "text": "A new estate on the burnt ground", "cue": "frnew"}]}, lines=[
    L("By {fr62}February nineteen sixty-two, the last of the families had been rehoused, | and on the burnt ground itself, {frnew}the HDB started building a whole new estate.",
      "By *February 1962,* the last of the families had been rehoused, | and on the burnt ground itself, the HDB started building a whole *new estate.*")])
sc("f-unhappy", "icons", props={"kicker": "What historians found", "items": [
        {"icon": "house", "label": "Cramped", "text": "Many families were unhappy with the emergency flats", "cue": "fcramp"},
        {"icon": "person-walking", "label": "New faces", "text": "Most people in the new estate had never lived there before", "cue": "fnew"}]}, lines=[
    L("Not everyone was grateful, though.", "Not everyone was *grateful,* though."),
    L("Historians who later spoke to the families found that many of them were unhappy | {fcramp}with the cramped emergency flats.",
      "Historians who later spoke to the families found that many of them were unhappy | with the *cramped* emergency flats."),
    L("They also found that most of the people who eventually moved into the new estate on the fire site | {fnew}had never lived there before.",
      "They also found that most of the people who eventually moved into the new estate on the fire site | had *never lived there* before.")])
sc("f-showcase", "photo", enter="fade", props={"shots": [P("hdb-old"), C("forest-house", "fnot", old=True, start=1.6)]}, lines=[
    L("The government got a showcase for its new housing, | {fnot}but not every family got back the home it had lost.",
      "The government got a *showcase* for its new housing, | but not every family got back *the home it had lost.*")])
sc("f-answer", "answer", major=True, sound="reveal", props={"kicker": "The first part of the answer", "text": "The government built the homes itself", "sub": "It didn't wait for private builders", "cue": "fself"}, lines=[
    L("That's the first part of the answer.", "That's the *first part* of the answer."),
    L("{fself}Singapore didn't wait for private builders to decide that cheap homes were worth building.", "Singapore didn't wait for private builders to decide that *cheap homes* were worth building."),
    L("The government simply built them itself.", "The government simply *built them itself.*")])
sc("f-race", "bars", props={"kicker": "Homes built", "bars": [
        {"label": "Old housing body, 32 years", "value": 23000, "display": "23,000", "color": "muted", "cue": "fold"},
        {"label": "HDB, first 5 years", "value": 54430, "display": "54,000+", "color": "yellow", "highlight": True, "cue": "f54"}],
        "note": "HDB's first five-year programme, 1960 to 1965"}, lines=[
    L("In its first five years, the HDB finished {f54}more than fifty-four thousand flats, | which is more than twice what {fold}the old housing body had managed in thirty-two years.",
      "In its first five years, the HDB finished more than *54,000 flats,* | which is *more than twice* what the old housing body had managed in 32 years.")])
sc("f-rent", "photo", enter="fade", props={"kicker": "The early flats", "title": "Almost all for rent", "titleCue": "frent",
        "shots": [P("hdb-old-2"), P("hdb-3", "frent2"), P("flag", "fstake")]}, lines=[
    L("There was a problem, though.", "There was *a problem,* though."),
    L("{frent}Almost all of those flats were for rent, | {frent2}and renting a home isn't the same as owning one.", "Almost all of those flats were *for rent,* | and renting a home isn't the same as *owning one.*"),
    L("Singapore's leaders wanted people to own their homes, | so that they would have {fstake}a real stake in the country they were building.",
      "Singapore's leaders wanted people to *own* their homes, | so that they would have *a real stake* in the country they were building.")])

# ---------------- Owners, and the pay-packet trick ----------------
sc("o-1964", "leaseclock", props={"kicker": "On sale from 1964", "from": 0, "caption": "A 99-year lease, priced for people on low incomes"}, lines=[
    L("In nineteen sixty-four, the HDB started selling its flats on ninety-nine-year leases, | at prices meant for people on low incomes.",
      "In *1964,* the HDB started selling its flats on *99-year leases,* | at prices meant for people on *low incomes.*")])
sc("o-hard", "photo", enter="fade", props={"title": "Hardly anyone could afford one", "titleCue": "ohardly", "shots": [C("piggy-bank"), C("street-dusk", "odep2", start=8)]}, lines=[
    L("Even so, {ohardly}hardly anyone could afford to buy one, | {odep2}because saving up for a deposit while you're paying rent is hard on any wage.",
      "Even so, *hardly anyone* could afford to buy one, | because saving up for a deposit while you're paying rent is hard on *any wage.*"),
])
sc("o-few", "number", props={"label": "HDB flats sold, 1964 to 1968", "value": 8500, "prefix": "about ", "cue": "o85", "caption": "in five whole years"}, lines=[
    L("{o85}In the first five years, | it sold only about eight and a half thousand flats.", "In the first five years, | it sold only about *8,500 flats.*")])
sc("o-1968", "photo", enter="fade", props={"kicker": "1968", "title": "The change that made it work", "titleCue": "o68", "shots": [C("skyline-sunrise")]}, lines=[
    L("Then, in nineteen sixty-eight, {o68}came the change that made the whole system work.", "Then, in *1968,* came the change that made the *whole system work.*")])
sc("o-cpf", "icons", props={"kicker": "Central Provident Fund (CPF)", "items": [
        {"icon": "locked", "label": "Compulsory", "text": "A savings scheme everyone in work pays into", "cue": "ocomp"},
        {"icon": "dollar-banknote", "label": "From your pay", "text": "Part of your pay goes into your own account", "cue": "opay"},
        {"icon": "bank", "label": "Plus your employer", "text": "Your employer adds more on top", "cue": "oemp"}]}, lines=[
    L("Singapore already had {ocomp}a compulsory savings scheme called the Central Provident Fund, | or CPF for short.",
      "Singapore already had a compulsory savings scheme called the *Central Provident Fund,* | or *CPF* for short."),
    L("It works a bit like a pension.", "It works a bit like a *pension.*"),
    L("Every month, {opay}part of your pay goes into your own CPF account, | and {oemp}your employer adds more on top.",
      "Every month, part of your pay goes into your own *CPF account,* | and your employer adds *more on top.*")])
sc("o-rule", "photo", props={"kicker": "1968: the new rule", "title": "CPF savings can buy a flat", "titleCue": "orule",
        "shots": [P("hdb-green"), C("hdb-block", "odep", start=5)]}, lines=[
    L("The government changed the rules | {orule}so that people could use those savings to buy a flat.", "The government changed the rules | so that people could use those savings to *buy a flat.*"),
    L("Suddenly, {odep}the deposit and the monthly payments could come out of money | that never reached your pay packet in the first place.",
      "Suddenly, the deposit and the monthly payments could come out of money | that *never reached your pay packet* in the first place.")])
sc("o-1969", "split", props={"kicker": "Flats sold, before and after",
        "left": {"label": "1964 to 1968, five years", "value": 8500, "prefix": "~", "caption": "flats sold", "color": "muted"},
        "right": {"label": "1969 alone", "value": 8000, "prefix": "~", "caption": "signed up to buy", "cue": "o69", "color": "yellow"}}, lines=[
    L("In {o69}nineteen sixty-nine alone, | about eight thousand people signed up to buy.", "In *1969 alone,* | about *8,000 people* signed up to buy.")])
sc("o-today", "cpf", props={"kicker": "CPF today, if you're 55 or under", "salary": 5000, "ownCue": "o20", "empCue": "o17", "totalCue": "o37",
        "note": "Example monthly pay. Rates for employees aged 55 and under; contributions stop above a monthly pay ceiling"}, lines=[
    L("Today, the numbers are much bigger.", "Today, the numbers are *much bigger.*"),
    L("If you're fifty-five or under, | {o20}twenty percent of your pay goes into your CPF account, | and your employer adds {o17}another seventeen percent on top.",
      "If you're 55 or under, | *20%* of your pay goes into your CPF account, | and your employer adds another *17%* on top."),
    L("That's {o37}thirty-seven percent in all, | saved every single month whether you like it or not.", "That's *37%* in all, | saved every single month whether you *like it or not.*")])
sc("o-imagine", "photo", enter="fade", props={"title": "A fifth of your pay, set aside", "titleCue": "ofifth", "shots": [C("crossing"), P("hdb-4", "ohard"), C("sunrise-estate", "osimply")]}, lines=[
    L("Imagine opening your payslip | and finding that {ofifth}a fifth of it has already been set aside for you.", "Imagine opening your payslip | and finding that *a fifth* of it has already been set aside for you."),
    L("{ohard}In most countries, that would be a very hard sell.", "In most countries, that would be a *very hard sell.*"),
    L("{osimply}In Singapore, it's simply how most people buy their home.", "In Singapore, it's simply how most people *buy their home.*")])
sc("o-tease", "clip", enter="fade", props={"clip": "cbd-drive", "move": "in"}, lines=[
    L("But there was still one problem that money alone couldn't solve.", "But there was still one problem that *money alone* couldn't solve.")])

# ---------------- Subscribe moment (music: el-sg-sub) ----------------
sc("subscribe", "subscribe", sound="pop", props={"line": "Enjoying the story?", "sub": "Subscribing really helps a small channel grow.", "cue": "sub"}, lines=[
    L("If you're enjoying this story, | {sub}subscribing really helps a small channel like this one grow.", "If you're enjoying this story, | subscribing really helps a small channel like this one grow."),
    L("Now, back to Singapore.", "Now, back to *Singapore.*")])

# ---------------- The land ----------------
sc("l-map", "map", enter="fade", props={"kicker": "Singapore", "center": [104.5, 2.5], "span": 22,
        "countries": [{"name": "Singapore", "color": "yellow"}, {"name": "Malaysia", "color": "muted"}, {"name": "Indonesia", "color": "muted"}],
        "points": [{"lon": 103.82, "lat": 1.35, "label": "Singapore", "cue": "ltiny", "big": True}],
        "zoomTo": {"center": [103.82, 1.4], "span": 3.2, "cue": "ltiny", "dur": 2.4}}, lines=[
    L("{ltiny}Singapore is tiny.", "Singapore is *tiny.*"),
    L("Today, about six million people live on an island of around seven hundred and thirty-six square kilometres, | which works out at {l8k}more than eight thousand people for every square kilometre.",
      "Today, about *6 million people* live on an island of around *736 square kilometres,* | which works out at more than *8,000 people* for every square kilometre.")])
sc("l-act", "photo", props={"kicker": "1966", "title": "The Land Acquisition Act", "titleCue": "lact", "shots": [C("barrage"), C("old-hall", "lyear"), C("flyer", "lact"), C("marina-night", "lpower")]}, lines=[
    L("On an island that small, | land was always going to be the most expensive part of any home.", "On an island that small, | *land* was always going to be the most expensive part of any home."),
    L("{lyear}So in nineteen sixty-six, a year after independence, | the government passed {lact}the Land Acquisition Act.", "So in *1966,* a year after independence, | the government passed the *Land Acquisition Act.*"),
    L("It gave the state {lpower}sweeping powers to buy private land for any public purpose, | whether the owner wanted to sell or not.",
      "It gave the state *sweeping powers* to buy private land for any public purpose, | whether the owner wanted to *sell or not.*")])
sc("l-third", "grid", props={"kicker": "Land the government acquired, 1959 to 1984", "value": 33, "color": "yellow", "cue": "l33", "fillDur": 1.6, "big": "1/3", "bigCue": "l33",
        "text": "of the whole country", "source": "About 43,700 acres. Source: NLB Infopedia, Land Acquisition Act 1966"}, lines=[
    L("Between nineteen fifty-nine and nineteen eighty-four, | the government acquired {l33}about a third of the entire country.",
      "Between *1959* and *1984,* | the government acquired about *a third* of the entire country.")])
sc("l-most", "grid", props={"kicker": "Land owned by the state today", "value": 90, "color": "yellow", "cue": "l90", "fillDur": 1.8, "big": "~90%", "bigCue": "l90",
        "text": "by some estimates", "source": "Estimate (OECD); official figures vary"}, lines=[
    L("Today, the state owns most of Singapore's land, | and by some estimates, {l90}around nine-tenths of it.", "Today, the state owns *most* of Singapore's land, | and by some estimates, around *nine-tenths* of it.")])
sc("l-copy", "photo", enter="fade", props={"title": "Cheap homes need cheap land", "titleCue": "lcheap", "shots": [P("river"), P("hdb-skyline", "lcheap")]}, lines=[
    L("This is the part that other countries find hardest to copy.", "This is the part that other countries find *hardest to copy.*"),
    L("{lcheap}Cheap homes need cheap land, | and Singapore got its land by having the government buy most of the island.",
      "Cheap homes need *cheap land,* | and Singapore got its land by having the government *buy most of the island.*")])

# ---------------- Does it work? ----------------
sc("w-works", "split", props={"kicker": "Does it work?",
        "left": {"label": "Live in an HDB flat", "text": "3 in 4", "cue": "w34", "color": "cream"},
        "right": {"label": "Own their home, 2025", "value": 91, "suffix": "%", "cue": "w91", "color": "yellow"},
        "source": "HDB Key Statistics 2025/26; General Household Survey 2025"}, lines=[
    L("So does it work?", "So does it *work?*"),
    L("By the numbers, it clearly does.", "By the numbers, it *clearly does.*"),
    L("{w34}About three in four Singapore residents live in a flat that the HDB built, | and in twenty twenty-five, {w91}ninety-one percent of households owned the home they lived in.",
      "About *three in four* Singapore residents live in a flat that the HDB built, | and in *2025,* *91%* of households owned the home they lived in.")])
sc("w-turn", "photo", enter="fade", props={"shots": [C("fire", old=True, start=5), P("hdb-balconies", "wturn")]}, lines=[
    L("For a country where a single fire once left sixteen thousand people homeless, | {wturn}that's a remarkable turnaround.",
      "For a country where a single fire once left *16,000 people* homeless, | that's a *remarkable turnaround.*")])
sc("w-invest", "photo", props={"title": "An investment", "titleCue": "winv", "shots": [P("hdb-field"), C("marina-dusk", "winv", start=6)]}, lines=[
    L("But over the years, those flats have turned into something the planners of nineteen sixty might not recognise, | {winv}and that's an investment.",
      "But over the years, those flats have turned into something the planners of *1960* might not recognise, | and that's *an investment.*")])
sc("w-million", "number", props={"label": "HDB flats resold for S$1 million or more, 2025", "value": 1594, "cue": "w1594", "caption": "A record: up more than half on 2024",
        "source": "Source: press reports of HDB resale data (EdgeProp)"}, lines=[
    L("In twenty twenty-five, {w1594}one thousand five hundred and ninety-four HDB flats were resold | for a million Singapore dollars or more.",
      "In *2025,* *1,594* HDB flats were resold | for *S$1 million* or more."),
    L("That was a record, | and more than half as many again as the year before.", "That was *a record,* | and more than half as many again as the year before.")])
sc("w-joke", "photo", enter="fade", props={"title": "S$1,000,000", "titleCue": "wjoke", "overlayUntil": "wbuy",
        "shots": [P("pinnacle", move="out"), C("marina-night", "wsell", start=4), P("hdb-4", "wbuy"), C("towers-sunset", "wclock")]}, lines=[
    L("{wjoke}A million-dollar flat built by the government sounds like a joke, | {wsell}and for the people selling, it's been a very good year.",
      "A *S$1 million* flat built by the government sounds like a joke, | and for the people selling, it's been a *very good year.*"),
    L("{wbuy}But for the people buying, | it raises an awkward question about what exactly they're paying for.",
      "But for the people buying, | it raises an awkward question about *what exactly they're paying for.*"),
    L("{wclock}And that's where the clock comes in.", "And that's where *the clock* comes in.")])

# ---------------- Feature stretch: the clock (music: el-sg-clock) ----------------
sc("k-lease", "leaseclock", props={"kicker": "A 99-year lease", "from": 0, "steps": [{"to": 80, "cue": "kuntil", "dur": 3.4}],
        "endCue": "kback", "endText": "Back to the HDB", "caption": "Nothing is paid to the owner at the end"}, lines=[
    L("Remember those ninety-nine-year leases.", "Remember those *99-year leases.*"),
    L("A flat in Singapore isn't owned forever.", "A flat in Singapore isn't owned *forever.*"),
    L("It's owned {kuntil}until the lease runs out, | and then {kback}it goes back to the HDB with nothing paid to the owner.",
      "It's owned until the lease *runs out,* | and then it goes back to the HDB with *nothing paid* to the owner."),
    L("A minister told parliament as much back in twenty fourteen.", "A minister told parliament as much back in *2014.*")])
sc("k-oldest", "leaseclock", props={"kicker": "The oldest flats on sale today", "from": 0, "steps": [{"to": 60, "cue": "k40", "dur": 2.6}],
        "marks": [{"at": 99, "label": "", "cue": "k2060"}], "caption": "Leases from the mid-1960s run out in the 2060s"}, lines=[
    L("For decades, that felt like a problem for the far future, | but it isn't far away anymore.", "For decades, that felt like a problem for the *far future,* | but it isn't far away *anymore.*"),
    L("The oldest flats still being sold today | have {k40}fewer than forty years left on their leases.", "The oldest flats still being sold today | have fewer than *40 years* left on their leases."),
    L("Those leases began in the mid-nineteen-sixties, | so they'll run out {k2060}in the twenty-sixties.", "Those leases began in the *mid-1960s,* | so they'll run out in the *2060s.*")])
sc("k-sers", "photo", props={"kicker": "Part one: buy-backs", "title": "Bought back at market value", "titleCue": "kmarket",
        "shots": [C("hdb-block", start=26), P("hdb-old", "kfirst"), P("hdb-3", "kmarket"), P("hdb-green", "knew")]}, lines=[
    L("The government's answer has come in two parts.", "The government's answer has come in *two parts.*"),
    L("{kfirst}The first was a buy-back scheme.", "The first was a *buy-back scheme.*"),
    L("Every so often, it picked an old estate, | {kmarket}bought the flats back at market value | and {knew}offered the owners a new flat nearby.",
      "Every so often, it picked an old estate, | bought the flats back at *market value* | and offered the owners a *new flat nearby.*")])
sc("k-four", "grid", props={"kicker": "Flats ever picked for a buy-back", "value": 4, "color": "yellow", "cue": "k4", "fillDur": 0.8, "big": "~4%", "bigCue": "k4",
        "text": "and no more are planned", "source": "Government figures as reported; the scheme began in 1995"}, lines=[
    L("But only {k4}about four percent of flats were ever picked, | and the government has since said it has no plans to pick any more.",
      "But only about *4%* of flats were ever picked, | and the government has since said it has *no plans* to pick any more.")])
sc("k-vote", "leaseclock", props={"kicker": "Part two: a vote at about 70", "from": 52, "steps": [{"to": 70, "cue": "k70", "dur": 2.2}],
        "marks": [{"at": 70, "label": "Vote?", "cue": "k70"}], "caption": "First votes not expected until the early 2030s"}, lines=[
    L("The second part is newer.", "The second part is *newer.*"),
    L("When an estate reaches {k70}about seventy years old, | its owners may get to vote on selling it back early, | though for less than the old scheme paid.",
      "When an estate reaches about *70 years old,* | its owners may get to *vote* on selling it back early, | though for *less* than the old scheme paid."),
    L("The first of those votes isn't expected until the early twenty-thirties.", "The first of those votes isn't expected until the *early 2030s.*")])
sc("k-fixed", "photo", enter="fade", props={"title": "A fixed end date", "titleCue": "kfix", "shots": [P("keys"), P("hdb-4", "kfix")]}, lines=[
    L("So for now, if you buy one of the older flats, | you're buying a home with {kfix}a fixed end date | and no promise of what happens before it.",
      "So for now, if you buy one of the older flats, | you're buying a home with a *fixed end date* | and *no promise* of what happens before it.")])
sc("k-sides", "split", props={"kicker": "Two sides",
        "left": {"label": "The government", "text": "A home for life", "caption": "then the land goes to the next generation", "cue": "kgov", "color": "cream"},
        "right": {"label": "Its critics", "text": "Savings at risk", "caption": "many families' savings are in their flat", "cue": "kcrit", "color": "yellow"}}, lines=[
    L("There are two clear sides to the argument.", "There are *two clear sides* to the argument."),
    L("{kgov}The government's view is that a flat was always meant to be a home for life, | and that the land must one day be freed up for the next generation.",
      "The government's view is that a flat was always meant to be *a home for life,* | and that the land must one day be freed up for *the next generation.*"),
    L("{kcrit}Its critics point out that many families have put most of their savings into these flats.", "Its critics point out that many families have put *most of their savings* into these flats."),
])
sc("k-ifs", "photo", enter="fade", props={"shots": [C("marina-dusk", start=10), P("hdb-skyline", "kcrit2")]}, lines=[
    L("If the government is right, | Singapore has simply been honest about what a home is for.", "If the government is right, | Singapore has simply been *honest* about what a home is for."),
    L("{kcrit2}If the critics are right, | a lot of people's retirement money is sitting in flats with a countdown.", "If the critics are right, | a lot of people's *retirement money* is sitting in flats with a *countdown.*")])

# ---------------- The answer, and the takeaway (music: el-sg-ending) ----------------
sc("a-answer", "icons", major=True, sound="reveal", props={"kicker": "How Singapore did it", "items": [
        {"icon": "house", "label": "Built the homes", "text": "itself, and fast", "cue": "abuilt"},
        {"icon": "world-map", "label": "Bought the land", "text": "most of the island", "cue": "aland"},
        {"icon": "money-bag", "label": "Forced savings", "text": "paid for the flats", "cue": "asave"}]}, lines=[
    L("So that's how Singapore did it.", "So that's how *Singapore* did it."),
    L("{abuilt}The government built the homes itself, | and it built them fast.", "The government *built the homes* itself, | and it built them *fast.*"),
    L("{aland}It bought up most of the land.", "It *bought up* most of the land."),
    L("{asave}And it let people pay for their flats with savings they were made to put aside.", "And it let people pay for their flats with *savings* they were made to put aside."),
    L("A fifth of their pay goes there every month, | before they ever get the chance to spend it.", "*A fifth* of their pay goes there every month, | before they ever get the chance to *spend it.*")])
sc("a-lesson", "photo", enter="fade", props={"shots": [C("calculator"), C("contract", "acheck"), C("phone", "aleases")]}, lines=[
    L("There's a lesson in that for your own money, wherever you live.", "There's a lesson in that for *your own money,* wherever you live."),
    L("{acheck}Whether it's a flat, a pension or an investment, | check what you're really buying, | and check when it ends.",
      "Whether it's a flat, a pension or an investment, | check what you're *really buying,* | and check *when it ends.*"),
    L("{aleases}Leases, fixed-rate mortgages and savings bonuses all have an end date somewhere in the small print, | and the headline price never tells you that.",
      "Leases, fixed-rate mortgages and savings bonuses all have an *end date* somewhere in the small print, | and the headline price *never tells you that.*")])
sc("a-fire", "photo", enter="fade", props={"caption": ILLUS, "shots": [C("fire-4", old=True, start=2)]}, lines=[
    L("The fire took a single day to destroy Bukit Ho Swee.", "The fire took *a single day* to destroy Bukit Ho Swee.")])
sc("a-last", "leaseclock", props={"from": 70, "endCue": "alast", "endText": "99 years", "caption": "Built to last a lifetime"}, lines=[
    L("The flats that replaced it were built to last a lifetime, | {alast}and not a day longer.", "The flats that replaced it were built to last *a lifetime,* | and *not a day longer.*")])
sc("end", "end", props={"kicker": "Money Stories Forever", "title": "Subscribe to keep up with the latest money stories", "thanks": "Thanks for watching", "titleCue": "esub"}, lines=[
    L("Thanks for watching.", "Thanks for watching.", beat=0.9),
    L("{esub}Subscribe to keep up with the latest money stories.", "Subscribe to keep up with the latest money stories.")])

# ---------------- Footage (Pixabay ids, picked from searches on 18 December 2026) ----------------
# There is no archive footage of the 1961 fire on Pixabay or Commons: fire clips are graded black and white and captioned
# "Illustrative footage". Pixabay has little of Singapore's government blocks on video; photos fill the gaps.
CLIPS = {
    "fire": 21531, "fire-2": 46504, "fire-3": 223848, "fire-4": 192687,
    "hdb-block": 43474, "marina-dusk": 162741, "marina-night": 256520, "flyer": 198477,
    "street-dusk": 41315, "cbd-drive": 41745, "skyline-sunrise": 25271,
    "construction-bw": 216470, "construction": 1009, "construction-2": 85349, "school": 87977,
    "calculator": 3928, "phone": 202987, "contract": 198890,
    # 23 Dec: one new clip or photo per repeat (docs/05: nothing comes back within a minute)
    "stilt-houses": 33529, "fire-5": 43958, "forest-house": 145228, "rooftop-crew": 135892, "piggy-bank": 93550, "crossing": 41314,
    "sunrise-estate": 269354, "barrage": 277006, "old-hall": 45640, "towers-sunset": 138603,
    # tall (9:16) clips for the Shorts
    "v-night-roads": 256521, "v-marina": 375518,
}
PHOTOS = {"hdb-green": 381837, "hdb-old": 5975700, "hdb-old-2": 5975699, "hdb-3": 5975697, "hdb-4": 807808, "hdb-skyline": 219910,
          "pinnacle": 2640724, "flag": 2559209,
          "hdb-night": 2148190, "hdb-field": 3650353, "river": 815721, "hdb-balconies": 2559114, "keys": 6688945}

# ---------------- Shorts: each its own mini-script (docs/13 §10: hook, one idea, answer, subscribe outro) ----------------
def T(id, template, lines, props=None, tone="navy", **kw):
    d = {"id": id, "template": template, "tone": tone, "lines": lines}
    if props is not None: d["props"] = props
    d.update(kw)
    return d
V = lambda k, **kw: dict({"clip": k, "move": "in"}, **kw)
SUB = lambda id: T(id, "subscribe", [L("{xsub}Subscribe for more money stories.", "Subscribe for more money stories.")],
                   {"line": "Subscribe for more money stories", "cue": "xsub"})

SHORT = lambda about, music, hook, scenes: {"format": "tall", "about": about, "leadIn": 0.05, "tail": 1.4, "loop": False,
    "pauses": {"line": 0.22, "scene": 0.3, "beat": 0.9},
    "music": {"track": music, "underVoice": 19, "then": None, "parts": None, "rests": []}, "hook": hook, "scenes": scenes}

CUTS = {
    "short-fire": SHORT("Short 1, one fire, sixteen thousand homeless (brief section 5). Opens on the fire with the hook words; ends on today's 9 in 10 and the subscribe line.",
        "el-sg-hook", {"text": "16,000 homeless in one day", "accent": "16,000", "until": 1.8}, [
        T("x1-fire", "photo", [L("In nineteen sixty-one, a single fire left {x1k}sixteen thousand people in Singapore without a home.", "In *1961,* a single fire left *16,000 people* in Singapore without a home.")],
          {"caption": ILLUS, "shots": [V("fire", old=True), V("fire-3", cue="x1k", old=True)]}),
        T("x1-village", "photo", [L("It tore through Bukit Ho Swee, | a village of wooden houses.", "It tore through *Bukit Ho Swee,* | a village of *wooden houses.*")],
          {"caption": ILLUS, "kicker": "25 May 1961", "shots": [V("fire-2", old=True), V("fire-4", cue="x1wood", old=True)]}),
        T("x1-promise", "photo", [L("The next day, the prime minister promised every family {x1new}a new flat, | even though some of those flats {x1still}were still being built.",
                                    "The next day, the prime minister promised every family *a new flat,* | even though some of those flats were *still being built.*")],
          {"kicker": "26 May 1961", "title": "A promise", "titleCue": "x1new", "shots": [V("construction-bw"), V("construction", cue="x1still")]}),
        T("x1-months", "photo", [L("Within months, the first families were moving into {x1flats}brand-new flats.", "Within months, the first families were moving into *brand-new flats.*")],
          {"shots": [dict(P("hdb-old"), move="in"), dict(P("hdb-old-2", "x1flats"), move="in")]}),
        T("x1-test", "photo", [L("That fire was the first big test | for Singapore's new public housing board.", "That fire was the *first big test* | for Singapore's new public housing board.")],
          {"shots": [V("construction-2")]}),
        T("x1-today", "photo", [L("Today, {x1nine}nine in ten households in Singapore own their home.", "Today, *nine in ten* households in Singapore *own their home.*")],
          {"title": "9 in 10 own their home", "titleCue": "x1nine", "shots": [V("hdb-block"), V("v-marina", cue="x1nine")]}),
        SUB("x1-sub"),
    ]),
    "short-cpf": SHORT("Short 2, a fifth of your pay, gone before payday (brief section 5). The CPF payslip graphic carries it.",
        "el-sg-sub", {"text": "20% gone before payday", "accent": "20%", "until": 1.8}, [
        T("x2-open", "photo", [L("In Singapore, {x2fifth}a fifth of your pay is gone before you ever see it.", "In Singapore, *a fifth of your pay* is gone before you ever see it.")],
          {"shots": [V("v-night-roads"), V("hdb-block", cue="x2fifth")]}),
        T("x2-cpf", "cpf", [L("If you're fifty-five or under, | {x220}twenty percent of your pay goes into a savings account | called the Central Provident Fund.",
                              "If you're 55 or under, | *20%* of your pay goes into a savings account | called the *Central Provident Fund.*"),
                            L("Then your employer adds {x217}another seventeen percent on top.", "Then your employer adds another *17%* on top.")],
          {"salary": 5000, "ownCue": "x220", "empCue": "x217", "stamp": False, "note": "Example monthly pay"}),
        T("x2-spend", "photo", [L("You can't spend that money on whatever you like, | {x2home}but you are allowed to spend it on a home.", "You can't spend that money on *whatever you like,* | but you *are* allowed to spend it on *a home.*")],
          {"title": "Allowed: a home", "titleCue": "x2home", "shots": [V("street-dusk"), dict(P("hdb-green", "x2home"), move="in")]}),
        T("x2-deposit", "photo", [L("So most people pay their deposit and their mortgage | {x2never}with money that never reached their pay packet.", "So most people pay their *deposit* and their *mortgage* | with money that *never reached their pay packet.*")],
          {"shots": [dict(P("hdb-4"), move="in"), dict(P("hdb-balconies", "x2never"), move="in")]}),
        T("x2-how", "photo", [L("That's how most people in Singapore end up owning a home, | {x2had}paid for with money they never had the chance to spend.",
                                "That's how most people in Singapore end up *owning a home,* | paid for with money they *never had the chance to spend.*")],
          {"shots": [V("v-marina"), dict(P("pinnacle", "x2had"), move="in")]}),
        SUB("x2-sub"),
    ]),
    "short-clock": SHORT("Short 3, every flat has a countdown (brief section 5). The lease clock carries it.",
        "el-sg-clock", {"text": "Your home has an expiry date", "accent": "expiry date", "until": 1.8}, [
        T("x3-open", "photo", [L("Almost everyone in Singapore owns their home, | {x3back}but one day the state will take it back.", "Almost everyone in Singapore *owns their home,* | but one day the state will *take it back.*")],
          {"shots": [V("hdb-block"), V("v-night-roads", cue="x3back")]}),
        T("x3-lease", "leaseclock", [L("Government flats in Singapore are sold on {x399}ninety-nine-year leases.", "Government flats in Singapore are sold on *99-year leases.*"),
                                     L("When the lease runs out, {x3end}the flat goes back to the state, | and the owner gets nothing for it.", "When the lease runs out, the flat goes *back to the state,* | and the owner gets *nothing* for it.")],
          {"from": 0, "steps": [{"to": 70, "cue": "x399", "dur": 2.4}], "endCue": "x3end", "endText": "Back to the state"}),
        T("x3-forty", "leaseclock", [L("For decades, that seemed a long way off, | {x340}but the oldest flats on sale today have fewer than forty years left.",
                                       "For decades, that seemed a long way off, | but the oldest flats on sale today have fewer than *40 years* left.")],
          {"kicker": "The oldest flats on sale", "from": 0, "steps": [{"to": 60, "cue": "x340", "dur": 2.6}]}),
        T("x3-vote", "photo", [L("The government plans to let some owners {x3vote}vote to sell their estates back early, | but the first of those votes isn't expected until {x32030}the early twenty-thirties.",
                                 "The government plans to let some owners *vote* to sell their estates back early, | but the first of those votes isn't expected until the *early 2030s.*")],
          {"title": "First votes: early 2030s", "titleCue": "x32030", "shots": [dict(P("hdb-old"), move="in"), dict(P("hdb-3", "x3vote"), move="in")]}),
        T("x3-end", "leaseclock", [L("So in Singapore, you can own your home, | {x3ever}but you can't own it forever.", "So in Singapore, you can *own your home,* | but you can't own it *forever.*")],
          {"from": 80, "endCue": "x3ever", "endText": "99 years"}),
        SUB("x3-sub"),
    ]),
}

script = {
    "id": "singapore-homes",
    "title": "Singapore Made Everyone a Homeowner. There's a Catch.",
    "channel": "MONEY STORIES FOREVER",
    "status": "Script draft 2 approved by the owner (18 December 2026). In production: storyboard, footage, new graphics.",
    "voice": {"engine": "elevenlabs", "voice": "GrVxA7Ub86nJH91Viyiv", "model": "eleven_v4"},
    # Music rule (owner, 6 December): no music under the main story. Music only in the cold open, the subscribe moment,
    # one feature stretch (the clock) and the ending, each piece made for its moment.
    "music": {"underVoice": 21, "parts": [
        {"at": "h-fire", "track": "el-sg-hook"},
        {"at": "ident", "track": None},
        {"at": "subscribe", "track": "el-sg-sub", "level": -2},
        {"at": "l-map", "track": None},
        {"at": "k-lease", "track": "el-sg-clock"},
        {"at": "k-sers", "track": None},
        {"at": "a-answer", "track": "el-sg-ending"}],
      "rests": [{"cue": "hclock2", "before": 0.2, "hold": 2}]},
    "pauses": {"line": 0.32, "scene": 0.7, "beat": 1.2},
    "leadIn": 0.5,
    "tail": 2.4,
    "photos": {k: {"pixabay": v} for k, v in PHOTOS.items()},
    "clips": {k: {"pixabay": v} for k, v in CLIPS.items()},
    "notes": [
        "Storyboard for script draft 2 (brief.md section 3). Words match the brief; only caption splits, cues and highlights are added.",
        "New templates (templates-g.tsx): leaseclock (the 99-year lease as a clock face, the video's signature graphic) and cpf (the payslip with CPF).",
        "No archive footage of the 1961 fire was found (Pixabay, Commons). Fire clips are graded black and white and captioned 'Illustrative footage'.",
        "Opening: the hook goes straight into the story (no title card); the sting stays as a short bumper (quality review, docs/19).",
    ],
    "scenes": S,
    "cuts": CUTS,
}

# ---------------- Word check against the brief ----------------
def norm(text):
    text = re.sub(r"\{[^}]*\}", "", text).replace("|", " ").replace("*", "")
    text = text.replace("’", "'").replace("`[beat]`", " ").replace("[beat]", " ")
    return re.sub(r"\s+", " ", text).strip()

def check_words():
    brief = (HERE / "brief.md").read_text()
    sec3 = brief.split("## 3.")[1].split("## 4.")[0]
    paras = [p for p in sec3.split("\n\n")[1:] if p.strip() and not p.startswith("#") and not p.startswith("*")]
    want = norm(" ".join(paras))
    got = norm(" ".join(l["say"] for s in S for l in s.get("lines", [])))
    problems = []
    if want != got:
        a, b = want.split(), got.split()
        i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
        problems.append(f"main video differs at word {i}: brief '{' '.join(a[i-6:i+8])}' / script '{' '.join(b[i-6:i+8])}'")
    sec5 = brief.split("## 5.")[1].split("## 6.")[0]
    shorts = [p.strip() for p in sec5.split("\n\n") if p.strip().endswith("Subscribe for more money stories.")]
    for (name, cut), want_s in zip(CUTS.items(), shorts):
        got_s = norm(" ".join(l["say"] for s in cut["scenes"] for l in s["lines"]))
        if norm(want_s) != got_s:
            a, b = norm(want_s).split(), got_s.split()
            i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
            problems.append(f"{name} differs at word {i}: brief '{' '.join(a[i-6:i+8])}' / script '{' '.join(b[i-6:i+8])}'")
    return problems

if __name__ == "__main__":
    probs = check_words()
    for p in probs: print("WORDS:", p)
    if probs: sys.exit(1)
    json.dump(script, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
    print(len(S), "scenes; words match the brief (main video and 3 Shorts)")
