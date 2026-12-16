"""Builds projects/dubai-tax/script.json: script draft 2 (brief.md section 3), the storyboard, and the three Shorts.

  python projects/dubai-tax/make_script.py projects/dubai-tax/script.json

Words must match brief.md section 3 exactly; only caption splits (|) and cues ({name}) are added here.
New graphics for this video are in pipeline/video/src/storyboard/templates-f.tsx (payslip, receipt, stamps, owners,
deadline, nameplate). Shorts are written as their own mini-scripts with their own lines (owner, 9 December 2026).
"""
import json, sys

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

# The receipt that grows through the fees section (the video's signature graphic).
RECEIPT = [
    {"label": "Income tax", "value": "AED 0.00", "zero": True},
    {"label": "Tourism Dirham, 5-star room, per night", "value": "AED 20"},
    {"label": "Road toll (Salik), every gate", "value": "per trip"},
    {"label": "Housing fee, 5% of yearly rent", "value": "AED 5,000*"},
    {"label": "Work permit, 2 years", "value": "up to AED 3,450"},
    {"label": "Property registration", "value": "4% of price"},
]
SHORT_LABELS = ["Income tax", "Hotel night (5-star)", "Toll gate (Salik)", "Housing fee, 5% rent", "Work permit, 2 yrs", "Buying a home"]
def receipt(shown, cues, short=False, **kw):
    items = []
    for i, it in enumerate(RECEIPT[:shown + len(cues)]):
        x = dict(it)
        if short: x["label"] = SHORT_LABELS[i]  # Shorts are narrow: labels that fit without "…"
        if i >= shown:
            x["cue"] = cues[i - shown]
        items.append(x)
    p = {"header": "DUBAI", "sub": "Your stay, itemised", "items": items}
    p.update(kw)
    return p

# ---------------- Hook (music: el-du-hook) ----------------
sc("h-payslip", "payslip", sound="none", props={"kicker": "Income tax in Dubai", "salary": "AED 30,000", "taxFrom": 7500, "cue": "hzero",
        "stamp": "AED 0", "note": "Example monthly payslip. The UAE does not tax individuals' income"}, lines=[
    L("Dubai doesn't tax your salary. | {hzero}Not a single dirham.", "Dubai doesn't tax *your salary.* | Not a single dirham.")])
sc("h-spend", "photo", props={"kicker": "Dubai's spending plan, 2026", "title": "$27 billion", "titleCue": "h27",
        "shots": [C("szr"), C("metro", "h27")]}, lines=[
    L("Yet in twenty twenty-six, | its government plans to spend {h27}about twenty-seven billion dollars.", "Yet in *2026,* | its government plans to spend about *$27 billion.*")])
sc("h-oil", "grid", props={"kicker": "Dubai's budget, 2024 (estimate)", "value": 4, "color": "amber", "cue": "hoil", "fillDur": 0.8,
        "big": "4¢", "bigCue": "hoil", "text": "of every dollar was expected to come from oil", "source": "Source: Dubai budget law, Law No. (20) of 2023"}, lines=[
    L("And no, it isn't oil money. | In Dubai's twenty twenty-four budget, | oil was expected to bring in {hoil}just four cents of every dollar.",
      "And no, it isn't *oil money.* | In Dubai's *2024* budget, | oil was expected to bring in just *4 cents* of every dollar.")])
sc("h-question", "question", tone="cream", props={"kicker": "No income tax. Hardly any oil.", "text": "So who's paying for it all?", "accent": "who's paying", "cue": "hask"}, lines=[
    L("{hask}So who's paying for it all?", "So *who's paying* for it all?", beat=1.2)])
sc("h-you", "photo", enter="fade", props={"title": "Maybe you", "titleCue": "hyou", "shots": [C("airport"), C("burj-al-arab", "hyou")]}, lines=[
    L("If you've ever had a holiday there, | {hyou}the answer might be you.", "If you've ever had a holiday there, | the answer might be *you.*")])
sc("ident", "ident", major=True, sound="sting", hold=3.0, enter="cut", props={"name": "MONEY STORIES FOREVER", "tagline": "How money really works"})
sc("title", "title", major=True, sound="reveal", hold=2.0, props={"lines": ["No income tax.", "Who's paying?"], "accent": 1})

# ---------------- Setup ----------------
sc("s-bins", "clip", enter="fade", props={"clip": "bins", "move": "in"}, lines=[
    L("Think about it. | If your local council stopped collecting tax tomorrow, | the bins would be piling up by Friday.",
      "Think about it. | If your local council stopped collecting tax tomorrow, | the bins would be piling up *by Friday.*")])
sc("s-city", "photo", props={"kicker": "Dubai, 2026", "title": "Nearly 5 million people", "titleCue": "s5m",
        "shots": [C("szr-2"), C("metro", "smetro", start=10), C("marina-night", "s5m"), C("downtown", "sfree")]}, lines=[
    L("Dubai has roads, {smetro}metro lines, police and parks to pay for, | for a city of {s5m}nearly five million people.",
      "Dubai has roads, metro lines, police and parks to pay for, | for a city of *nearly 5 million people.*"),
    L("{sfree}And nothing that size runs for free.", "And nothing that size *runs for free.*")])

# ---------------- The oil myth ----------------
sc("o-map", "map", props={"kicker": "Seven emirates, one country", "center": [54.4, 24.3], "span": 7.2,
        "countries": [{"name": "United Arab Emirates", "color": "blue", "label": "UAE", "labelAt": [55.6, 23.4]}],
        "points": [{"lon": 55.27, "lat": 25.2, "label": "Dubai", "cue": "o7"},
                   {"lon": 54.37, "lat": 24.45, "label": "Abu Dhabi", "cue": "oad", "side": "left"},
                   {"lon": 53.2, "lat": 23.6, "kind": "oil", "cue": "o90"}, {"lon": 52.4, "lat": 24.2, "kind": "oil", "cue": "o90", "delay": 0.2},
                   {"lon": 53.9, "lat": 23.2, "kind": "oil", "cue": "o90", "delay": 0.4}, {"lon": 53.0, "lat": 24.9, "kind": "oil", "cue": "o90", "delay": 0.6},
                   {"lon": 54.9, "lat": 25.5, "kind": "oil", "cue": "o90", "delay": 1.0}],
        "source": "Abu Dhabi holds 92 to 96% of the UAE's oil (estimates vary). Oil drops are illustrative"}, lines=[
    L("So let's clear up the oil first.", "So let's clear up *the oil* first."),
    L("Dubai is one of {o7}seven emirates, | which together make up the United Arab Emirates.", "Dubai is one of *seven emirates,* | which together make up the United Arab Emirates."),
    L("And almost all of the country's oil sits under a different emirate, | Dubai's neighbour {oad}Abu Dhabi, | which has {o90}well over nine tenths of it.",
      "And almost all of the country's oil sits under a different emirate, | Dubai's neighbour *Abu Dhabi,* | which has *well over nine tenths* of it.")])
