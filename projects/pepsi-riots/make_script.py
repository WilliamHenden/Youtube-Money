"""Builds projects/pepsi-riots/script.json: script draft 1 (brief.md section 3, approved 31 December 2026),
the storyboard, and the three Shorts (brief section 5).

  python3 projects/pepsi-riots/make_script.py projects/pepsi-riots/script.json

Words must match brief.md exactly; only caption splits (|), cues ({name}) and highlights (*word*) are added here.
check_words() compares them and stops the build if a word differs.
Graphics made for this video are in pipeline/video/src/storyboard/templates-h.tsx.
"""
import json, re, sys, pathlib

HERE = pathlib.Path(__file__).parent

def L(say, show=None, **kw):
    d = {"say": say, "show": show or re.sub(r"\{[^}]*\}", "", say)}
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
TV = {"photo": "old-tv", "photoSize": [3000, 2002], "screen": [0.138, 0.145, 0.290, 0.315], "number": "349"}

# ---------------- Hook (music: Lightless Dawn) ----------------
sc("h-tv", "tvnumber", sound="none", props=dict(TV, cue="h349", kicker="The Philippines · May 1992"), lines=[
    L("In May nineteen ninety-two, the evening news in the Philippines read out {h349}a three-digit number, | and people all over the country thought they'd just become millionaires.",
      "In May *1992,* the evening news in the Philippines read out a *three-digit number,* | and people all over the country thought they'd just become *millionaires.*")])
sc("h-cap", "capspin", enter="fade", props={"photo": "cap-pile", "number": "349", "cue": "hcap", "big": "Up to 1 million pesos", "bigCue": "hmil", "sub": "About $40,000 in 1992"}, lines=[
    L("Pepsi had promised up to {hmil}a million pesos to anyone with the winning number {hcap}inside their bottle cap.",
      "Pepsi had promised up to *1 million pesos* to anyone with the winning number *inside their bottle cap.*")])
sc("h-flood", "capflood", enter="cut", props={"number": "349", "cue": "hprint", "fullCue": "hcaps", "big": "600,000 to 800,000 caps", "bigCue": "hcaps", "sub": "all with the winning number"}, lines=[
    L("But {hprint}that number had been printed on hundreds of thousands {hcaps}of caps, | and Pepsi wasn't going to pay.",
      "But that number had been printed on *hundreds of thousands* of caps, | and Pepsi *wasn't going to pay.*")])
sc("h-riot", "photo", enter="fade", props={"caption": ILLUS, "title": "At least 5 people killed", "titleCue": "hfive", "shots": [C("riot-night"), C("riot-night", "htruck", start=6.6, rate=0.7)]}, lines=[
    L("Over the next year there were riots, {htruck}burning trucks and grenades, | and {hfive}at least five people were killed.",
      "Over the next year there were *riots, burning trucks and grenades,* | and *at least 5 people* were killed.")])
sc("h-question", "photo", enter="fade", props={"photo": "wire-dusk"}, lines=[
    L("So how did a competition on a bottle of Pepsi {hq}turn deadly?", "So how did a competition on a bottle of Pepsi *turn deadly?*", beat=1.2)])
sc("ident", "ident", major=True, sound="sting", hold=3.0, enter="cut", props={"name": "MONEY STORIES FOREVER", "tagline": "How money really works"})

# ---------------- The family ----------------
sc("f-who", "photo", props={"kicker": "Manila, the Philippines", "title": "Victoria Angelo", "titleCue": "fvic", "overlayUntil": "fmum", "kickerUntil": "fnews",
        "shots": [C("manila-dusk"), P("manila-shacks", "fmum"), C("pasig", "fpoor"), C("wheel", "fjuan"), P("tricycles", "ffour"), C("newspaper", "fnews", old=True)]}, lines=[
    L("One of those bottle caps belonged to a woman called {fvic}Victoria Angelo.", "One of those bottle caps belonged to a woman called *Victoria Angelo.*"),
    L("{fmum}She was a mother of five, she was out of work, | and she lived in a shack with a tin roof in {fpoor}one of the poorest parts of Manila.",
      "She was *a mother of five,* she was out of work, | and she lived in *a shack with a tin roof* in one of the poorest parts of Manila."),
    L("Her husband, {fjuan}Juanito, pedalled passengers around in a three-wheeled cab, | and he made {ffour}about four dollars a day.",
      "Her husband, *Juanito,* pedalled passengers around in a three-wheeled cab, | and he made about *$4 a day.*"),
    L("{fnews}An American newspaper told their story in nineteen ninety-three.", "An American newspaper told their story in *1993.*")])
sc("f-advert", "quote", props={"kicker": "Pepsi's adverts, 1992", "text": "Today, you could be a millionaire.", "accent": "millionaire", "cue": "fad"}, lines=[
    L("Pepsi's adverts said, {fad}\"Today, you could be a millionaire,\" | and the whole family was hooked.", "Pepsi's adverts said, *\"Today, you could be a millionaire,\"* | and the whole family was *hooked.*")])
sc("f-habit", "photo", enter="fade", props={"shots": [C("cola-pour", start=4), C("praying", "fpray"), C("tv-static", "fnight")]}, lines=[
    L("They drank Pepsi with every meal, | and every morning {fpray}they prayed for the right bottle cap.", "They drank Pepsi with *every meal,* | and every morning they *prayed* for the right bottle cap."),
    L("Every night, {fnight}they crowded around a small television with their neighbours | to see if they'd won.", "Every night, they crowded around *a small television* with their neighbours | to see if they'd won.")])