sc("o-1966", "drill", props={"cue": "o1966", "label": "1966", "text": "Fateh field, offshore Dubai", "sea": "Arabian Gulf", "startDepth": 0.15}, lines=[
    L("Dubai did strike oil of its own, | offshore, in {o1966}nineteen sixty-six.", "Dubai did strike oil of its own, | offshore, in *1966.*"),
    L("But its share was small, | and today oil brings in only a sliver of the government's money.", "But its share was *small,* | and today oil brings in only a *sliver* of the government's money.")])
sc("o-clever", "photo", enter="fade", props={"shots": [C("skyline-dusk"), C("fountain", "oclever")]}, lines=[
    L("So Dubai needed another way to pay the bills.", "So Dubai needed *another way* to pay the bills."),
    L("{oclever}And it found a clever one.", "And it found a *clever one.*")])

# ---------------- The first answer: the budget ----------------
sc("b-law", "photo", props={"kicker": "Dubai's budget law", "title": "Where the money comes from", "titleCue": "blaw",
        "shots": [C("downtown-aerial"), C("traffic", "b2024")]}, lines=[
    L("It's all written down in Dubai's own {blaw}budget law.", "It's all written down in Dubai's own *budget law.*"),
    L("{b2024}Here's where the government expected its money to come from | in twenty twenty-four.", "Here's where the government expected its money to come from | in *2024.*")])
BUDGET = [
    {"value": 4, "color": "mutedDark", "label": "Oil", "cue": "b4"},
    {"value": 8, "color": "blue", "label": "Customs duties", "cue": "b8"},
    {"value": 14, "color": "red", "label": "Taxes on spending and profits", "cue": "b14"},
    {"value": 17, "color": "green", "label": "Businesses the government owns", "cue": "b17"},
    {"value": 56, "color": "yellow", "label": "Fees and fines", "cue": "b56", "dur": 1.8},
]
sc("b-grid", "groupgrid", props={"kicker": "Dubai's budget, 2024: every square is 1%", "groups": BUDGET,
        "source": "Budget estimate. Source: Dubai Law No. (20) of 2023, Schedule 2. The last 1% is a tax on foreign banks"}, lines=[
    L("{b4}Oil was just four percent.", "Oil was just *4%.*"),
    L("{b8}Customs duties on goods coming into the country made up eight.", "Customs duties on goods coming into the country made up *8.*"),
    L("{b14}Taxes on spending and on company profits made up fourteen.", "Taxes on spending and on company profits made up *14.*"),
    L("{b17}The profits of businesses the government owns brought in seventeen.", "The profits of businesses the government owns brought in *17.*"),
    L("And the biggest slice, by a mile, | was {b56}fees and fines.", "And the biggest slice, by a mile, | was *fees and fines.*"),
    L("Fifty-six percent. | More than half of everything.", "*56%.* | More than half of *everything.*")])
sc("b-first", "payslip", sound="none", props={"kicker": "The first part of the answer", "salary": "AED 30,000", "taxFrom": 7500, "fast": True, "cue": "bearn",
        "stamp": "AED 0"}, lines=[
    L("So that's the first part of the answer.", "So that's the *first part* of the answer."),
    L("Dubai doesn't tax {bearn}what you earn.", "Dubai doesn't tax *what you earn.*")])
sc("b-answer", "answer", major=True, sound="reveal", props={"kicker": "The first part of the answer", "text": "A fee for almost everything", "sub": "No tax on what you earn", "cue": "bfee"}, lines=[
    L("Instead, it charges you {bfee}a fee for almost everything you do.", "Instead, it charges you *a fee* for almost everything you do.")])

# ---------------- The fees, as you'd meet them ----------------
sc("f-hotel", "photo", enter="fade", props={"kicker": "The Tourism Dirham", "title": "A charge on every hotel night", "titleCue": "fdirham",
        "shots": [C("airport", start=6), C("burj-al-arab", "fnight"), C("pool", "fdirham")]}, lines=[
    L("Say you fly in for a week's holiday.", "Say you fly in for a *week's holiday.*"),
    L("{fnight}Every night in a five-star hotel | adds a little charge to your bill, | called the {fdirham}Tourism Dirham.", "Every night in a five-star hotel | adds a little charge to your bill, | called the *Tourism Dirham.*")])
sc("f-r1", "receipt", tone="cream", props=receipt(1, ["f20"], note="AED 20 ≈ $5.45. Five-star rate; 7 to 20 by hotel category"), lines=[
    L("It's {f20}twenty dirhams a room, | about five and a half dollars.", "It's *20 dirhams* a room, | about *$5.50.*"),
    L("On its own, you'd hardly notice.", "On its own, you'd *hardly notice.*")])
sc("f-visitors", "number", props={"label": "Overnight visitors to Dubai, 2025", "value": 19.59, "decimals": 2, "unit": "million", "cue": "fvis",
        "caption": "Every one of their hotel nights carries the charge", "source": "Source: Dubai Department of Economy and Tourism"}, lines=[
    L("But in twenty twenty-five, | {fvis}nearly twenty million visitors stayed overnight in Dubai.", "But in *2025,* | nearly *20 million visitors* stayed overnight in Dubai."),
    L("All those little charges, on all those nights, | add up fast.", "All those little charges, on all those nights, | add up *fast.*")])
sc("f-toll", "photo", enter="fade", props={"kicker": "Salik", "title": "Dubai's toll gates", "titleCue": "fgate",
        "shots": [C("szr"), C("traffic-2", "fbooth", start=4), C("szr", "fquiet", start=22)]}, lines=[
    L("Hire a car, | and sooner or later you'll drive under a {fgate}toll gate.", "Hire a car, | and sooner or later you'll drive under a *toll gate.*"),
    L("{fbooth}There's no booth and no barrier.", "There's no booth and *no barrier.*"),
    L("{fquiet}The gate just quietly charges you as you drive under it.", "The gate just *quietly charges you* as you drive under it.")])