sc("f-prize", "number", props={"label": "The top prize", "value": 1000000, "suffix": " pesos", "cue": "fmil", "caption": "About $40,000 in 1992"}, lines=[
    L("The top prize was {fmil}a million pesos, | which was worth about forty thousand dollars at the time.", "The top prize was *1 million pesos,* | which was worth about *$40,000* at the time.")])
sc("f-days", "workdays", enter="fade", props={"years": 27, "to": 5, "climbCue": "dclimb", "climbDur": 2.4, "perDay": "About $4 a day, pedalling a cab", "topLabel": "To earn the jackpot",
        "bottomLabel": "", "note": "One block is a year of work, every single day"}, lines=[
    L("If Juanito had pedalled every single day, | it would have taken him {dclimb}about twenty-seven years to earn that much.",
      "If Juanito had pedalled *every single day,* | it would have taken him about *27 years* to earn that much.")])
sc("f-drink", "clip", enter="fade", props={"clip": "cola-ice", "start": 6, "move": "in"}, lines=[
    L("Pepsi was offering it for the price of a drink.", "Pepsi was offering it for *the price of a drink.*")])

# ---------------- Number Fever ----------------
sc("n-name", "photo", props={"kicker": "February 1992", "title": "Number Fever", "titleCue": "nfev", "caption": ILLUS, "shots": [C("bottling")]}, lines=[
    L("The competition was called {nfev}Number Fever, | and it started in February nineteen ninety-two.", "The competition was called *Number Fever,* | and it started in *February 1992.*")])
sc("n-how", "capparts", props={"kicker": "How it worked", "caps": [{"number": "349", "prize": "1,000,000 pesos"}], "note": "Illustration",
        "parts": [{"of": "number", "label": "A three-digit number", "cue": "ndig"}, {"of": "prize", "label": "A prize", "text": "100 pesos to 1 million pesos", "cue": "nprz"}]}, lines=[
    L("Inside the caps of Pepsi and some of its other drinks, | there was {ndig}a three-digit number.", "Inside the caps of Pepsi and some of its other drinks, | there was a *three-digit number.*"),
    L("The cap also showed {nprz}a prize, | which could be anything from a hundred pesos to a million.", "The cap also showed *a prize,* | which could be anything from *100 pesos* to *1 million.*")])
sc("n-nightly", "photo", enter="fade", props={"title": "Match it, and you win", "titleCue": "nmatch", "shots": [P("tv-dark"), C("tv-glitch", "nmatch", rate=0.8)]}, lines=[
    L("Every night, a winning number was announced on television, | and {nmatch}if it matched your cap, the prize was yours.", "Every night, a winning number was announced on television, | and if it *matched your cap,* the prize was yours.")])
sc("n-sales", "bars", props={"kicker": "Pepsi's sales in the Philippines, a month", "bars": [
        {"label": "Before", "value": 10, "display": "$10m", "color": "muted", "cue": "n10"},
        {"label": "During Number Fever", "value": 14, "display": "$14m", "color": "yellow", "highlight": True, "cue": "n14"}], "note": "As reported at the time"}, lines=[
    L("It {n10}worked brilliantly.", "It worked *brilliantly.*"),
    L("Pepsi's sales in the Philippines reportedly went from about ten million dollars a month {n14}to fourteen million.", "Pepsi's sales in the Philippines reportedly went from about *$10 million* a month to *$14 million.*")])
sc("n-real", "split", props={"kicker": "By May 1992",
        "left": {"label": "Prizes claimed", "value": 51000, "prefix": "~", "cue": "n51", "color": "cream"},
        "right": {"label": "Of those, jackpots", "value": 17, "cue": "n17", "color": "yellow"}}, lines=[
    L("And the prizes were real.", "And the prizes were *real.*"),
    L("By May, {n51}around fifty-one thousand of them had been claimed, | and {n17}seventeen of those were jackpots.", "By May, around *51,000* of them had been claimed, | and *17* of those were jackpots.")])
sc("n-more", "photo", enter="fade", props={"title": "5 more weeks", "titleCue": "nfive", "shots": [P("jeepneys"), C("cebu", "nfive"), C("trikes", "nwrong")]}, lines=[
    L("So when the competition was due to finish, | Pepsi did what most companies would do with a hit, | and {nfive}kept it going for another five weeks.",
      "So when the competition was due to finish, | Pepsi did what most companies would do with a hit, | and kept it going for *another 5 weeks.*"),
    L("{nwrong}That's where it started to go wrong.", "That's where it started to *go wrong.*")])
sc("n-firm", "capsheet", props={"overview": True, "intro": "000 to 999", "introText": "picked in advance by a firm in Mexico", "winCue": "nwin", "dudCue": "ndud", "labels": {"win": "winning numbers"}}, lines=[
    L("A firm in Mexico had picked the numbers in advance.", "A firm in *Mexico* had picked the numbers in advance."),
    L("For the first run, {nwin}sixty numbers were winners, | and {ndud}five hundred and ten were duds.", "For the first run, *60 numbers* were winners, | and *510* were duds."),
    L("A dud could be printed as many times as Pepsi liked, | because it was never going to win.", "A dud could be printed *as many times as Pepsi liked,* | because it was *never going to win.*")])
sc("n-code", "capparts", props={"kicker": "A winning cap", "caps": [{"number": "349", "prize": "1,000,000 pesos", "code": "L-1234-AB"}], "note": "Illustration: the code is an example",
        "parts": [{"of": "code", "label": "A security code", "text": "Proof that the cap was a real winner", "cue": "ncode"}]}, lines=[
    L("But each winning cap also carried {ncode}a security code, | a short string of letters and numbers that proved it was real.", "But each winning cap also carried a *security code,* | a short string of letters and numbers that *proved it was real.*")])
sc("n-349", "capsheet", props={"lit": True, "zoomCue": "n349", "flipCue": "nflip"}, lines=[
    L("{n349}Three four nine was one of the duds, | and it was already on hundreds of thousands of caps.", "*349* was one of the duds, | and it was already on *hundreds of thousands* of caps."),
    L("But the extra five weeks needed twenty-five new winning numbers.", "But the extra 5 weeks needed *25 new winning numbers.*"),
    L("Somehow, three four nine {nflip}ended up as one of them.", "Somehow, *349* ended up as *one of them.*")])

# ---------------- The night of the number (feature stretch, music: Rising Tide) ----------------
sc("t-tv", "tvnumber", major=True, sound="none", props=dict(TV, cue="t349", kicker="25 May 1992"), lines=[
    L("On the twenty-fifth of May, the evening news announced the next winning number, | and it was {t349}three four nine.", "On *25 May,* the evening news announced the next winning number, | and it was *349.*")])
sc("t-dreams", "photo", enter="fade", props={"title": "“We are a millionaire!”", "titleCue": "tscream", "overlayUntil": "tschool",
        "shots": [P("caps-gold"), P("caps-red", "tcaps"), P("classroom", "tschool"), P("jeepney-2", "tjeep"), P("stilt-homes", "thouse")]}, lines=[
    L("In that shack in Manila, Victoria Angelo spread {tcaps}her collection of caps out on the table and screamed, | {tscream}\"We are a millionaire!\"",
      "In that shack in Manila, Victoria Angelo spread her collection of caps out on the table and screamed, | *\"We are a millionaire!\"*"),
    L("{tschool}She told her children that they could finish school and go to college.", "She told her children that they could *finish school* and go to *college.*"),
    L("{tjeep}She told her husband that he could buy a jeep | and carry passengers in that instead.", "She told her husband that he could *buy a jeep* | and carry passengers in that instead."),
    L("{thouse}And she told herself that they could finally buy a real house.", "And she told herself that they could finally buy *a real house.*")])
sc("t-flood", "capflood", enter="cut", props={"number": "349", "cue": "tsame", "fullCue": "thomes", "big": "Meant to win: 2", "bigCue": "ttwo", "sub": "Really printed: 600,000 to 800,000", "subCue": "test"}, lines=[
    L("But {tsame}the same thing was happening in homes {thomes}all over the country.", "But the same thing was happening in homes *all over the country.*"),
    L("{ttwo}Only two caps with that number were reportedly meant to win.", "Only *2 caps* with that number were reportedly meant to win."),
    L("Nobody knows exactly how many were really out there, | but estimates run from {test}six hundred thousand to eight hundred thousand.", "Nobody knows exactly how many were really out there, | but estimates run from *600,000* to *800,000.*")])
sc("t-bill", "billscale", major=True, sound="none", props={"kicker": "If Pepsi had paid every cap",
        "bill": {"value": 32, "big": "$32bn to pay", "text": "1 million pesos on every cap", "cue": "tbill"},
        "whole": {"value": 60.4, "big": "$60bn", "text": "everything the Philippine economy produced in 1992", "cue": "thalf"},
        "dot": {"value": 0.002, "big": "$2m", "text": "Pepsi's budget for the prizes", "cue": "tbudget"},
        "source": "Drawn to scale. Economy: World Bank, 1992. Bill: Time, 1993"}, lines=[
    L("If Pepsi had paid a million pesos on every one of them, | the bill could have reached {tbill}thirty-two billion dollars.", "If Pepsi had paid 1 million pesos on every one of them, | the bill could have reached *$32 billion.*"),
    L("That's {thalf}more than half of everything the Philippine economy produced that year.", "That's *more than half* of everything the Philippine economy produced that year."),
    L("{tbudget}Pepsi's budget for the prizes was two million.", "Pepsi's budget for the prizes was *$2 million.*")])

# ---------------- The gates ----------------
sc("g-gates", "photo", props={"caption": ILLUS, "title": "Thousands at the gates", "titleCue": "gthou", "overlayUntil": "glock",
        "shots": [C("telephone"), C("window-rain", "glate"), C("feet", "gmorn"), C("street-feet", "gplants"), C("gate", "glock"), C("razor", "gwire", start=6), C("riot-night", "griot", start=10)]}, lines=[
    L("That same night, a manager at Pepsi told a government official that there'd been a mistake.", "That same night, a manager at Pepsi told a government official that there'd been *a mistake.*"),
    L("{glate}But it was far too late for that.", "But it was *far too late* for that."),
    L("{gmorn}By the next morning, {gthou}thousands of people were turning up | {gplants}at Pepsi's bottling plants to collect their money.", "By the next morning, *thousands of people* were turning up | at Pepsi's bottling plants *to collect their money.*"),
    L("{glock}The company locked its gates and put up {gwire}barbed wire, | and {griot}some of the crowds rioted.", "The company *locked its gates* and put up *barbed wire,* | and some of the crowds *rioted.*")])