sc("f-salik", "split", props={"kicker": "Salik, the toll company",
        "left": {"label": "Took in, 2025", "value": 840, "prefix": "$", "unit": "million", "caption": "AED 3.1 billion", "cue": "fsalik", "color": "green"},
        "right": {"label": "Sold on the stock market, 2022", "text": "A quarter", "caption": "the government kept three quarters", "cue": "fquarter", "color": "yellow"},
        "source": "Sources: Salik results, 2025; Dubai Media Office, 2022"}, lines=[
    L("The company that runs the gates, {fsalik}Salik, | took in about eight hundred and forty million dollars in twenty twenty-five.", "The company that runs the gates, *Salik,* | took in about *$840 million* in *2025.*"),
    L("In twenty twenty-two the government sold {fquarter}a quarter of Salik on the stock market, | and it kept the other three quarters.", "In *2022* the government sold *a quarter* of Salik on the stock market, | and it kept the other *three quarters.*")])
sc("f-rent", "photo", enter="fade", props={"kicker": "The housing fee", "title": "5% of your yearly rent", "titleCue": "f5",
        "shots": [C("marina-sunset", start=12), C("villa", "fbill")]}, lines=[
    L("Stay longer and rent a flat, | and the city takes {f5}five percent of your yearly rent as a housing fee.", "Stay longer and rent a flat, | and the city takes *5% of your yearly rent* as a housing fee."),
    L("{fbill}It's added to your electricity and water bill, every month.", "It's added to your *electricity and water bill,* every month.")])
sc("f-r2", "receipt", tone="cream", props=receipt(3, ["f1360"], note="*On a flat at AED 100,000 a year: AED 5,000 ≈ $1,360"), lines=[
    L("On a flat costing a hundred thousand dirhams a year, | that's about {f1360}thirteen hundred and sixty dollars.", "On a flat costing *100,000 dirhams* a year, | that's about *$1,360.*"),
    L("It's council tax, really, {ffancy}in fancy dress.", "It's council tax, really, *in fancy dress.*")])
sc("f-work", "photo", enter="fade", props={"kicker": "Work permits", "title": "Up to $940 for 2 years", "titleCue": "f940",
        "shots": [C("workers"), C("office", "f940")]}, lines=[
    L("Take a job there, | and your employer has to pay for your work permit.", "Take a job there, | and your employer has to pay for your *work permit.*"),
    L("That can cost {f940}up to about nine hundred and forty dollars for two years.", "That can cost up to about *$940* for *two years.*")])
sc("f-emirati", "grid", props={"kicker": "Dubai's residents", "value": 7, "color": "green", "cue": "femirati", "fillDur": 1.0,
        "big": "Under 10%", "bigCue": "femirati", "text": "are Emirati citizens. Everyone else needs a work permit to work",
        "source": "Estimates of the Emirati share run from about 6% to 8%. Grid illustrative at 7%"}, lines=[
    L("And in Dubai, that covers almost everyone, | because {femirati}fewer than one in ten of the people living there | are Emirati citizens.",
      "And in Dubai, that covers *almost everyone,* | because *fewer than 1 in 10* of the people living there | are Emirati citizens.")])
sc("f-property", "photo", enter="fade", props={"kicker": "Property registration fee", "title": "4% of the price", "titleCue": "f4",
        "shots": [C("palm"), C("downtown-aerial-2", "f4")]}, lines=[
    L("And if you buy a home, | the Land Department takes {f4}four percent of the price as a registration fee.", "And if you buy a home, | the Land Department takes *4% of the price* as a registration fee.")])
sc("f-185", "number", props={"label": "Property sold in Dubai, 2025", "value": 185, "prefix": "$", "unit": "billion", "cue": "f185",
        "caption": "AED 680 billion. When the market booms, so do the fees", "source": "Source: Dubai Land Department, annual data review 2025"}, lines=[
    L("In twenty twenty-five, | around {f185}a hundred and eighty-five billion dollars' worth of property | was sold in Dubai.", "In *2025,* | around *$185 billion* worth of property | was sold in Dubai."),
    L("So whenever the property market booms, | the government's takings boom with it.", "So whenever the property market booms, | the government's takings *boom with it.*")])
sc("f-r3", "receipt", tone="cream", props=receipt(6, [], pullCue="fsmall", note="Fees from the fact sheet: hotel, tolls, housing, work permits, property"), lines=[
    L("Add it all up, | and Dubai has swapped one big tax you'd notice | for {fsmall}lots of small charges you might not.", "Add it all up, | and Dubai has swapped *one big tax* you'd notice | for *lots of small charges* you might not."),
    L("The money still comes out of people's pockets.", "The money still comes out of *people's pockets.*"),
    L("It just comes out a little at a time, | and some of it comes from people {fpassing}who are only passing through.", "It just comes out *a little at a time,* | and some of it comes from people who are only *passing through.*")])

sc("subscribe", "subscribe", sound="pop", props={"line": "Finding this useful?", "sub": "Subscribing really helps the channel grow.", "cue": "sub"}, lines=[
    L("If you're finding this useful, | {sub}subscribing really helps a channel like this one grow.", "If you're finding this useful, | subscribing really helps a channel like this one grow."),
    L("Right, back to Dubai.", "Right, back to Dubai.")])

# ---------------- Taxes creep in ----------------
sc("t-stamps", "stamps", enter="fade", sound="none", props={"sign": "TAX-FREE", "peelCue": "tpeel", "stamps": [
        {"big": "VAT 5%", "year": "2018", "text": "on most things you buy", "cue": "tvat"},
        {"big": "Company tax 9%", "year": "2023", "text": "on profits over about $100,000", "cue": "tcorp"},
        {"big": "15% minimum", "year": "2025", "text": "for the biggest international groups", "cue": "tmin"}],
        "source": "UAE-wide taxes. Sources: UAE government (u.ae), Ministry of Finance"}, lines=[
    L("But Dubai's {tpeel}tax-free sticker is starting to peel.", "But Dubai's *tax-free sticker* is starting to peel."),
    L("On the first of January {tvat}twenty eighteen, | the UAE brought in VAT, | a five percent tax on most things you buy.", "On the first of January *2018,* | the UAE brought in *VAT,* | a *5% tax* on most things you buy."),
    L("In June {tcorp}twenty twenty-three, | a nine percent tax on company profits came in, | on anything over about a hundred thousand dollars a year.", "In June *2023,* | a *9% tax* on company profits came in, | on anything over about *$100,000* a year."),
    L("And from {tmin}twenty twenty-five, | the very biggest international companies | have to pay at least fifteen percent.", "And from *2025,* | the very biggest international companies | have to pay at least *15%.*")])