sc("g-imagine", "tvnumber", enter="fade", sound="none", props=dict(TV, on=True, label="LAST NIGHT'S NUMBER"), lines=[
    L("Imagine standing in that crowd.", "*Imagine* standing in that crowd."),
    L("You've got the number they read out on television, | and you've spent the night deciding what to do with the money.", "You've got *the number they read out* on television, | and you've spent the night deciding *what to do with the money.*")])
sc("g-caps", "capparts", props={"kicker": "Same number. Same night.", "note": "Illustration: the code is an example", "caps": [
        {"number": "349", "prize": "1,000,000 pesos", "code": "L-1234-AB", "verdict": "A winner", "sub": "with the security code", "cue": "gcode"},
        {"number": "349", "prize": "1,000,000 pesos", "code": "", "verdict": "The wrong cap", "sub": "no security code", "color": "red", "cue": "gwrong"}]}, lines=[
    L("Then you're told that you've got the right number {gwrong}on the wrong cap.", "Then you're told that you've got *the right number* on *the wrong cap.*"),
    L("That was Pepsi's position.", "That was *Pepsi's position.*"),
    L("It blamed a computer error, | and it said that a cap {gcode}without the right security code had never been a winner.", "It blamed *a computer error,* | and it said that a cap without the right security code had *never been a winner.*")])
sc("g-3am", "photo", enter="fade", props={"kicker": "3 a.m., 27 May 1992", "title": "500 pesos, about $20", "titleCue": "g500", "shots": [C("clock"), C("boardroom", "gmeet", start=5), P("manila-bay", "g500")]}, lines=[
    L("At three o'clock in the morning on the twenty-seventh of May, | {gmeet}Pepsi's executives held an emergency meeting, and they came up with an offer.", "At *3 a.m.* on 27 May, | Pepsi's executives held *an emergency meeting,* and they came up with an offer."),
    L("Anyone with a three four nine cap could have {g500}five hundred pesos, | as a gesture of goodwill.", "Anyone with a *349* cap could have *500 pesos,* | as a *gesture of goodwill.*"),
    L("That was about twenty dollars.", "That was about *$20.*")])
sc("g-days", "workdays", major=True, sound="none", props={"years": 27, "to": 5, "from": "full", "climbCue": "gfam", "fallCue": "gfall", "perDay": "About $4 a day, pedalling a cab", "topLabel": "The jackpot",
        "bottomLabel": "What Pepsi offered instead", "note": "One block is a year of work, every single day"}, lines=[
    L("For a family like the Angelos, | {gfam}twenty-seven years of work {gfall}had just turned into about five days.", "For a family like the Angelos, | *27 years* of work had just turned into about *5 days.*")])
sc("g-official", "photo", enter="fade", props={"kicker": "A Pepsi official, looking back", "title": "They expected a few thousand", "titleCue": "gfew", "shots": [P("manila-night"), C("cebu", "gfew", start=3)]}, lines=[
    L("One Pepsi official later said that you should {gnever}never make a decision at three in the morning, | and that his bosses had expected {gfew}a few thousand people at most.",
      "One Pepsi official later said that you should *never make a decision at 3 in the morning,* | and that his bosses had expected *a few thousand* people at most.")])
sc("g-486", "bars", props={"kicker": "What the goodwill offer cost", "bars": [
        {"label": "The whole prize budget", "value": 2, "display": "$2m", "color": "muted", "cue": "gbud"},
        {"label": "Paid out, 500 pesos at a time", "value": 8.9, "display": "$8.9m", "color": "yellow", "highlight": True, "cue": "g9"}], "note": "More than 486,000 people took the offer"}, lines=[
    L("{gbud}More than four hundred and eighty-six thousand turned up.", "More than *486,000* turned up."),
    L("It cost Pepsi {g9}nearly nine million dollars, | which was more than four times its whole prize budget.", "It cost Pepsi *nearly $9 million,* | which was *more than 4 times* its whole prize budget.")])
sc("g-refuse", "photo", enter="fade", props={"caption": ILLUS, "shots": [C("shadows"), P("caps-red", "gowed")]}, lines=[
    L("But thousands of others refused, | because as far as they were concerned, {gowed}Pepsi owed them the prize on the cap.", "But *thousands of others refused,* | because as far as they were concerned, *Pepsi owed them* the prize on the cap.")])

# ---------------- Subscribe moment (music: Impact Prelude) ----------------
sc("subscribe", "subscribe", sound="pop", props={"line": "Enjoying the story?", "sub": "It'll be the cheapest thing you do all day.", "cue": "sub"}, lines=[
    L("If you're enjoying this, | you could always {sub}subscribe. | It'll be the cheapest thing you do all day.", "If you're enjoying this, | you could always *subscribe.* | It'll be *the cheapest thing* you do all day."),
    L("Now, back to Manila.", "Now, back to *Manila.*")])