sc("t-share", "groupgrid", props={"kicker": "Dubai's budget, 2024: every square is 1%", "groups": [
        {"value": 14, "color": "red", "label": "Taxes on spending and profits", "big": "1/7", "cue": "tseventh"}],
        "source": "Budget estimate. Source: Dubai Law No. (20) of 2023"}, lines=[
    L("Dubai gets a share of that money.", "Dubai gets *a share* of that money."),
    L("In twenty twenty-four, those taxes were already expected | to make up {tseventh}about a seventh of its budget.", "In *2024,* those taxes were already expected | to make up about *a seventh* of its budget.")])
sc("t-wages", "photo", enter="fade", props={"shots": [C("office-2"), C("mall", "tspend")]}, lines=[
    L("So your wages are still untouched.", "So your wages are still *untouched.*"),
    L("{tspend}But what you spend, | and what businesses earn, | are fair game.", "But what you spend, | and what businesses earn, | are *fair game.*")])

# ---------------- The second answer: the businesses Dubai owns ----------------
sc("e-plane", "photo", props={"kicker": "Emirates, Dubai's airline", "title": "Tax on profits: 9% → 15%", "titleCue": "e15",
        "shots": [C("takeoff"), C("jet", "e15")]}, lines=[
    L("Even Dubai's own airline pays.", "Even Dubai's own *airline* pays."),
    L("Emirates now pays {e15}fifteen percent tax on its profits, | up from nine.", "Emirates now pays *15% tax* on its profits, | up from *9.*")])
OWN1 = [{"id": "gov", "label": "Government of Dubai"},
        {"id": "icd", "label": "Investment Corporation of Dubai", "sub": "the government's investment company", "parent": "gov", "cue": "eicd"},
        {"id": "ek", "label": "Emirates Group", "sub": "airline", "parent": "icd", "cue": "eicd", "delay": 0.8}]
sc("e-owners", "owners", tone="cream", props={"kicker": "What Dubai's government owns", "nodes": OWN1, "source": "Our own name cards, not company logos"}, lines=[
    L("And that's a clue to the second part of the answer.", "And that's a clue to the *second part* of the answer."),
    L("Dubai's government doesn't just run the city.", "Dubai's government doesn't just *run the city.*"),
    L("It owns businesses too, | starting with that airline.", "It *owns businesses* too, | starting with that airline."),
    L("Emirates belongs to the {eicd}Investment Corporation of Dubai, | the government's own investment company.", "Emirates belongs to the *Investment Corporation of Dubai,* | the government's own investment company.")])
sc("e-profit", "split", props={"kicker": "Emirates Group, year to March 2026",
        "left": {"label": "Record profit before tax", "value": 6.6, "decimals": 1, "prefix": "$", "unit": "billion", "caption": "AED 24.4 billion", "cue": "e66", "color": "green"},
        "right": {"label": "Dividend to its owner", "value": 1.0, "decimals": 1, "prefix": "$", "unit": "billion", "caption": "a share of the profits, paid to the government's investment company", "cue": "ediv", "color": "yellow"},
        "source": "Source: Emirates Group annual results, May 2026"}, lines=[
    L("In the year to March twenty twenty-six, | the Emirates Group made a record profit | of {e66}six point six billion dollars before tax.", "In the year to March *2026,* | the Emirates Group made a *record profit* | of *$6.6 billion* before tax."),
    L("Out of that, it paid its owner a share of the profits, | called {ediv}a dividend, | of about a billion dollars.", "Out of that, it paid its owner a share of the profits, | called a *dividend,* | of about *$1 billion.*")])
sc("e-salik", "clip", enter="fade", props={"clip": "traffic-2", "start": 9, "move": "in", "kicker": "Salik, the toll company", "title": "And plenty more", "titleCue": "emore"}, lines=[
    L("Then there's the toll company, Salik, | {emore}and plenty more.", "Then there's the toll company, *Salik,* | and plenty more.")])
sc("e-sixth", "groupgrid", props={"kicker": "Dubai's budget, 2024: every square is 1%", "groups": [
        {"value": 17, "color": "green", "label": "Businesses and investments the government owns", "big": "1/6", "cue": "esixth"}],
        "source": "Budget estimate. Source: Dubai Law No. (20) of 2023"}, lines=[
    L("Altogether, the government's businesses and investments | were expected to bring in {esixth}about a sixth of its budget | in twenty twenty-four.", "Altogether, the government's businesses and investments | were expected to bring in about *a sixth* of its budget | in *2024.*")])
sc("e-great", "photo", enter="fade", props={"shots": [C("skyline-dusk", start=6), C("cranes", "e2009", old=True)]}, lines=[
    L("Owning companies is a great way to pay for a city, | as long as the companies keep making money.", "Owning companies is a great way to pay for a city, | as long as the companies *keep making money.*"),
    L("But in {e2009}two thousand and nine, | some of them couldn't pay their debts.", "But in *2009,* | some of them *couldn't pay their debts.*")])

# ---------------- Feature stretch: 2009 (music: el-du-2009) ----------------
sc("n-boom", "photo", props={"kicker": "Dubai, the 2000s", "title": "Built at astonishing speed", "titleCue": "nspeed",
        "shots": [C("cranes-2"), C("cranes", "nborrow", start=8)]}, lines=[
    L("Through the two thousands, | {nspeed}Dubai built at astonishing speed.", "Through the *2000s,* | Dubai built at *astonishing speed.*"),
    L("Its state companies {nborrow}borrowed heavily to do it.", "Its state companies *borrowed heavily* to do it.")])
OWN2 = [{"id": "gov", "label": "Government of Dubai"},
        {"id": "dw", "label": "Dubai World", "sub": "state-owned company", "parent": "gov", "cue": "ndw"},
        {"id": "nak", "label": "Nakheel", "sub": "property developer", "parent": "dw", "cue": "nnak"},
        {"id": "palm", "label": "The Palm Jumeirah", "sub": "man-made island", "parent": "nak", "cue": "npalm", "color": "yellow"}]
sc("n-owners", "owners", props={"kicker": "Who owned what, 2009", "nodes": OWN2, "source": "Our own name cards, not company logos"}, lines=[
    L("One of them was {ndw}Dubai World, | a company owned by the government.", "One of them was *Dubai World,* | a company owned by the government."),
    L("And Dubai World owned {nnak}Nakheel, | the developer behind the {npalm}Palm Jumeirah, | the man-made island shaped like a palm tree.", "And Dubai World owned *Nakheel,* | the developer behind the *Palm Jumeirah,* | the man-made island shaped like a palm tree.")])
sc("n-pause", "deadline", props={"kicker": "November 2009", "date": {"day": "25", "month": "NOV", "year": "2009"},
        "cards": [{"big": "6-month pause", "text": "asked for on its debts", "cue": "npause", "color": "yellow"},
                  {"big": "▼ 3%+", "text": "Europe's main stock markets, the next day", "cue": "nmarkets", "color": "red"},
                  {"big": "$26 billion", "text": "the debt it wanted to put off", "cue": "n26", "color": "red"}],
        "source": "Sources: NBC News, Irish Times, Business Standard (Nov–Dec 2009)"}, lines=[
    L("In November two thousand and nine, | Dubai World asked the banks and investors it owed | for {npause}a six-month pause on paying its debts.", "In November *2009,* | Dubai World asked the banks and investors it owed | for a *six-month pause* on paying its debts."),
    L("It came as a shock.", "It came as a *shock.*"),
    L("The next day, {nmarkets}Europe's main stock markets | fell by more than three percent.", "The next day, Europe's main stock markets | fell by more than *3%.*"),
    L("Within days, the company put the figure | at {n26}about twenty-six billion dollars.", "Within days, the company put the figure | at about *$26 billion.*")])
sc("n-palm", "clip", enter="fade", props={"clip": "palm", "start": 8, "move": "in", "kicker": "Nakheel's bill", "title": "$3.5 billion, due 14 December", "titleCue": "nbill"}, lines=[
    L("But one bill mattered more than the rest.", "But *one bill* mattered more than the rest."),
    L("Nakheel owed investors {nbill}about three and a half billion dollars, | borrowed through an Islamic bond, | a kind of loan that follows Islamic rules.", "Nakheel owed investors about *$3.5 billion,* | borrowed through an *Islamic bond,* | a kind of loan that follows Islamic rules.")])
sc("n-bill", "deadline", tone="cream", props={"kicker": "The bill everyone watched", "countdown": {"from": 14, "to": 0, "cue": "n14", "dur": 4.0, "label": "days to go"},
        "date": {"day": "14", "month": "DEC", "year": "2009"},
        "bill": {"title": "Nakheel Islamic bond", "amount": "$3.52 billion", "due": "Due 14 December 2009"}}, lines=[
    L("It was due on {n14}the fourteenth of December, | and markets around the world were watching the clock.", "It was due on the *14th of December,* | and markets around the world were *watching the clock.*")])
sc("n-ad", "clip", enter="fade", props={"clip": "abu-dhabi", "move": "in", "kicker": "14 December 2009", "title": "Help from next door", "titleCue": "nnext"}, lines=[
    L("On the day it fell due, | help came from {nnext}next door.", "On the day it fell due, | help came from *next door.*")])
sc("n-paid", "deadline", props={"kicker": "14 December 2009", "date": {"day": "14", "month": "DEC", "year": "2009"},
        "bill": {"title": "Nakheel Islamic bond", "amount": "$3.52 billion", "due": "Due 14 December 2009"},
        "paid": {"cue": "n41", "text": "PAID", "by": "$4.1 billion of it from Abu Dhabi"},
        "cards": [{"big": "$10 billion", "text": "from Abu Dhabi", "cue": "nad", "color": "green"},
                  {"big": "+ $10 billion", "text": "of Dubai's bonds, bought earlier in 2009 by the UAE central bank", "cue": "ncb", "color": "blue"}],
        "source": "Sources: AP (CBS News), The National, Central Banking"}, lines=[
    L("{nad}Abu Dhabi handed over ten billion dollars, | and {n41}four point one billion of it went straight | to paying off Nakheel's bond.", "*Abu Dhabi* handed over *$10 billion,* | and *$4.1 billion* of it went straight | to paying off Nakheel's bond."),
    L("That was on top of {ncb}ten billion dollars of Dubai's bonds | that the UAE's central bank, | the bank in charge of the country's money, | had already bought earlier that year.", "That was on top of *$10 billion* of Dubai's bonds | that the UAE's *central bank,* | the bank in charge of the country's money, | had already bought earlier that year.")])
sc("n-burj", "photo", enter="fade", props={"kicker": "4 January 2010", "title": "The tallest building in the world", "titleCue": "ntallest",
        "shots": [C("burj"), C("burj-2", "nbd")]}, lines=[
    L("Three weeks later, | Dubai opened {ntallest}the tallest building in the world.", "Three weeks later, | Dubai opened *the tallest building in the world.*"),
    L("It had been built as {nbd}Burj Dubai.", "It had been built as *Burj Dubai.*")])
sc("n-name", "nameplate", major=True, sound="reveal", props={"from": "BURJ DUBAI", "to": "BURJ KHALIFA", "cue": "nkh",
        "card": {"name": "Sheikh Khalifa bin Zayed Al Nahyan", "role": "Ruler of Abu Dhabi, President of the UAE", "cue": "nsheikh"},
        "kicker": "Renamed at the opening ceremony, 4 January 2010"}, lines=[
    L("But at the opening ceremony, | it was given a new name. [beat] | {nkh}Burj Khalifa, | after {nsheikh}Sheikh Khalifa, | the ruler of Abu Dhabi.",
      "But at the opening ceremony, | it was given *a new name.* | *Burj Khalifa,* | after Sheikh Khalifa, | the ruler of *Abu Dhabi.*")])
sc("n-said", "photo", props={"shots": [C("burj-dusk"), C("fireworks", "nwho", start=6)]}, lines=[
    L("Officially, nobody said what Abu Dhabi got in return.", "Officially, *nobody said* what Abu Dhabi got in return."),
    L("But the new name on the world's tallest building | said a lot about {nwho}who had paid.", "But the new name on the world's tallest building | said a lot about *who had paid.*")])
sc("n-2014", "split", props={"kicker": "2014: Abu Dhabi and the UAE central bank",
        "left": {"label": "$20 billion of support", "text": "5 more years", "caption": "to pay it back", "cue": "n2014", "color": "green"},
        "right": {"label": "Interest", "text": "4% → 1%", "caption": "cut to a quarter", "cue": "n1", "color": "yellow"},
        "source": "Sources: Reuters, Bloomberg (March 2014)"}, lines=[
    L("And the help didn't stop there.", "And the help *didn't stop there.*"),
    L("In {n2014}twenty fourteen, Abu Dhabi and the central bank | gave Dubai five more years to repay twenty billion dollars, | and cut the interest {n1}from four percent to one.", "In *2014,* Abu Dhabi and the central bank | gave Dubai *five more years* to repay *$20 billion,* | and cut the interest from *4% to 1%.*")])