# ---------------- The grenades (no music, few effects) ----------------
sc("r-org", "photo", enter="fade", sound="none", props={"caption": ILLUS, "title": "Coalition 349", "titleCue": "rcoal", "overlayUntil": "rmost", "shots": [C("feet", start=6), C("crowd-above", "rboy"), P("protest-smoke", "rmost")]}, lines=[
    L("The people who refused got organised.", "The people who refused *got organised.*"),
    L("They formed groups with names like {rcoal}Coalition Three Four Nine, | {rboy}they called for a boycott, and they marched outside Pepsi's offices.", "They formed groups with names like *Coalition 349,* | they called for *a boycott,* and they *marched* outside Pepsi's offices."),
    L("{rmost}Most of those protests were peaceful, | but not all of them.", "Most of those protests were *peaceful,* | but *not all of them.*")])
sc("r-attacks", "icons", sound="none", props={"kicker": "The attacks on Pepsi", "items": [
        {"icon": "delivery-truck", "label": "30+ trucks", "text": "stoned, tipped over or set on fire", "cue": "r30"},
        {"icon": "fire", "label": "Homemade bombs", "text": "thrown at plants and offices", "cue": "rbomb"},
        {"icon": "warning", "label": "Death threats", "text": "bodyguards around the clock", "cue": "rthr"}]}, lines=[
    L("{r30}More than thirty of Pepsi's delivery trucks were stoned, tipped over or set on fire.", "More than *30* of Pepsi's delivery trucks were *stoned, tipped over or set on fire.*"),
    L("{rbomb}Homemade bombs were thrown at its plants and offices, | and its executives had {rthr}so many death threats that they needed bodyguards around the clock.",
      "*Homemade bombs* were thrown at its plants and offices, | and its executives had so many *death threats* that they needed bodyguards around the clock.")])
sc("r-salem", "photo", enter="fade", sound="none", props={"title": "Paciencia Salem, 64", "titleCue": "rpac", "shots": [C("window-rain")]}, lines=[
    L("{rpac}Paciencia Salem was sixty-four, | and she said her husband had died of heart failure at one of the rallies.", "*Paciencia Salem* was 64, | and she said her husband had died of *heart failure* at one of the rallies."),
    L("She was still going to them.", "She was *still going* to them.")])
sc("r-ghost", "quote", sound="none", props={"text": "Even if I die here, my ghost will come to fight Pepsi.", "accent": "my ghost will come", "by": "Paciencia Salem, 1993", "cue": "reven"}, lines=[
    L("{reven}\"Even if I die here,\" she told a reporter, | \"my ghost will come to fight Pepsi.\"", "*\"Even if I die here,\"* she told a reporter, | *\"my ghost will come to fight Pepsi.\"*")])
sc("r-manila", "map", enter="fade", sound="none", props={"kicker": "13 February 1993", "center": [122.5, 12.5], "span": 24, "countries": [{"name": "Philippines", "color": "muted"}],
        "points": [{"lon": 121.0, "lat": 14.6, "label": "Manila", "cue": "rfeb", "big": True}],
        "zoomTo": {"center": [121.6, 14.2], "span": 9, "cue": "rfeb", "dur": 3}}, lines=[
    L("Then, on {rfeb}the thirteenth of February nineteen ninety-three, | somebody threw a grenade at a Pepsi truck that was parked in a suburb of Manila.", "Then, on *13 February 1993,* | somebody threw *a grenade* at a Pepsi truck that was parked in a suburb of Manila."),
    L("It bounced off the truck.", "It *bounced off* the truck.")])
sc("r-two", "photo", enter="fade", sound="none", props={"shots": [C("candle-red")]}, lines=[
    L("The explosion killed a schoolteacher and a five-year-old girl, | and it wounded six other people.", "The explosion killed *a schoolteacher* and *a 5-year-old girl,* | and it wounded 6 other people.")])
sc("r-davao", "map", enter="fade", sound="none", props={"kicker": "Three months later", "center": [123.4, 11], "span": 21, "countries": [{"name": "Philippines", "color": "muted"}],
        "points": [{"lon": 121.0, "lat": 14.6, "label": "Manila"}, {"lon": 125.6, "lat": 7.1, "label": "Davao", "cue": "rdav", "big": True}],
        "zoomTo": {"center": [125.2, 8.4], "span": 11, "cue": "rdav", "dur": 3}}, lines=[
    L("Three months later, in {rdav}the southern city of Davao, | somebody threw another grenade into a Pepsi warehouse.", "Three months later, in the southern city of *Davao,* | somebody threw *another grenade* into a Pepsi warehouse."),
    L("That one killed three people who worked there.", "That one killed *3 people* who worked there.")])
sc("r-five", "photo", enter="fade", sound="none", props={"shots": [C("candle-out")]}, lines=[
    L("That's at least five people dead, | and it had all started with a competition to sell more fizzy drinks.", "That's *at least 5 people* dead, | and it had all started with a competition *to sell more fizzy drinks.*", beat=1.2)])

# ---------------- Who did it ----------------
sc("w-suspects", "notproven", sound="none", props={"kicker": "The obvious suspects", "cards": [{"who": "The angry cap holders", "text": "Police arrested several leaders of one protest group", "cue": "wobv"},
        {"who": "The key witness", "text": "He turned out to be a Pepsi security guard", "cue": "wkey"}], "noStamp": True}, lines=[
    L("The obvious suspects were {wobv}the angry cap holders, | and police arrested several leaders of one protest group.", "The obvious suspects were *the angry cap holders,* | and police *arrested* several leaders of one protest group."),
    L("But in December nineteen ninety-three, investigators said they'd been fooled by {wkey}a key witness, | who turned out to be a Pepsi security guard.", "But in *December 1993,* investigators said they'd been *fooled by a key witness,* | who turned out to be *a Pepsi security guard.*")])
sc("w-report", "photo", enter="fade", sound="none", props={"kicker": "The investigators' report, December 1993", "caption": ILLUS, "title": "It accused Pepsi's own company", "titleCue": "wacc", "overlayUntil": "wthree",
        "shots": [C("typewriter"), C("riot-night", "whire", start=3), C("police-light", "wthree")]}, lines=[
    L("Their new report {wacc}accused Pepsi's company in the Philippines | {whire}of hiring men to attack its own property, so that the protesters would get the blame.", "Their new report accused *Pepsi's company in the Philippines* | of hiring men to *attack its own property,* so that the protesters would *get the blame.*"),
    L("{wthree}According to the investigators, three men had confessed.", "According to the investigators, *3 men had confessed.*")])
sc("w-theories", "icons", sound="none", props={"kicker": "Two answers to the report", "items": [
        {"icon": "draw:contract", "label": "Pepsi's lawyer", "text": "Dismissed it: protest leaders already faced a case", "cue": "wlaw"},
        {"icon": "magnifying-glass-tilted-left", "label": "One senator", "text": "Rival drinks companies could be behind it", "cue": "wsen"}]}, lines=[
    L("{wlaw}Pepsi's lawyer dismissed the report, | and said there was already a case against the protest leaders.", "*Pepsi's lawyer* dismissed the report, | and said there was already a case against *the protest leaders.*"),
    L("{wsen}One senator had another theory, | which was that rival drinks companies could be behind the attacks.", "*One senator* had another theory, | which was that *rival drinks companies* could be behind the attacks.")])
sc("w-none", "notproven", major=True, sound="none", props={"kicker": "So who threw the grenades?", "cards": [{"who": "The protesters"}, {"who": "Pepsi's own company"}, {"who": "A rival drinks company"}],
        "stampCue": "wnone", "foot": "No conviction that we can find", "footCue": "wconv"}, lines=[
    L("As far as we can find, {wnone}none of those claims was ever proven, | and we couldn't find a record of {wconv}anyone being convicted of the killings.", "As far as we can find, *none of those claims* was ever proven, | and we couldn't find a record of *anyone being convicted* of the killings.")])
sc("w-ending", "photo", enter="fade", sound="none", props={"shots": [C("manila-post"), ]}, lines=[
    L("More than thirty years later, | the worst part of this story still doesn't have an ending.", "More than *30 years later,* | the worst part of this story *still doesn't have an ending.*")])

# ---------------- Fourteen years in court ----------------
sc("c-22k", "split", props={"left": {"label": "To settle the money", "value": 14, "suffix": " years", "cue": "c14", "color": "cream"}, "right": {"label": "Took legal action", "value": 22000, "prefix": "~", "cue": "c22", "color": "yellow"}}, lines=[
    L("The fight over the money was settled in the end, | but {c14}it took fourteen years.", "The fight over the money was settled in the end, | but it took *14 years.*"),
    L("{c22}About twenty-two thousand people took legal action against Pepsi, | and at first, things seemed to be going their way.", "About *22,000 people* took legal action against Pepsi, | and at first, things seemed to be *going their way.*")])
sc("c-senate", "photo", enter="fade", props={"title": "“Gross negligence”", "titleCue": "cgross", "shots": [P("flag")]}, lines=[
    L("A Senate committee accused Pepsi of {cgross}gross negligence.", "A Senate committee accused Pepsi of *gross negligence.*")])
sc("c-fine", "grid", props={"kicker": "The government's fine, against one jackpot", "value": 15, "color": "yellow", "cue": "cfine", "fillDur": 1.2, "big": "150,000", "bigCue": "cfine", "text": "pesos, out of a 1,000,000-peso jackpot",
        "source": "The most the law allowed"}, lines=[
    L("The government also fined the company {cfine}a hundred and fifty thousand pesos, | which was the most that the law allowed.", "The government also fined the company *150,000 pesos,* | which was the most that the law allowed."),
    L("It was less than a sixth of one jackpot.", "It was *less than a sixth* of one jackpot.")])
sc("c-2006", "timeline", props={"kicker": "Fourteen years", "events": [
        {"label": "1992", "text": "The number is read out", "cue": "cy0"}, {"label": "1993", "text": "The grenades", "cue": "cy1"},
        {"label": "2006", "text": "The Supreme Court clears Pepsi", "cue": "c06", "highlight": True}]}, lines=[
    L("{cy0}In June {cy1}two thousand and six, | {c06}the Supreme Court of the Philippines cleared Pepsi.", "In *June 2006,* | the Supreme Court of the Philippines *cleared Pepsi.*"),
    L("It found no proof of negligence, | and it said the company didn't owe anyone a million pesos for a cap without the right code.", "It found *no proof of negligence,* | and it said the company didn't owe anyone 1 million pesos for a cap *without the right code.*")])