sc("n-relative", "photo", enter="fade", props={"shots": [C("family"), C("family-2", "nnobody")]}, lines=[
    L("If you've ever been bailed out by a relative, | you'll know how that goes.", "If you've ever been bailed out by a relative, | you'll know how that goes."),
    L("{nnobody}Nobody mentions the money.", "Nobody mentions the money."),
    L("But nobody quite forgets it either.", "But nobody quite *forgets it* either.")])

# ---------------- The answer and the takeaway (music: el-du-ending) ----------------
sc("a-answer", "icons", major=True, sound="reveal", props={"title": "Who pays for Dubai", "items": [
        {"icon": "draw:people", "label": "The people who use it", "text": "hotels, roads, rent, homes, workers", "cue": "a1"},
        {"icon": "airplane", "label": "Its own companies", "text": "from the airline to the toll gates", "cue": "a2"},
        {"icon": "receipt", "label": "Taxes", "text": "on spending and profits", "cue": "a3"},
        {"icon": "draw:bank", "label": "Abu Dhabi", "text": "once, in 2009", "cue": "a4"}]}, lines=[
    L("So Dubai's money comes from {a1}the people who use it.", "So Dubai's money comes from *the people who use it.*"),
    L("You pay if you stay in its hotels, drive its roads, | rent its flats, buy its homes | or hire its workers.", "You pay if you stay in its hotels, drive its roads, | rent its flats, buy its homes | or hire its workers."),
    L("Its own companies pay too, | from {a2}the airline to the toll gates.", "Its own companies pay too, | from the airline to the toll gates."),
    L("More and more, {a3}ordinary taxes on spending and profits chip in.", "More and more, ordinary taxes on spending and profits *chip in.*"),
    L("And once, when the bills all came due together, | {a4}its richer neighbour paid.", "And once, when the bills all came due together, | its *richer neighbour* paid.")])
sc("a-hotel", "photo", enter="fade", props={"shots": [C("pool"), C("burj-al-arab", "anight")]}, lines=[
    L("So if you've ever stayed in a Dubai hotel, | you've helped pay for it, | {anight}one night at a time.", "So if you've ever stayed in a Dubai hotel, | *you've helped pay for it,* | one night at a time.")])
sc("a-surplus", "split", props={"kicker": "Dubai's budget, 2026",
        "left": {"label": "Expects to collect", "value": 107.7, "decimals": 1, "prefix": "AED ", "unit": "billion", "caption": "about $29 billion", "cue": "acollect", "color": "green"},
        "right": {"label": "Plans to spend", "value": 99.5, "decimals": 1, "prefix": "AED ", "unit": "billion", "caption": "about $27 billion", "cue": "aspend", "color": "muted"},
        "source": "Source: Dubai Law No. (15) of 2025"}, lines=[
    L("For now, the arrangement works.", "For now, the arrangement *works.*"),
    L("In twenty twenty-six, Dubai's government expects to collect {acollect}more than it {aspend}spends, | without taking a penny from anyone's wages.", "In *2026,* Dubai's government expects to collect *more than it spends,* | without taking a penny from anyone's wages.")])
sc("a-lesson", "photo", enter="fade", props={"shots": [C("calculator"), C("phone", "aoffer"), C("contract", "aevery"), C("skyline-night", "aalways")]}, lines=[
    L("There's a lesson in that for your own money.", "There's a lesson in that for *your own money.*"),
    L("A zero on one line doesn't mean you're paying nothing.", "A zero on one line doesn't mean you're *paying nothing.*"),
    L("{aoffer}When you compare a job offer abroad, a new flat or a phone contract, | add up {aevery}every fee, | not just the headline number.", "When you compare a job offer abroad, a new flat or a phone contract, | add up *every fee,* | not just the headline number."),
    L("{aalways}Someone is always paying.", "Someone is *always paying.*"),
    L("It's worth knowing when it's you.", "It's worth knowing when it's *you.*")])
sc("end", "end", props={"kicker": "Money Stories Forever", "title": "Subscribe to keep up with the latest money stories", "thanks": "Thanks for watching", "titleCue": "esub"}, lines=[
    L("Thanks for watching.", "Thanks for watching.", beat=0.9),
    L("{esub}Subscribe to keep up with the latest money stories.", "Subscribe to keep up with the latest money stories.")])

# ---------------- Footage (Pixabay ids, picked from searches on 9 December 2026) ----------------
CLIPS = {
    "szr": 48504, "szr-2": 48504, "metro": 203953, "airport": 51857, "burj-al-arab": 339596, "bins": 47516,
    "marina-night": 203951, "downtown": 26114, "skyline-dusk": 264535, "fountain": 163160, "downtown-aerial": 108522,
    "downtown-aerial-2": 108523, "traffic": 108530, "traffic-2": 108529, "pool": 25905, "marina-sunset": 203951,
    "villa": 143861, "workers": 67460, "office": 27091, "office-2": 6395, "palm": 39760, "mall": 12876, "takeoff": 176930,
    "jet": 3473, "cranes": 3992, "cranes-2": 206315, "abu-dhabi": 47052, "burj": 265261, "burj-2": 203952, "burj-dusk": 31956,
    "fireworks": 46950, "family": 172686, "family-2": 172667, "calculator": 3928, "phone": 202987, "contract": 198890,
    "skyline-night": 203951,
    # tall (9:16) clips for the Shorts
    "v-night-roads": 303794, "v-downtown": 299162, "v-towers": 210358, "v-burj": 296958, "v-sea": 205449, "v-towers-2": 209890,
}

# ---------------- Shorts: each its own mini-script (owner, 9 December 2026) ----------------
# A Short is no longer a cut of the long video's scenes. Each has its own words, written for Shorts (30 to 50 s),
# its own voiceover, and scenes built for 9:16 that change every one to three seconds. Graphics are reused where they fit.
def T(id, template, lines, props=None, tone="navy", **kw):
    d = {"id": id, "template": template, "tone": tone, "lines": lines}
    if props is not None: d["props"] = props
    d.update(kw)
    return d
V = lambda k, **kw: dict({"clip": k, "move": "in"}, **kw)

SHORT = lambda about, music, hook, scenes, ending=False: {"format": "tall", "about": about, "leadIn": 0.05, "tail": 1.6 if ending else 0.05, "loop": not ending,
    "pauses": {"line": 0.22, "scene": 0.3, "beat": 0.9},
    "music": {"track": music, "underVoice": 19, "then": None, "parts": None, "rests": []}, "hook": hook, "scenes": scenes}