sc("c-both", "photo", enter="fade", props={"shots": [C("manila-hall"), C("fence-night", "cfence"), P("cap-pile", "chand")]}, lines=[
    L("You can see why, | because no company could hand over half a country's economy.", "You can see why, | because no company could hand over *half a country's economy.*"),
    L("{cfence}But you can see it from the other side of the fence as well.", "But you can see it from *the other side of the fence* as well."),
    L("The number on television {chand}was the number in your hand, | and the mistake wasn't yours.", "The number on television was *the number in your hand,* | and *the mistake wasn't yours.*")])
sc("c-2020", "quote", props={"kicker": "PepsiCo, 2020", "text": "…any pain and suffering our mistake caused the people of the Philippines.", "accent": "our mistake", "by": "What Pepsi's parent company said it deeply regretted", "cue": "cpain"}, lines=[
    L("In twenty twenty, Pepsi's parent company in America {cpain}said it deeply regretted | \"any pain and suffering our mistake caused the people of the Philippines.\"",
      "In *2020,* Pepsi's parent company in America said it deeply regretted | *\"any pain and suffering our mistake caused the people of the Philippines.\"*")])

# ---------------- The answer, and the takeaway (music from a-lesson: Bittersweet) ----------------
sc("a-answer", "capflood", enter="fade", sound="none", props={"number": "349", "cue": "aprint", "fullCue": "atimes", "big": "A losing number, read out as the winner", "bigCue": "aread"}, lines=[
    L("So that's how a bottle cap turned deadly.", "So that's how a bottle cap *turned deadly.*"),
    L("{aprint}A losing number was printed {atimes}hundreds of thousands of times, | and then {aread}it was read out as the winner.", "*A losing number* was printed hundreds of thousands of times, | and then it was *read out as the winner.*")])
sc("a-forty", "split", sound="none", props={"left": {"label": "What they thought they'd won", "value": 40000, "prefix": "$", "cue": "a40", "color": "cream", "caption": "at most"},
        "right": {"label": "What they were offered", "value": 20, "prefix": "$", "cue": "a20", "color": "yellow", "caption": "as a gesture of goodwill"}}, lines=[
    L("People who thought they'd {a40}won as much as forty thousand dollars | were offered {a20}twenty.", "People who thought they'd won as much as *$40,000* | were offered *$20.*"),
    L("And by the following summer, | at least five people had been killed.", "And by the following summer, | *at least 5 people* had been killed.")])
sc("a-lesson", "photo", enter="fade", props={"title": "Read the small print first", "titleCue": "afirst", "overlayUntil": "ajack", "shots": [C("page"), C("typing", "aoffer"), C("contract", "apart"), C("bottling-2", "ajack")]}, lines=[
    L("There's a lesson in it for the rest of us, | and it's in that security code.", "There's *a lesson* in it for the rest of us, | and it's in that *security code.*"),
    L("{aoffer}When somebody offers you a prize, a bonus or a guaranteed return, | the big number is always in the advert.", "When somebody offers you *a prize, a bonus or a guaranteed return,* | the big number is always *in the advert.*"),
    L("{apart}The part that decides whether you'll ever see the money is in the small print, | {afirst}so read that part first.", "The part that decides whether you'll ever see the money is in *the small print,* | so *read that part first.*"),
    L("{ajack}And remember that a jackpot can only be that big | because almost everybody loses.", "And remember that a jackpot can only be *that big* | because *almost everybody loses.*")])
sc("a-trace", "clip", enter="cut", props={"clip": "newspaper", "old": True, "start": 7, "move": "in", "caption": ILLUS}, lines=[
    L("As for Victoria Angelo, | the last trace of her we can find is that newspaper story from nineteen ninety-three.", "As for *Victoria Angelo,* | the last trace of her we can find is that newspaper story from *1993.*")])
sc("a-dontknow", "photo", enter="fade", props={"shots": [P("manila-sunset"), C("boats", "aif2")]}, lines=[
    L("We don't know if she ever took the five hundred pesos, | {aif2}or if she ever got her real house.", "*We don't know* if she ever took the 500 pesos, | or if she ever got *her real house.*")])
sc("a-last", "tvnumber", enter="fade", sound="none", props=dict(TV, on=True, cue="abut", offCue="aelse"), lines=[
    L("{abut}But for one night in May, she was a millionaire.", "But for *one night in May,* she was *a millionaire.*"),
    L("The trouble was, so was {aelse}everybody else.", "The trouble was, so was *everybody else.*", pause=0.9)])
sc("end", "end", props={"kicker": "Money Stories Forever", "title": "Subscribe to keep up with the latest money stories", "thanks": "Thanks for watching", "titleCue": "esub"}, lines=[
    L("Thanks for watching.", "Thanks for watching.", beat=0.9),
    L("{esub}Subscribe to keep up with the latest money stories.", "Subscribe to keep up with the latest money stories.")])

# ---------------- Footage (Pixabay ids; none marked AI-made; picked 31 December 2026) ----------------
# There is no free footage of the 1992-93 events. Real Philippine shots: manila-*, cebu, trikes, boats, jeepneys, tricycles.
# Riot, crowd and gate shots are from elsewhere, so they carry "Illustrative footage".
CLIPS = {"riot-night": 423, "manila-dusk": 116681, "manila-hall": 298215, "manila-post": 298212, "boats": 278802, "pasig": 298216, "cebu": 380571, "trikes": 218362,
         "wheel": 9058, "cola-pour": 79908, "cola-ice": 80136, "praying": 134931, "tv-static": 88738, "tv-glitch": 29552, "bottling": 81241, "bottling-2": 31325,
         "telephone": 257351, "window-rain": 11722, "feet": 3627, "street-feet": 21782, "gate": 62382, "razor": 238392, "clock": 224421, "boardroom": 1191,
         "shadows": 42696, "crowd-above": 6387, "candle-red": 141825, "candle-out": 12659, "typewriter": 25834, "police-light": 7315,
         "fence-night": 28860, "page": 84007, "typing": 24527, "contract": 198890, "newspaper": 2241}
PHOTOS = {"old-tv": 1844964, "cap-pile": 3762866, "caps-gold": 4457035, "caps-red": 298232, "wire-dusk": 5007566, "manila-shacks": 321674, "tricycles": 667795,
          "tv-dark": 538041, "jeepneys": 4951855, "jeepney-2": 4951856, "classroom": 2093744, "stilt-homes": 2582432, "manila-night": 79391, "manila-bay": 2309658,
          "protest-smoke": 6129239, "flag": 1195394, "manila-sunset": 1709394}

script = {
    "id": "pepsi-riots",
    "title": "The Pepsi Riots: A Deadly Jackpot",
    "channel": "MONEY STORIES FOREVER",
    "status": "Script draft 1 approved by the owner (31 December 2026). In production: draft render.",
    "voice": {"engine": "elevenlabs", "voice": "GrVxA7Ub86nJH91Viyiv", "model": "eleven_v4"},
    # Music only in the cold open, the subscribe moment, one feature stretch and the ending (docs/05). None of it is AI-made
    # (31 December: the owner wants to keep clear of AI labels). No music under the grenades.
    "music": {"underVoice": 21, "parts": [
        {"at": "h-tv", "track": "lightless-dawn"},
        {"at": "ident", "track": None},
        {"at": "t-tv", "track": "rising-tide"},
        {"at": "t-bill", "track": None},
        {"at": "subscribe", "track": "impact-prelude", "start": 5, "level": -2},
        {"at": "r-org", "track": None},
        {"at": "a-lesson", "track": "bittersweet"}],
      "rests": []},
    "pauses": {"line": 0.32, "scene": 0.7, "beat": 1.2},
    "leadIn": 0.5,
    "tail": 2.4,
    "photos": {k: {"pixabay": v} for k, v in PHOTOS.items()},
    "clips": {k: {"pixabay": v} for k, v in CLIPS.items()},
    "notes": [
        "Storyboard for script draft 1 (brief.md section 3). Words match the brief; only caption splits, cues and highlights are added.",
        "Templates made for this video (templates-h.tsx): tvnumber, capspin, capflood, capsheet, workdays, capparts, billscale, notproven.",
        "No free footage of the 1992-93 events exists; crowd, riot and gate shots are captioned 'Illustrative footage'. No Pepsi logos.",
        "Music is by Kevin MacLeod (CC BY 4.0): the credits file must go in the description.",
    ],
    "scenes": S,
    "cuts": {},
}

# ---------------- Word check against the brief ----------------
def norm(text):
    text = re.sub(r"\{[^}]*\}", "", text).replace("|", " ").replace("*", "")
    text = text.replace("’", "'").replace("`[beat]`", " ").replace("[beat]", " ")
    return re.sub(r"\s+", " ", text).strip()

def check_words():
    sec3 = (HERE / "brief.md").read_text().split("## 3.")[1].split("## 4.")[0]
    paras = [p for p in sec3.split("\n\n")[1:] if p.strip() and not p.startswith("#") and not p.startswith("*")]
    want, got = norm(" ".join(paras)), norm(" ".join(l["say"] for s in S for l in s.get("lines", [])))
    problems = []
    if want != got:
        a, b = want.split(), got.split()
        i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
        problems.append(f"main video differs at word {i}: brief '{' '.join(a[max(i-6,0):i+8])}' / script '{' '.join(b[max(i-6,0):i+8])}'")
    for s in S:
        for l in s.get("lines", []):
            if l["say"].count("|") != l["show"].count("|"): problems.append(f"{s['id']}: caption splits differ")
        cues = re.findall(r"\{([^}]*)\}", " ".join(l["say"] for l in s.get("lines", [])))
        used = set(re.findall(r'"(?:\w*[cC]ue|overlayUntil)": "([^"]+)"', json.dumps(s.get("props", {}))))
        if used - set(cues): problems.append(f"{s['id']}: cues not in its lines: {used - set(cues)}")
    allc = re.findall(r"\{([^}]*)\}", " ".join(l["say"] for s in S for l in s.get("lines", [])))
    dup = {c for c in allc if allc.count(c) > 1}
    if dup: problems.append(f"cue used twice: {dup}")
    keys = set(re.findall(r'"(?:clip|photo)": "([^"]+)"', json.dumps(S)))
    if keys - set(CLIPS) - set(PHOTOS): problems.append(f"no footage for {keys - set(CLIPS) - set(PHOTOS)}")
    return problems

if __name__ == "__main__":
    probs = check_words()
    for p in probs: print("WORDS:", p)
    if probs: sys.exit(1)
    json.dump(script, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
    print(len(S), "scenes; words match the brief")