CUTS = {
    "short-burj": SHORT("Short 1, the tower that changed its name: its own script (owner, 9 December 2026). Hook: the world's tallest building had a different name until the day it opened. Payoff: the new name, and why. Ends on a line that sends viewers to the full story.",
        "el-du-2009", {"text": "It was called Burj Dubai", "accent": "Burj Dubai", "until": 1.8}, [
        T("sb-open", "nameplate", [L("The world's tallest building | had a different name | until the day it opened.", "The world's *tallest building* | had a different name | until the day it opened.")],
          {"from": "BURJ DUBAI", "to": "BURJ DUBAI", "kicker": "Built as"}),
        T("sb-burj", "clip", [L("It was built as {sbd}Burj Dubai.", "It was built as *Burj Dubai.*")], {"clip": "v-burj", "move": "in", "title": "Burj Dubai", "titleCue": "sbd"}),
        T("sb-crash", "photo", [L("But in late two thousand and nine, | Dubai's state companies {sbdebt}couldn't pay their debts.", "But in late *2009,* | Dubai's state companies *couldn't pay their debts.*")],
          {"kicker": "Dubai, 2009", "shots": [V("cranes-2"), V("cranes", cue="sbdebt", old=True)]}),
        T("sb-pause", "deadline", [L("One of them, Dubai World, | asked for {sbpause}a six-month pause | on {sb26}about twenty-six billion dollars.", "One of them, *Dubai World,* | asked for a *six-month pause* | on about *$26 billion.*")],
          {"kicker": "November 2009", "date": {"day": "25", "month": "NOV", "year": "2009"},
           "cards": [{"big": "6-month pause", "text": "asked for on its debts", "cue": "sbpause", "color": "yellow"}, {"big": "$26 billion", "text": "of debt", "cue": "sb26", "color": "red"}]}),
        T("sb-palm", "clip", [L("And a three and a half billion dollar bill | from the company behind {sbpalm}the Palm | was due on the {sb14}fourteenth of December.", "And a *$3.5 billion* bill | from the company behind *the Palm* | was due on the *14th of December.*")],
          {"clip": "palm", "start": 4, "move": "in", "kicker": "Nakheel", "title": "Due 14 December", "titleCue": "sb14"}),
        T("sb-paid", "deadline", [L("On the day it fell due, | {sbad}Abu Dhabi, next door, | handed over {sb10}ten billion dollars.", "On the day it fell due, | *Abu Dhabi,* next door, | handed over *$10 billion.*")],
          {"kicker": "14 December 2009", "date": {"day": "14", "month": "DEC", "year": "2009"}, "bill": {"title": "Nakheel Islamic bond", "amount": "$3.52 billion", "due": "Due 14 December 2009"},
           "paid": {"cue": "sb10", "text": "PAID", "by": "with Abu Dhabi's money"}}, tone="cream"),
        T("sb-open2", "clip", [L("Three weeks later, | the tower {sbopen}opened, | with a new name.", "Three weeks later, | the tower *opened,* | with *a new name.*", beat=0.6)],
          {"clip": "v-downtown", "move": "in", "kicker": "4 January 2010", "title": "Opening day", "titleCue": "sbopen"}),
        T("sb-name", "nameplate", [L("{sbkh}Burj Khalifa, | after {sbsheikh}Sheikh Khalifa, | the ruler of Abu Dhabi.", "*Burj Khalifa,* | after Sheikh Khalifa, | the ruler of *Abu Dhabi.*")],
          {"from": "BURJ DUBAI", "to": "BURJ KHALIFA", "cue": "sbkh", "card": {"name": "Sheikh Khalifa bin Zayed Al Nahyan", "role": "Ruler of Abu Dhabi", "cue": "sbsheikh"}}, major=True, sound="reveal"),
        T("sb-end", "clip", [L("Officially, nobody said what Abu Dhabi got in return.", "Officially, *nobody said* what Abu Dhabi got in return."),
                             L("{sbname}But his name is now on the tallest building in the world.", "But his name is now on *the tallest building in the world.*")],
          {"clip": "v-burj", "start": 12, "move": "out", "title": "Burj Khalifa", "titleCue": "sbname"}),
    ], ending=True),
    "short-bill": SHORT("Short 2, Dubai's tax-free bill: its own script (owner, 9 December 2026). Hook: no income tax, so here's what it charges you instead. The receipt prints one fee at a time between quick clips. Payoff: you still pay, just not on your payslip. Loops back to 'Dubai has no income tax'.",
        "el-du-explain", {"text": "No income tax. But…", "accent": "But…", "until": 1.6}, [
        T("sl-zero", "payslip", [L("Dubai has no income tax.", "Dubai has *no income tax.*")],
          {"salary": "AED 30,000", "taxFrom": 7500, "cue": "slzero", "stamp": "AED 0", "fast": True}),
        T("sl-instead", "receipt", [L("{slinstead}So here's what it charges you instead.", "So here's what it charges you *instead.*")],
          receipt(1, [], sub="What you pay instead", short=True), tone="cream"),
        T("sl-hotel", "clip", [L("{slhotel}If you check into a five-star hotel, | every night adds twenty dirhams to your bill.", "If you check into a five-star hotel, | every night adds *20 dirhams* to your bill.")],
          {"clip": "v-sea", "move": "in", "title": "+ AED 20 a night", "titleCue": "slhotel"}),
        T("sl-toll", "clip", [L("If you drive under a {sltoll}toll gate, | you pay every time.", "If you drive under a *toll gate,* | you *pay every time.*")],
          {"clip": "v-night-roads", "move": "in", "title": "+ a toll at every gate", "titleCue": "sltoll"}),
        T("sl-rent", "receipt", [L("If you rent a flat, | {slrent}five percent of your yearly rent goes to the city, | added to your electricity bill.", "If you rent a flat, | *5% of your yearly rent* goes to the city, | added to your electricity bill.")],
          receipt(3, ["slrent"], sub="What you pay instead", short=True), tone="cream"),
        T("sl-job", "clip", [L("If you get a job, | your employer pays {sljob}up to about nine hundred and forty dollars | for your work permit.", "If you get a job, | your employer pays up to about *$940* | for your work permit.")],
          {"clip": "v-towers-2", "move": "in", "title": "+ up to $940 permit", "titleCue": "sljob"}),
        T("sl-home", "clip", [L("If you buy a home, | {slhome}four percent of the price | goes to the Land Department.", "If you buy a home, | *4% of the price* | goes to the Land Department.")],
          {"clip": "palm", "move": "in", "title": "+ 4% of the price", "titleCue": "slhome"}),
        T("sl-all", "receipt", [L("{slall}Once you add them all up, | fees and fines were expected to bring in | more than half of the government's money.", "Once you add them all up, | fees and fines were expected to bring in | *more than half* of the government's money.")],
          receipt(6, [], sub="2024 budget: 56% from fees and fines", pullCue="slall", short=True), tone="cream"),
        T("sl-pay", "payslip", [L("So you still pay. | {slpay}Just not on your payslip.", "So you *still pay.* | Just not on your *payslip.*")],
          {"salary": "AED 30,000", "taxFrom": 0, "cue": "slpay", "stamp": "AED 0", "fast": True}),
    ]),
    "short-oil": SHORT("Short 3, Dubai isn't rich because of oil: its own script (owner, 9 December 2026). Hook: the myth, stated as a fact. The map, the 1966 strike, then the budget counting up from 4% to 56%. Payoff: Dubai didn't strike it rich; it sends the bill.",
        "el-du-hook", {"text": "Only 4% oil", "accent": "4%", "until": 1.6}, [
        T("so-myth", "clip", [L("Dubai isn't rich because of oil.", "Dubai *isn't rich* because of oil.")], {"clip": "v-towers", "move": "in"}),
        T("so-map", "map", [L("Almost all of the UAE's oil | sits under {soad}Abu Dhabi, next door.", "Almost all of the UAE's oil | sits under *Abu Dhabi,* next door."),
                            L("{so90}That's well over nine tenths of it.", "That's *well over nine tenths* of it.")],
          {"center": [54.3, 24.3], "span": 5.2, "countries": [{"name": "United Arab Emirates", "color": "blue"}],
           "points": [{"lon": 55.27, "lat": 25.2, "label": "Dubai"}, {"lon": 54.37, "lat": 24.45, "label": "Abu Dhabi", "cue": "soad", "side": "left"},
                      {"lon": 53.2, "lat": 23.6, "kind": "oil", "cue": "so90"}, {"lon": 52.5, "lat": 24.1, "kind": "oil", "cue": "so90", "delay": 0.2},
                      {"lon": 53.9, "lat": 23.3, "kind": "oil", "cue": "so90", "delay": 0.4}],
           "source": "Estimates: 92 to 96%. Oil drops illustrative"}),
        T("so-1966", "drill", [L("Dubai did strike oil, | offshore, in {so66}nineteen sixty-six.", "Dubai did strike oil, | offshore, in *1966.*"),
                               L("But its share was small.", "But its share was *small.*")],
          {"cue": "so66", "label": "1966", "text": "Fateh field, offshore Dubai", "sea": "Arabian Gulf", "startDepth": 0.25}),
        T("so-4", "number", [L("In its twenty twenty-four budget, | oil was expected to bring in | {so4}just four percent of the government's money.", "In its *2024* budget, | oil was expected to bring in | just *4%* of the government's money.")],
          {"label": "Dubai's budget from oil, 2024", "value": 4, "suffix": "%", "cue": "so4", "caption": "Budget estimate. Source: Dubai Law No. (20) of 2023"}),
        T("so-rest", "groupgrid", [L("{so8}Customs brought in eight. | {so14}Taxes, fourteen. | {so17}The airline and other businesses the government owns, | seventeen.",
                                     "Customs brought in *8.* | Taxes, *14.* | The airline and other businesses the government owns, | *17.*"),
                                   L("And {so56}fees and fines? | Fifty-six percent.", "And fees and fines? | *56%.*")],
          {"kicker": "Dubai's budget, 2024", "groups": [dict(BUDGET[0], cue="so4b", dur=0.3), dict(BUDGET[1], cue="so8"), dict(BUDGET[2], cue="so14"), dict(BUDGET[3], cue="so17"), dict(BUDGET[4], cue="so56")]}),
        T("so-fees", "photo", [L("{sofees}That's money from hotel nights, toll gates, rent, permits and property.", "That's money from hotel nights, toll gates, rent, permits and property.")],
          {"shots": [V("v-sea"), V("v-night-roads", cue="sotoll"), V("v-downtown", cue="sorent")]}),
        T("so-end", "clip", [L("{soend}Dubai didn't strike it rich. | {sobill}It sends you the bill.", "Dubai didn't *strike it rich.* | It sends you *the bill.*")],
          {"clip": "v-burj", "move": "out", "title": "It sends you the bill", "titleCue": "sobill"}),
    ], ending=True),
}
# 'so-rest' has its oil group lit instantly at the start (cue so4b is never spoken, so it falls back to the scene start).
# 'so-fees' shot cues: sotoll and sorent are placed inside the line below.
CUTS["short-oil"]["scenes"][5]["lines"][0]["say"] = "{sofees}That's money from hotel nights, {sotoll}toll gates, {sorent}rent, permits and property."

script = {
    "id": "dubai-tax",
    "title": "Dubai Charges No Income Tax. So Who's Paying?",
    "channel": "MONEY STORIES FOREVER",
    "status": "Script draft 2 (9 December 2026), treated as approved by the owner for overnight production. Storyboard, footage and new graphics.",
    "voice": {"engine": "elevenlabs", "voice": "GrVxA7Ub86nJH91Viyiv", "model": "eleven_v4"},
    # Owner, 6 December: no music under the main story. Music only in the cold open, the subscribe moment,
    # one feature stretch (the 2009 crash to the renaming) and the ending, each piece made for its moment.
    "music": {"underVoice": 21, "parts": [
        {"at": "h-payslip", "track": "el-du-hook"},
        {"at": "ident", "track": None},
        {"at": "subscribe", "track": "el-du-explain", "level": -2},
        {"at": "t-stamps", "track": None},
        {"at": "n-pause", "track": "el-du-2009"},
        {"at": "n-said", "track": None},
        {"at": "a-answer", "track": "el-du-ending"}],
      "rests": [{"cue": "hask", "before": 0.3, "hold": 2}, {"cue": "nkh", "before": 0.4, "hold": 2}]},
    # A touch brisker between lines than the America video (0.38 s): the owner asked for a livelier feel (9 December).
    "pauses": {"line": 0.32, "scene": 0.7, "beat": 1.2},
    "leadIn": 0.5,
    "tail": 2.4,
    "photos": {},
    "clips": {k: {"pixabay": v} for k, v in CLIPS.items()},
    "notes": [
        "Storyboard for script draft 2 (brief.md section 3). Words match the brief; only caption splits and cues are added.",
        "New templates (templates-f.tsx): payslip, receipt, stamps, owners, deadline, nameplate.",
        "Footage: Pixabay only (no archive photos of 2009 or the Burj Khalifa opening; the opening is shown with the tower itself and a nameplate graphic). The fireworks clip is a later New Year show and is not labelled as the opening.",
    ],
    "scenes": S,
    "cuts": CUTS,
}
json.dump(script, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
print(len(S), "scenes")
