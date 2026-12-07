import json, sys

def L(say, show, **kw):
    d = {"say": say, "show": show}
    d.update(kw)
    return d

def ph(kind, label, note=None, **kw):
    p = {"kind": kind, "label": label}
    if note: p["note"] = note
    p.update(kw)
    return p

S = []
def sc(id, template, lines=None, props=None, tone="navy", **kw):
    d = {"id": id, "template": template, "tone": tone}
    d.update(kw)
    if props is not None: d["props"] = props
    if lines is not None: d["lines"] = lines
    S.append(d)

# ---------------- Hook ----------------
sc("h-clock", "placeholder", sound="none", props=ph("graphic", "NEW debtclock: digits race up to 40,000,000,000,000, settle on \"$40 trillion\"", kicker="The US national debt", title="$40 trillion", titleCue="h40"), lines=[
    L("America owes more than {h40}forty trillion dollars.", "America owes more than *$40 trillion.*")])
sc("h-double", "placeholder", props=ph("graphic", "CHART: the debt, 2017 to 2026, doubling from $20 trillion to $40 trillion", kicker="Doubled in under a decade"), lines=[
    L("{h20}Less than ten years ago, it was twenty trillion. | So in under a decade, {hdbl}it's doubled.", "Less than ten years ago, it was *$20 trillion.* | So in under a decade, it's *doubled.*")])
sc("h-years", "number", props={"label": "A deficit every year since 2002", "value": 25, "unit": "years in a row", "caption": "The government has spent more than it collected in tax", "cue": "h2002"}, lines=[
    L("And it isn't a one-off. | Every single year since {h2002}two thousand and two, | the government has spent more than it collected in tax.", "And it isn't a one-off. | Every single year since *2002,* | the government has spent *more than it collected* in tax.")])
sc("h-bank", "placeholder", enter="fade", props=ph("footage", "FOOTAGE: knocking on a front door / a bank refusing a loan"), lines=[
    L("Now, if you or I borrowed like that, | the bank would stop lending, | and before long the debt collectors would be knocking at the door.", "Now, if you or I borrowed like that, | the bank would *stop lending,* | and before long the debt collectors would be knocking at the door.")])
sc("h-ratings", "placeholder", props=ph("graphic", "NEW ratings (quick): three name cards S&P Global, Fitch Ratings, Moody's; AAA stamped down on each", kicker="Credit rating agencies", note="They grade how safe a borrower is"), lines=[
    L("But America has been {hdown}downgraded | by all three of the big credit rating agencies.", "But America has been *downgraded* | by all three of the big credit rating agencies.")])
sc("h-interest", "bars", props={"title": "What America spent in a year", "bars": [
        {"label": "Interest", "value": 1052, "display": "$1.05T", "highlight": True, "cue": "hint"},
        {"label": "Military", "value": 965, "display": "$965B", "cue": "hmil"}],
        "note": "Fiscal year to September 2026. Source: Monthly Treasury Statement"}, lines=[
    L("It now spends more on {hint}interest | than on its entire {hmil}military.", "It now spends more on *interest* | than on its entire military.")])
sc("h-lenders", "placeholder", enter="fade", props=ph("footage", "FOOTAGE: trading floor, money counting, cargo port"), lines=[
    L("And lenders from all over the world | still keep handing it more.", "And lenders from all over the world | still keep *handing it more.*")])
sc("h-glitch", "placeholder", sound="impact", props=ph("graphic", "NEW glitch: a dollar sign flickers like a video-game glitch (used once)"), lines=[
    L("It's almost as if the world's biggest economy | has found a {glitch}glitch in the rules of money.", "It's almost as if the world's biggest economy | has found a *glitch* in the rules of money.")])
sc("h-question", "question", tone="cream", props={"kicker": "$40 trillion of debt", "text": "So how does it get away with it?", "accent": "get away with it", "cue": "hask"}, lines=[
    L("{hask}So how does it get away with it?", "So how does it *get away with it?*", beat=1.2)])
sc("ident", "ident", major=True, sound="sting", hold=3.0, enter="cut", props={"name": "MONEY STORIES FOREVER", "tagline": "How money really works"})
sc("title", "title", major=True, sound="reveal", hold=2.0, props={"lines": ["America's", "infinite money", "glitch"], "accent": 1})

# ---------------- What the debt is ----------------
sc("d-what", "placeholder", enter="fade", props=ph("footage", "FOOTAGE: the US Treasury building, Washington", kicker="Treasury bonds", title="IOUs from the government", titleCue="dbond"), lines=[
    L("To understand how, | it helps to know what this debt actually is, | because it isn't one giant loan from one giant bank.", "To understand how, | it helps to know what this debt actually is, | because it isn't *one giant loan* from one giant bank."),
    L("When the American government spends more than it collects, | it makes up the difference | by selling IOUs called {dbond}Treasury bonds.", "When the American government spends more than it collects, | it makes up the difference | by selling IOUs called *Treasury bonds.*")])
sc("d-iou", "flow", props={"title": "How a Treasury bond works", "links": ["promises to pay back", "later"], "nodes": [
        {"icon": "dollar-banknote", "label": "You lend", "sub": "some money today", "cue": "dlend", "color": "green"},
        {"icon": "classical-building", "label": "The government", "sub": "gives you an IOU", "cue": "dprom", "color": "blue"},
        {"icon": "money-bag", "label": "You get it back", "sub": "with interest", "cue": "dint", "color": "amber"}]}, lines=[
    L("{dlend}You lend the government some money today, | and it {dprom}promises to pay you back later, | {dint}with interest.", "You lend the government some money today, | and it *promises to pay you back* later, | with interest.")])
sc("d-buyers", "icons", props={"title": "Who buys Treasury bonds", "items": [
        {"icon": "draw:bank", "label": "Banks", "cue": "db1"},
        {"icon": "draw:people", "label": "Pension funds", "cue": "db2"},
        {"icon": "globe-showing-europe-africa", "label": "Foreign governments", "cue": "db3"},
        {"icon": "laptop", "label": "You", "text": "online, from $100", "cue": "db4"}]}, lines=[
    L("{db1}Banks buy them, | {db2}pension funds buy them, | {db3}foreign governments buy them, | and {db4}you could buy one yourself, online, | for as little as a hundred dollars.", "Banks buy them, | pension funds buy them, | foreign governments buy them, | and you could buy one yourself, online, | for as little as *$100.*")])
sc("d-promises", "placeholder", enter="fade", props=ph("footage", "FOOTAGE: stacks of paper / documents being signed"), lines=[
    L("So forty trillion dollars of debt | is really forty trillion dollars of those promises, | still waiting to be paid back.", "So *$40 trillion* of debt | is really $40 trillion of *those promises,* | still waiting to be paid back.")])
sc("d-each", "number", props={"label": "Shared out across everyone in America", "value": 118000, "prefix": "$", "unit": "each", "size": 250, "caption": "Children included", "cue": "deach", "source": "$40.55 trillion ÷ about 342 million people"}, lines=[
    L("Shared out across everyone in the country, | that's roughly {deach}a hundred and eighteen thousand dollars each, | children included.", "Shared out across everyone in the country, | that's roughly *$118,000 each,* | children included.")])
sc("d-baby", "placeholder", props=ph("footage", "FOOTAGE: a newborn baby / a baby asleep"), lines=[
    L("Which isn't the best start in life.", "Which isn't the best start in life.")])
sc("d-hamilton", "placeholder", enter="fade", props=ph("photo", "ARCHIVE: portrait of Alexander Hamilton, then Robert Morris, then a quill (footage)", kicker="1781", title="Alexander Hamilton", titleCue="dham"), lines=[
    L("Borrowing was part of the plan from the very beginning.", "Borrowing was part of the plan from the *very beginning.*"),
    L("In {d1781}seventeen eighty-one, | in the middle of the War of Independence, | a young officer called {dham}Alexander Hamilton | wrote a letter to {dmorris}Robert Morris.", "In *1781,* | in the middle of the War of Independence, | a young officer called *Alexander Hamilton* | wrote a letter to *Robert Morris.*"),
    L("Morris had just been chosen | to run the new country's finances.", "Morris had just been chosen | to run the new country's finances.")])
sc("d-letter", "document", tone="cream", props={"org": "ALEXANDER HAMILTON", "orgSub": "Letter to Robert Morris", "to": "To: Robert Morris", "date": "30 April 1781",
        "quote": "A national debt if it is not excessive will be to us a national blessing", "highlight": "a national blessing", "cue": "dquote", "highlightCue": "dbless", "before": 3, "after": 2,
        "note": "Extract. The rest of the letter is blurred. Source: Founders Online"}, lines=[
    L("{dquote}\"A national debt,\" Hamilton wrote, | \"if it is not excessive, | will be to us {dbless}a national blessing.\"", "\"A national debt,\" Hamilton wrote, | \"if it is not excessive, | will be to us *a national blessing.*\"")])
sc("d-treasury", "placeholder", props=ph("photo", "PHOTO: Hamilton's portrait on the $10 note (close-up)", kicker="1789", title="America's first Treasury Secretary", titleCue="dsec"), lines=[
    L("Eight years later, | Hamilton became {dsec}America's first Treasury Secretary.", "Eight years later, | Hamilton became *America's first Treasury Secretary.*"),
    L("It's fair to say forty trillion dollars | probably isn't what he had in mind.", "It's fair to say *$40 trillion* | probably isn't what he had in mind.")])
sc("d-jackson", "placeholder", enter="fade", props=ph("photo", "ARCHIVE: portrait of President Andrew Jackson", kicker="1835", title="Andrew Jackson", titleCue="djack"), lines=[
    L("Only once has America tried living without debt at all.", "Only once has America tried living *without debt* at all."),
    L("In {d1835}eighteen thirty-five, | under President {djack}Andrew Jackson, | America briefly paid off its national debt.", "In *1835,* | under President Andrew Jackson, | America briefly *paid off* its national debt.")])
sc("d-debtline", "placeholder", major=True, props=ph("graphic", "NEW debtline: the debt 1790 to today on one line; drops to zero in 1835 (a pin), then rockets off the top of the screen", kicker="The national debt, 1790 to today"), lines=[
    L("It's the {dzero}only time the debt has ever been wiped out.", "It's the *only time* the debt has ever been wiped out."),
    L("It didn't last long.", "It didn't last long."),
    L("The government was soon {dagain}borrowing again, | and {dsince}it hasn't stopped since.", "The government was soon borrowing again, | and it *hasn't stopped since.*")])

# ---------------- Who holds it ----------------
sc("w-china", "placeholder", enter="fade", props=ph("footage", "FOOTAGE: Shanghai skyline / a Chinese container port"), lines=[
    L("Now, if you had to guess who America owes all this money to, | you'd probably say China.", "Now, if you had to guess who America owes all this money to, | you'd probably say *China.*"),
    L("Most of us would.", "Most of us would.")])
sc("w-holders", "placeholder", props=ph("graphic", "BARS: Japan $1.06T, Britain, China (needs TIC table 5 figures)", kicker="America's biggest foreign lenders"), lines=[
    L("But China isn't even America's biggest foreign lender.", "But China isn't even America's *biggest foreign lender.*"),
    L("{wjapan}Japan is, | with just over a trillion dollars of American government bonds.", "*Japan* is, | with just over *$1 trillion* of American government bonds."),
    L("{wuk}Britain comes second. | Yes, Britain. | {wchina}China is only third.", "*Britain* comes second. | Yes, Britain. | China is only *third.*")])
sc("w-grid", "placeholder", tone="cream", props=ph("graphic", "GRID (groups): 100 squares = $40 trillion; 24 light up 'abroad', then 19 'government's own funds', 11 'Federal Reserve', the rest 'Americans'", kicker="Who America owes"), lines=[
    L("The bigger surprise is how little is owed abroad at all.", "The bigger surprise is how little is owed *abroad* at all."),
    L("Put every foreign lender together, | every government, bank and investor outside America, | and they hold only {wabroad}about a quarter of the debt.", "Put every foreign lender together, | every government, bank and investor outside America, | and they hold only *about a quarter* of the debt."),
    L("{whome}The other three quarters is owed at home.", "The other *three quarters* is owed *at home.*")])
sc("w-self", "flow", props={"title": "The government owing itself", "links": ["lends its spare cash to"], "nodes": [
        {"icon": "money-bag", "label": "Its own trust funds", "sub": "biggest: Social Security", "cue": "wtrust", "color": "green"},
        {"icon": "classical-building", "label": "The government", "sub": "owes them $7.8 trillion", "cue": "wself", "color": "blue"}]}, lines=[
    L("About {wself}seven point eight trillion dollars | is owed by the government to itself.", "About *$7.8 trillion* | is owed by the government *to itself.*"),
    L("Over the years it has borrowed the spare cash | in its own {wtrust}trust funds.", "Over the years it has borrowed the spare cash | in its own *trust funds.*")])
sc("w-pension", "placeholder", enter="fade", props=ph("footage", "FOOTAGE: a pay cheque / an older couple / a Social Security office", kicker="Social Security", title="America's state pension", titleCue="wss"), lines=[
    L("The biggest of those is {wss}Social Security, | the pension American workers pay into from their wages.", "The biggest of those is *Social Security,* | the pension American workers pay into from their wages."),
    L("So in a way, if you work in America, | some of that debt is tied up in your future pension.", "So in a way, if you work in America, | some of that debt is tied up in *your future pension.*")])
sc("w-fed", "placeholder", props=ph("footage", "FOOTAGE: the Federal Reserve's Eccles Building, Washington", kicker="The Federal Reserve", title="America's central bank", titleCue="wfed"), lines=[
    L("Another {wfedn}four and a half trillion dollars | sits with the {wfed}Federal Reserve, | America's central bank, | the bank in charge of the dollar itself.", "Another *$4.5 trillion* | sits with the *Federal Reserve,* | America's central bank, | the bank in charge of the dollar itself.")])
sc("w-rest", "icons", props={"title": "Most of the rest", "items": [
        {"icon": "draw:bank", "label": "Banks", "cue": "wr1"},
        {"icon": "draw:people", "label": "Pension funds", "cue": "wr2"},
        {"icon": "office-building", "label": "State and local governments", "cue": "wr3"},
        {"icon": "draw:house", "label": "Companies and savers", "cue": "wr4"}]}, lines=[
    L("Most of the rest is held by American {wr1}banks, | {wr2}pension funds, | {wr3}state and local governments, | {wr4}companies and savers.", "Most of the rest is held by American banks, | pension funds, | state and local governments, | companies and savers.")])
sc("w-answer", "answer", major=True, sound="reveal", props={"kicker": "Who America owes", "text": "Mostly, Americans", "sub": "The first part of the answer", "cue": "wmost"}, lines=[
    L("So the honest answer | to who America owes forty trillion dollars to | is {wmost}mostly, Americans.", "So the honest answer | to who America owes *$40 trillion* to | is *mostly, Americans.*"),
    L("And that's the first part of the answer.", "And that's the *first part* of the answer.")])
sc("w-inside", "placeholder", enter="fade", props=ph("footage", "FOOTAGE: an American main street / savers at a bank counter"), lines=[
    L("Most of America's lenders sit inside its own system: | its own trust funds, its own central bank, | its own banks and savers.", "Most of America's lenders sit *inside its own system:* | its own trust funds, its own central bank, | its own banks and savers."),
    L("They're not foreign lenders | who might suddenly decide they've had enough.", "They're not foreign lenders | who might suddenly decide they've had enough.")])

sc("subscribe", "subscribe", sound="pop", props={"line": "Enjoying the video?", "sub": "Consider subscribing. It really does make a difference.", "cue": "sub"}, lines=[
    L("If you're enjoying the video, | {sub}consider subscribing. | It really does make a difference.", "If you're enjoying the video, | consider subscribing. | It really does make a difference."),
    L("Now, where were we?", "Now, where were we?")])

# ---------------- Why the world keeps lending ----------------
sc("g-quarter", "placeholder", enter="fade", sound="none", props=ph("footage", "FOOTAGE: container ships / a world map with money flows; then two friends, one asking to borrow"), lines=[
    L("But owing money at home doesn't explain the other quarter.", "But owing money at home doesn't explain *the other quarter.*"),
    L("Japan, Britain and every other foreign lender | could put their savings almost anywhere.", "Japan, Britain and every other foreign lender | could put their savings *almost anywhere.*"),
    L("And yet they keep choosing a country | that's been downgraded three times | and hasn't balanced its books in twenty-five years.", "And yet they keep choosing a country | that's been *downgraded three times* | and hasn't balanced its books in *25 years.*"),
    L("{gfriend}If a friend asked to borrow money with that record, | you'd probably find a polite excuse.", "If a friend asked to borrow money with that record, | you'd probably find a *polite excuse.*")])
sc("g-1944", "placeholder", props=ph("photo", "ARCHIVE: the Mount Washington Hotel, then the 1944 conference (2 shots, under 7 s each)", kicker="July 1944", title="Bretton Woods, New Hampshire", titleCue="gbw"), lines=[
    L("The reason goes back to {g1944}nineteen forty-four.", "The reason goes back to *1944.*"),
    L("With the Second World War nearly over, | the Allies met at a hotel in {gbw}Bretton Woods, New Hampshire.", "With the Second World War nearly over, | the Allies met at a hotel in *Bretton Woods, New Hampshire.*"),
    L("There, delegates from {g44}forty-four countries | worked out how the world's money would run | once the fighting stopped.", "There, delegates from *44 countries* | worked out how the world's money would run | once the fighting stopped.")])
sc("g-peg", "placeholder", tone="cream", props=ph("graphic", "NEW peg: currency symbols tied by lines to \"$\", then \"$\" tied to a gold bar marked \"$35 an ounce\"", kicker="The Bretton Woods system"), lines=[
    L("They agreed that other currencies | would be {gpin}pinned to the dollar, | and the dollar would be pinned to {ggold}gold, | at thirty-five dollars an ounce.", "They agreed that other currencies | would be *pinned to the dollar,* | and the dollar would be pinned to *gold,* | at *$35 an ounce.*"),
    L("From then on, | the dollar sat at {gcentre}the centre of the world's money.", "From then on, | the dollar sat at *the centre of the world's money.*")])
sc("g-nixon", "placeholder", enter="fade", props=ph("photo", "ARCHIVE: Nixon's televised address, 15 August 1971 (2 shots); gold bars (footage)", kicker="15 August 1971", title="President Nixon", titleCue="gnixon"), lines=[
    L("That part didn't last.", "That part didn't last."),
    L("By {g1971}nineteen seventy-one | there were more dollars held abroad | than America had gold to swap them for.", "By *1971* | there were *more dollars held abroad* | than America had gold to swap them for."),
    L("That August, | {gnixon}President Nixon went on television on a Sunday evening | to close what was called the gold window.", "That August, | President Nixon went on television on a Sunday evening | to close what was called *the gold window.*")])
sc("g-snap", "placeholder", tone="cream", sound="impact", props=ph("graphic", "peg again: the line from \"$\" to gold SNAPS", kicker="The gold window closes"), lines=[
    L("Foreign governments could {gsnap}no longer trade their dollars for gold.", "Foreign governments could *no longer trade their dollars for gold.*"),
    L("You'd think that would have been the end | of the dollar's special role. | It wasn't.", "You'd think that would have been the end | of the dollar's special role. | *It wasn't.*")])
sc("g-reserves", "grid", props={"kicker": "Central banks' foreign currency reserves", "value": 57, "color": "green", "cue": "gres", "big": "57%", "text": "of the reserves central banks report are held in US dollars", "source": "Source: IMF COFER, second quarter of 2026"}, lines=[
    L("Countries carried on keeping their savings in dollars, | and they still do.", "Countries carried on keeping their savings in dollars, | and they *still do.*"),
    L("Today, of all the foreign currency reserves | that central banks report, | about {gres}fifty-seven percent are in dollars.", "Today, of all the foreign currency reserves | that central banks report, | about *57%* are in dollars.")])
sc("g-bonds", "flow", props={"title": "Where the world's dollars go", "links": ["buy", "which lends to"], "nodes": [
        {"icon": "bank", "label": "Central banks abroad", "sub": "keep savings in dollars", "cue": "gcb", "color": "green"},
        {"icon": "page-facing-up", "label": "US government bonds", "sub": "safe, and pay a little interest", "cue": "gbond", "color": "amber"},
        {"icon": "classical-building", "label": "America", "sub": "the borrower", "cue": "glend", "color": "blue"}]}, lines=[
    L("And a {gcb}central bank doesn't keep those dollars under the mattress.", "And a central bank doesn't keep those dollars *under the mattress.*"),
    L("It wants something safe that pays a little interest, | and a favourite is {gbond}an American government bond.", "It wants something safe that pays a little interest, | and a favourite is *an American government bond.*"),
    L("So much of the world's demand for dollars | ends up as {glend}lending to America.", "So much of the world's demand for dollars | ends up as *lending to America.*")])
sc("g-vouchers", "placeholder", enter="fade", props=ph("footage", "FOOTAGE: a small-town shop counter / gift vouchers changing hands"), lines=[
    L("Imagine if everyone in your town | kept their savings in your shop's gift vouchers.", "Imagine if everyone in your town | kept their savings in *your shop's gift vouchers.*"),
    L("You'd never be short of people willing to lend to you.", "You'd never be short of people *willing to lend to you.*")])
sc("g-paris", "placeholder", enter="fade", props=ph("footage", "FOOTAGE: Paris, the Eiffel Tower"), lines=[
    L("The French spotted this long ago.", "The French spotted this long ago.")])
sc("g-privilege", "quote", props={"kicker": "France, the 1960s", "text": "Exorbitant privilege", "accent": "Exorbitant privilege", "by": "Valéry Giscard d'Estaing, France's finance minister", "cue": "gpriv"}, lines=[
    L("{gpriv}In the nineteen sixties, France's finance minister, | Valéry Giscard d'Estaing, | called it America's exorbitant privilege, | and he didn't mean it as a compliment.", "In the *1960s,* France's finance minister, | *Valéry Giscard d'Estaing,* | called it America's *exorbitant privilege,* | and he didn't mean it as a compliment."),
    L("The phrase is often credited to President de Gaulle, | but it was Giscard's.", "The phrase is often credited to President de Gaulle, | but it was *Giscard's.*")])
sc("g-own", "split", props={"kicker": "Borrowing in your own currency", "left": {"flag": "usa", "label": "Borrows in its own currency", "text": "Can't run out", "caption": "its central bank creates dollars", "cue": "gown", "color": "green"},
        "right": {"label": "Borrows in someone else's", "text": "Can run short", "caption": "it can't create that money", "cue": "gelse", "color": "muted"}}, lines=[
    L("And America has a second advantage.", "And America has a *second advantage.*"),
    L("{gown}It borrows in dollars, | and its own central bank, the Federal Reserve, | is the only one that can create them.", "It borrows in *dollars,* | and its own central bank, the Federal Reserve, | is the only one that can *create them.*"),
    L("A country that borrows in {gelse}someone else's currency | can run short of it.", "A country that borrows in someone else's currency | can *run short of it.*"),
    L("America can't end up unable to pay | simply because it's run out of dollars.", "America can't end up unable to pay | simply because it's *run out of dollars.*")])
sc("g-2020", "placeholder", props=ph("graphic", "CHART: the Fed's holdings of government bonds, jumping in 2020 (FRED TREAST); opens on banknote-printing footage", kicker="2020"), lines=[
    L("In {g2020}twenty twenty, | when markets panicked at the start of the pandemic, | the Federal Reserve {gqe}created new money | and bought trillions of dollars of government bonds | to calm things down.", "In *2020,* | when markets panicked at the start of the pandemic, | the Federal Reserve *created new money* | and bought *trillions of dollars* of government bonds | to calm things down."),
    L("No country that borrows in someone else's currency | can do that.", "No country that borrows in someone else's currency | *can do that.*")])

# ---------------- The catch ----------------
sc("c-toogood", "placeholder", enter="fade", props=ph("footage", "FOOTAGE: the US Capitol at dusk / a fluttering US flag"), lines=[
    L("So you've got a country that can't run out of money, | and a world that keeps lending it more.", "So you've got a country that *can't run out of money,* | and a world that *keeps lending it more.*"),
    L("It sounds too good to be true, | and in a way, it is.", "It sounds too good to be true, | and in a way, *it is.*")])
sc("c-interest", "quote", tone="cream", props={"text": "Every one of those bonds pays interest.", "accent": "pays interest", "cue": "cpays"}, lines=[
    L("Because being able to keep borrowing | isn't the same as borrowing for free.", "Because being able to keep borrowing | isn't the same as *borrowing for free.*"),
    L("{cpays}Every one of those bonds pays interest.", "Every one of those bonds *pays interest.*")])
sc("c-rates", "placeholder", props=ph("graphic", "CHART: the Fed's interest rate, near zero, then rising fast from 2022", kicker="Interest rates"), lines=[
    L("For years, interest rates were so low | that it hardly mattered.", "For years, interest rates were so low | that it *hardly mattered.*"),
    L("Then in {c2022}twenty twenty-two, | the Federal Reserve began raising rates quickly | to fight inflation.", "Then in *2022,* | the Federal Reserve began *raising rates quickly* | to fight inflation.")])
sc("c-mortgage", "placeholder", enter="fade", props=ph("footage", "FOOTAGE: a couple at a kitchen table reading a mortgage letter / a house with a sold sign"), lines=[
    L("As old, cheap debt fell due, | America had to replace it with new, expensive debt.", "As old, *cheap* debt fell due, | America had to replace it with new, *expensive* debt."),
    L("If you've ever come off a cheap fixed-rate mortgage, | you'll know the feeling.", "If you've ever come off a cheap fixed-rate mortgage, | you'll know the feeling."),
    L("Only this one is {cmort}forty trillion dollars.", "Only this one is *$40 trillion.*")])
sc("c-vsmil", "split", props={"kicker": "The year to September 2026", "left": {"label": "Interest", "value": 1.05, "decimals": 2, "prefix": "$", "unit": "trillion", "caption": "paid on the debt", "cue": "cint", "color": "red"},
        "right": {"label": "The military", "value": 965, "prefix": "$", "unit": "billion", "caption": "the entire defence budget", "cue": "cmil", "color": "muted"}}, lines=[
    L("In the year to September twenty twenty-six, | America paid {cint}one point zero five trillion dollars in interest.", "In the year to September *2026,* | America paid *$1.05 trillion* in interest."),
    L("That's more than it spent on its entire military, | which came to about {cmil}nine hundred and sixty-five billion.", "That's more than it spent on its entire military, | which came to about *$965 billion.*")])
sc("c-day", "placeholder", props=ph("graphic", "NEW daycounter: a clock spins through one day while a counter climbs to $2.9 billion; a road and a soldier icon appear", kicker="Interest, every day"), lines=[
    L("It works out at close to {cday}three billion dollars a day, | before the government has {croad}paved a single road | or {csoldier}paid a single soldier.", "It works out at close to *$3 billion a day,* | before the government has paved a single road | or paid a single soldier.")])
sc("c-cbo", "placeholder", props=ph("graphic", "CHART: interest bill rising to about $2 trillion a year by 2036 (CBO)", kicker="Interest, projected"), lines=[
    L("And the bill is still climbing.", "And the bill is *still climbing.*"),
    L("The Congressional Budget Office, | which does the sums for Congress, | expects interest to reach | about {ccbo}two trillion dollars a year | by twenty thirty-six.", "The Congressional Budget Office, | which does the sums for Congress, | expects interest to reach | about *$2 trillion a year* | by *2036.*")])
sc("c-ratings", "placeholder", tone="cream", props=ph("graphic", "NEW ratings (full): a credit-score dial ('your credit score') becomes 'a country's credit score', then the three cards stamped down on each name and year", kicker="Credit rating agencies"), lines=[
    L("The rating agencies have noticed.", "The rating agencies have noticed."),
    L("These are the firms that grade | how safe it is to lend to someone, | a bit like {cscore}your own credit score, | only for {ccountry}countries and big companies.", "These are the firms that grade | how safe it is to lend to someone, | a bit like *your own credit score,* | only for countries and big companies."),
    L("{csp}Standard and Poor's took away America's top credit score | in twenty eleven.", "*Standard and Poor's* took away America's top credit score | in *2011.*"),
    L("{cfitch}Fitch followed in twenty twenty-three, | and {cmoody}Moody's, the last of the three, | in May twenty twenty-five.", "*Fitch* followed in *2023,* | and *Moody's,* the last of the three, | in May *2025.*")])
sc("c-economists", "placeholder", enter="fade", props=ph("footage", "FOOTAGE: newspapers / a financial news screen"), lines=[
    L("As for how worried we should be, | honestly, economists can't agree.", "As for how worried we should be, | honestly, *economists can't agree.*")])
sc("c-debate", "split", props={"kicker": "How worried should we be?", "left": {"label": "Some argue", "text": "It can carry more", "caption": "debt in its own currency, the world's favourite", "cue": "ccarry", "color": "green"},
        "right": {"label": "Others say", "text": "Only while trusted", "caption": "and creating money can bring inflation", "cue": "ctrust", "color": "red"}}, lines=[
    L("Some argue that a country borrowing in its own currency | can {ccarry}carry far more debt than anyone else, | especially when it's the world's favourite currency.", "Some argue that a country borrowing in its own currency | can *carry far more debt* than anyone else, | especially when it's the world's favourite currency."),
    L("They point out that warnings of an American debt crisis | have come and gone for decades, | and the crisis hasn't arrived.", "They point out that warnings of an American debt crisis | have come and gone for decades, | and the crisis *hasn't arrived.*"),
    L("Others say the whole arrangement only works | for as long as the world {ctrust}trusts the dollar.", "Others say the whole arrangement only works | for as long as the world *trusts the dollar.*"),
    L("And a government that leans on creating money to pay its way | can still hurt its own people, | {cinfl}through inflation.", "And a government that leans on creating money to pay its way | can still hurt its own people, | through *inflation.*")])

# ---------------- The answer ----------------
sc("a-three", "icons", major=True, sound="reveal", props={"title": "How America gets away with it", "items": [
        {"icon": "draw:people", "label": "Owed at home", "text": "Most of it is owed to Americans", "cue": "a1"},
        {"icon": "dollar-banknote", "label": "Its own currency", "text": "Only America can create dollars", "cue": "a2"},
        {"icon": "globe-showing-europe-africa", "label": "The world's safe place", "text": "Somewhere to keep its dollars, since 1944", "cue": "a3"}]}, lines=[
    L("So America gets away with it for three reasons.", "So America gets away with it for *three reasons.*"),
    L("{a1}Most of America's debt is owed to Americans.", "Most of America's debt is *owed to Americans.*"),
    L("{a2}It's borrowed in a currency that only America can create.", "It's borrowed in a currency that *only America can create.*"),
    L("And {a3}ever since nineteen forty-four, | the rest of the world has needed | somewhere safe to keep its dollars.", "And ever since *1944,* | the rest of the world has needed | *somewhere safe to keep its dollars.*")])
sc("a-bill", "answer", props={"kicker": "But it isn't free", "text": "The bill comes as interest", "sub": "Close to $3 billion a day", "cue": "abill"}, lines=[
    L("But none of that makes the debt free. | It only changes {abill}how the bill arrives.", "But none of that makes the debt *free.* | It only changes *how the bill arrives.*"),
    L("It comes as interest, | close to three billion dollars a day, | and every one of those dollars | is a dollar that can't be spent on anything else.", "It comes as *interest,* | close to *$3 billion a day,* | and every one of those dollars | is a dollar that *can't be spent on anything else.*")])
sc("a-you", "placeholder", enter="fade", props=ph("footage", "FOOTAGE: someone checking bills at a kitchen table; then banknotes being printed (on 'print our own currency')"), lines=[
    L("And that's worth remembering with your own money too.", "And that's worth remembering with *your own money* too."),
    L("How much you owe matters less | than what it costs you every month, | and whether the people lending to you | will still want to tomorrow.", "How much you owe matters less | than *what it costs you every month,* | and whether the people lending to you | will still want to *tomorrow.*"),
    L("{aprint}Sadly, the rest of us don't get to print our own currency.", "Sadly, the rest of us don't get to *print our own currency.*")])
sc("end", "end", props={"kicker": "Money Stories Forever", "title": "Subscribe to keep up with the latest money stories", "thanks": "Thanks for watching", "titleCue": "esub"}, lines=[
    L("Thanks for watching.", "Thanks for watching.", beat=0.9),
    L("{esub}Subscribe to keep up with the latest money stories.", "Subscribe to keep up with the latest money stories.")])

# ---------------- Footage and archive photos (step 3) ----------------
CLIPS = {
    "calc-man": 209854, "locked-door": 20459, "handing-cash": 20857, "capitol": 239278, "white-house": 239282,
    "signing": 198890, "nursery": 567, "quill": 107243, "piggy": 93550, "cash-pile": 120177, "shanghai": 390431,
    "counting-wages": 50622, "older-couple": 151194, "dollar-notes": 46922, "broadway": 10836, "nyc-crossing": 1044,
    "port": 23008, "ship": 23215, "wall-street": 124287, "cafe": 6409, "new-hampshire": 122916, "bakery": 191429,
    "hundreds": 153460, "printing": 112403, "printing-2": 112397, "flag": 3415, "keys": 125777, "counting-cash": 174007,
    "newspaper": 2241, "budget": 138317, "paris": 215421,
}
PHOTOS = {
    "hamilton": {"file": "File:Alexander Hamilton portrait by John Trumbull 1806.jpg"},
    "morris": {"file": "File:Gilbert Stuart - Robert Morris - Park 559 (page 87 crop).jpg"},
    "ten-dollar": {"file": "File:US10dollarbill-Series 2004A.jpg"},
    "jackson": {"file": "File:Ralph Eleaser Whiteside Earl - Portrait of Andrew Jackson - B.68.22 - Museum of Fine Arts.jpg"},
    "eccles": {"file": "File:Eccles Building (26088200676).jpg"},
    "bw-hotel": {"file": "File:Mt. Washington Hotel, Bretton Woods, N. H (NYPL b12647398-74005).tiff"},
    "bw-opening": {"file": "File:Morgenthau Bretton Woods opening 1944.jpg"},
    "nixon": {"file": "File:Richard Nixon presidential portrait.jpg"},
    "gold": {"pixabay": 163519},
}
BY_ID = {x["id"]: x for x in S}

def use(id, template, props, cues=()):
    x = BY_ID[id]
    x["template"] = template
    x["props"] = props
    for old, new in cues:
        hits = [l for l in x["lines"] if old in l["say"]]
        assert len(hits) == 1, (id, old)
        hits[0]["say"] = hits[0]["say"].replace(old, new, 1)

C = lambda k, cue=None, **kw: dict({"clip": k}, **({"cue": cue} if cue else {}), **kw)
P = lambda k, cue=None, **kw: dict({"photo": k}, **({"cue": cue} if cue else {}), **kw)

use("h-bank", "photo", {"shots": [C("calc-man"), C("locked-door", "hknock")]}, [("before long the debt", "before long {hknock}the debt")])
use("h-lenders", "clip", {"clip": "handing-cash", "move": "in"})
use("d-what", "photo", {"kicker": "Treasury bonds", "title": "IOUs from the government", "titleCue": "dbond", "shots": [C("capitol"), C("white-house", "dgov")]},
    [("When the American government", "{dgov}When the American government")])
use("d-promises", "clip", {"clip": "signing", "move": "in"})
use("d-baby", "clip", {"clip": "nursery", "move": "out"})
use("d-hamilton", "photo", {"kicker": "1781", "title": "Alexander Hamilton", "titleCue": "dham", "overlayUntil": "dmorris",
    "shots": [C("quill"), P("hamilton", "dham", old=True, focus=[0.5, 0.25]), P("morris", "dmorris", old=True, focus=[0.5, 0.3])]})
use("d-treasury", "photo", {"kicker": "1789", "title": "America's first Treasury Secretary", "titleCue": "dsec", "overlayUntil": "dfair",
    "shots": [P("ten-dollar", focus=[0.5, 0.45]), C("cash-pile", "dfair")]}, [("It's fair to say", "{dfair}It's fair to say")])
use("d-jackson", "photo", {"kicker": "1835", "title": "Andrew Jackson", "titleCue": "djack",
    "shots": [C("piggy"), P("jackson", "d1835", old=True, focus=[0.5, 0.3])]})
use("w-china", "clip", {"clip": "shanghai", "move": "in"})
use("w-pension", "photo", {"kicker": "Social Security", "title": "America's state pension", "titleCue": "wss", "overlayUntil": "wfuture",
    "shots": [C("counting-wages"), C("older-couple", "wfuture")]}, [("So in a way", "{wfuture}So in a way")])
use("w-fed", "photo", {"kicker": "The Federal Reserve", "title": "America's central bank", "titleCue": "wfed",
    "shots": [P("eccles"), C("dollar-notes", "wdollar")]}, [("the bank in charge", "{wdollar}the bank in charge")])
use("w-inside", "photo", {"shots": [C("broadway"), C("nyc-crossing", "wnot")]}, [("They're not foreign", "{wnot}They're not foreign")])
use("g-quarter", "photo", {"shots": [C("port"), C("ship", "gjapan"), C("wall-street", "gyet"), C("cafe", "gfriend")]},
    [("Japan, Britain and every", "{gjapan}Japan, Britain and every"), ("And yet they keep", "{gyet}And yet they keep")])
use("g-1944", "photo", {"kicker": "July 1944", "title": "Bretton Woods, New Hampshire", "titleCue": "gbw",
    "shots": [C("new-hampshire"), P("bw-hotel", "gbw", old=True), P("bw-opening", "g44", old=True)]})
use("g-nixon", "photo", {"kicker": "August 1971", "title": "President Nixon", "titleCue": "gnixon",
    "shots": [C("dollar-notes", start=8), P("gold", "g1971"), P("nixon", "gnixon", focus=[0.5, 0.3])]})
use("g-paris", "clip", {"clip": "paris", "move": "in"})
use("g-vouchers", "photo", {"shots": [C("bakery"), C("hundreds", "gnever")]}, [("You'd never be short", "{gnever}You'd never be short")])
use("c-toogood", "photo", {"shots": [C("printing"), C("flag", "ctoo")]}, [("It sounds too good", "{ctoo}It sounds too good")])
use("c-mortgage", "photo", {"shots": [C("keys"), C("counting-cash", "cmortf"), C("cash-pile", "cmort")]}, [("If you've ever come", "{cmortf}If you've ever come")])
use("c-economists", "clip", {"clip": "newspaper", "move": "in"})
use("a-you", "photo", {"shots": [C("budget"), C("printing-2", "aprint")]})

# ---------------- Graphics (step 4) ----------------
import os as _os
DATA = json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "data", "charts.json")))
AGENCIES = [{"name": "S&P Global", "from": "AAA", "to": "AA+", "year": "2011"},
            {"name": "Fitch Ratings", "from": "AAA", "to": "AA+", "year": "2023"},
            {"name": "Moody's", "from": "Aaa", "to": "Aa1", "year": "2025"}]

use("h-clock", "debtclock", {"kicker": "The US national debt", "value": 40809295870885, "date": "3 December 2026", "cue": None, "dur": 2.4,
    "big": "$40 trillion+", "bigCue": "h40", "source": "Source: US Treasury, Debt to the Penny"})
use("h-double", "chart", {"kicker": "Doubled in under a decade", "points": DATA["debt_quarterly_trillions"], "xTicks": [2017, 2020, 2023, 2026],
    "yTicks": [10, 20, 30, 40], "yPrefix": "$", "ySuffix": "T", "yMax": 44, "color": "red", "cue": "h20", "drawDur": 3.2,
    "annotations": [{"x": 2017.0, "label": "$20 trillion", "anchor": "start", "cue": "h20"}, {"x": 2026.92, "label": "$40 trillion", "anchor": "end", "cue": "hdbl", "below": True}],
    "source": "Source: US Treasury, Debt to the Penny"})
use("h-ratings", "ratings", {"kicker": "Credit rating agencies", "sub": "They grade how safe a borrower is", "agencies": AGENCIES, "cue": "hdown", "gap": 0.4})
use("h-glitch", "glitch", {"cue": "glitch", "dur": 0.9})
use("d-debtline", "debtline", {"kicker": "The national debt, 1790 onwards", "points": DATA["debt_early_millions"], "xEnd": 1870, "yMax": 160,
    "xTicks": [1790, 1812, 1860], "pin": {"x": 1835, "label": "1835: paid off", "cue": "dzero"},
    "rocketCue": "dagain", "topLabel": "$40 trillion today", "topSub": "off the top of this chart", "topCue": "dsince",
    "scaleNote": "Drawn to scale for the first 70 years: the Civil War alone takes the line twenty times higher",
    "source": "Source: US Treasury, Historical Debt Outstanding"})
use("w-holders", "bars", {"title": "America's biggest foreign lenders", "bars": [
        {"label": "Japan", "value": 1063.1, "display": "$1.06T", "highlight": True, "cue": "wjapan"},
        {"label": "Britain", "value": 985.8, "display": "$986B", "cue": "wuk"},
        {"label": "China", "value": 563.9, "display": "$564B", "cue": "wchina"}],
    "note": "US government bonds held, September 2026. Source: US Treasury (TIC). Britain's figure includes bonds held in London for investors elsewhere"})
use("w-grid", "groupgrid", {"kicker": "Who America owes: every square is 1% of the debt", "groups": [
        {"value": 24, "color": "red", "label": "Lenders abroad", "cue": "wabroad"},
        {"value": 19, "color": "blue", "label": "The government's own funds", "cue": "whome"},
        {"value": 11, "color": "amber", "label": "The Federal Reserve", "dur": 0.6},
        {"value": 46, "color": "green", "label": "American banks, funds and savers", "dur": 1.0}],
    "source": "Approximate shares, 2026: USAFacts, Treasury, Federal Reserve"})
use("g-peg", "peg", {"kicker": "Bretton Woods, 1944", "currencies": ["£", "₣", "kr", "¥"], "pinCue": "gpin", "goldCue": "ggold",
    "goldLabel": "$35 an ounce", "centreCue": "gcentre", "centreText": "The dollar: the centre of the world's money"})
use("g-snap", "peg", {"kicker": "August 1971: the gold window closes", "currencies": ["£", "₣", "kr", "¥"], "snap": True, "snapCue": "gsnap",
    "goldLabel": "$35 an ounce", "snapText": "No more swapping dollars for gold"})
use("g-2020", "chart", {"kicker": "2020", "title": "Government bonds held by the Federal Reserve", "points": DATA["fed_treasuries_trillions"],
    "xTicks": [2018, 2020, 2022], "yTicks": [2, 4, 6], "yPrefix": "$", "ySuffix": "T", "yMax": 6.4, "color": "green", "cue": "g2020", "drawDur": 4.0,
    "annotations": [{"x": 2020.25, "label": "March 2020", "anchor": "end", "cue": "gqe"}],
    "source": "Source: Federal Reserve (FRED, TREAST)"})
use("c-rates", "chart", {"kicker": "The Federal Reserve's interest rate", "points": DATA["fedfunds_pct"], "xTicks": [2015, 2018, 2021, 2024],
    "yTicks": [1, 2, 3, 4, 5], "ySuffix": "%", "yMax": 6, "color": "red", "drawDur": 4.5,
    "annotations": [{"x": 2022.17, "label": "2022: rates start rising", "anchor": "end", "cue": "c2022"}],
    "source": "Federal funds rate. Source: FRED"})
use("c-day", "daycounter", {"kicker": "Interest on the debt", "value": 2.88e9, "valueText": "2.9bn", "cue": "cday", "dur": 2.8,
    "text": "in interest, every single day", "items": [{"icon": "motorway", "label": "a road", "cue": "croad"}, {"icon": "military-helmet", "label": "a soldier", "cue": "csoldier"}],
    "source": "$1,052 billion a year ÷ 365. Source: Monthly Treasury Statement"})
use("c-cbo", "bars", {"title": "Interest on the debt, per year", "max": 2400, "bars": [
        {"label": "2026", "value": 1052, "display": "$1.05T"},
        {"label": "2036 (forecast)", "value": 2000, "display": "$2T", "highlight": True, "cue": "ccbo"}],
    "note": "2026: Monthly Treasury Statement. 2036: Congressional Budget Office projection, February 2026"})
use("c-ratings", "ratings", {"kicker": "Credit rating agencies", "sub": "They grade how safe it is to lend to someone",
    "dial": {"label": "Your credit score", "cue": "cscore", "label2": "A country's credit score", "cue2": "ccountry"}, "cardsCue": "csp", "stampDelay": 0.9,
    "agencies": [dict(AGENCIES[0], cue="csp"), dict(AGENCIES[1], cue="cfitch"), dict(AGENCIES[2], cue="cmoody")]})


# ---------------- Shorts (brief section 6). Each reuses voiced lines, so the voice costs nothing. ----------------
def only(id, n, new_id):
    """A copy of a scene keeping only its first n lines (same words, so the voice cache still matches)."""
    x = json.loads(json.dumps(BY_ID[id]))
    x["id"], x["lines"] = new_id, x["lines"][:n]
    return x

def pick(id, keep, new_id):
    """A copy of a scene keeping only the lines at these positions (same words, so the voice cache still matches)."""
    x = json.loads(json.dumps(BY_ID[id]))
    x["id"], x["lines"] = new_id, [x["lines"][i] for i in keep]
    return x

# ending=True: the Short comes to a natural close (music runs on a moment, then a fade) instead of looping (owner, 6 December)
SHORT = lambda about, music, hook, scenes, ending=False: {"format": "tall", "about": about, "leadIn": 0.05, "tail": 1.6 if ending else 0.05, "loop": not ending,
    "music": {"track": music, "underVoice": 20, "then": None, "parts": None, "rests": []}, "hook": hook, "scenes": scenes}
CUTS = {
    "short-not-china": SHORT("Short 1: who America really owes. No hook words: it opens on the debt clock and 'America owes more than $40 trillion' (owner, 7 December: the 'America doesn't owe China' words added nothing). Opens on 'America owes more than $40 trillion' so a stranger knows the topic (owner, 6 December: it started mid-thought with no context). Tightened 6 December (owner: 45 s felt long): dropped 'Most of us would.' and 'The bigger surprise is how little is owed abroad at all.' Loops on 'mostly, Americans' into 'who America owes all this money to'.",
        "el-us-explain", None,
        [only("h-clock", 1, "s1-clock"), pick("w-china", [0], "s1-china"), "w-holders", pick("w-grid", [1, 2], "s1-grid"), only("w-answer", 1, "s1-answer")]),
    "short-1835": SHORT("Short 2: the only year America owed nothing. Ends on 'and it hasn't stopped since' as the line rockets off the chart (owner, 6 December: ending on '$40 trillion' felt like a random extra fact).",
        "el-us-history", {"text": "The year America owed nothing", "accent": "nothing", "until": 2.2},
        ["d-jackson", "d-debtline"], ending=True),
    "short-3-billion": SHORT("Short 3: the interest bill against the military. Its first line, 'In the year to September 2026, America paid $1.05 trillion in interest', already states the topic, so it does not borrow Short 1's opener (owner, 6 December: two Shorts must not start the same). After the day, the hour and the second (owner, 6 December: show it per hour and per second), it ends on a live meter of the interest paid since the Short began, and 'the bill is still climbing'.",
        "el-us-hook", {"text": "$3 billion a day", "accent": "$3 billion", "until": 2.2},
        ["c-vsmil", "c-day",
         {"id": "s3-rate", "template": "rates", "tone": "navy", "props": {"kicker": "Interest on the debt",
            "rows": [{"value": 2882191781, "label": "every day"}, {"value": 120091324, "label": "every hour", "cue": "chour"}, {"value": 33359, "label": "every second", "cue": "csec"}],
            "source": "$1,052 billion a year \u00f7 365 days, 8,760 hours, 31.5 million seconds. Source: Monthly Treasury Statement"},
          "lines": [{"say": "That's about {chour}a hundred and twenty million dollars an hour, | or {csec}more than thirty thousand dollars every second.",
                     "show": "That's about *$120 million an hour,* | or more than *$30,000 every second.*"}]},
         {"id": "s3-watch", "template": "rates", "tone": "navy", "props": {"kicker": "Interest on the debt",
            "since": {"cue": "cwatch", "rate": 33359, "label": "Paid since this Short began", "sub": "and still counting"},
            "source": "$33,359 a second ($1,052 billion a year). Source: Monthly Treasury Statement"},
          "lines": [{"say": "{cwatch}In the time it's taken to watch this, | America has paid about a million dollars in interest.",
                     "show": "In the time it's taken to watch this, | America has paid about *$1 million* in interest."},
                    {"say": "And the bill is still climbing.", "show": "And the bill is *still climbing.*"}]}], ending=True),
}

script = {
    "id": "america-debt",
    "title": "America's Infinite Money Glitch",
    "channel": "MONEY STORIES FOREVER",
    "status": "Script draft 3 (approved 5 December 2026), whole video. Storyboard first pass: placeholders for footage, archive photos and the new graphics.",
    "voice": {"engine": "elevenlabs", "voice": "GrVxA7Ub86nJH91Viyiv", "model": "eleven_v4"},
    # Owner, 5-6 December: no music under the main story (it felt like a loading screen and the words mattered less).
    # Music only for the cold open, the subscribe moment, the 1944-1971 gold story and the ending.
    "music": {"underVoice": 21, "parts": [
        {"at": "h-clock", "track": "el-us-hook"},
        {"at": "ident", "track": None},
        {"at": "subscribe", "track": "el-us-explain", "level": -2},
        {"at": "g-quarter", "track": None},
        {"at": "g-1944", "track": "el-us-history", "start": 3},
        {"at": "g-reserves", "track": None},
        {"at": "a-three", "track": "el-us-ending"}],
      "rests": [{"cue": "glitch", "before": 0.4, "hold": 8}, {"cue": "gsnap", "before": 0.3, "hold": 10}, {"cue": "abill", "before": 0.6, "hold": 3}]},
    "pauses": {"line": 0.38, "scene": 0.75, "beat": 1.2},
    "leadIn": 0.6,
    "tail": 2.4,
    "photos": PHOTOS,
    "clips": {k: {"pixabay": v} for k, v in CLIPS.items()},
    "notes": [
        "Storyboard for script draft 3 (brief.md section 3), following the visual plan (section 4). Words match the approved script; only caption splits and cues are added.",
        "Placeholders: every footage and archive slot, and every graphic not built yet (debtclock, ratings, glitch, debtline, peg, daycounter, the grouped grid, the charts needing data, the holders bars).",
        "Music switches to the second track at g-quarter (after the subscribe moment), as in the Norway video.",
        "Changes from the plan: 'every year since 2002' is a number card (25 years in a row) rather than a deficit bar chart, so two charts don't sit back to back; the lending-to-America line is a flow diagram (central banks, bonds, America) rather than arrows on a world map; Giscard is a quote card with his name, no archive photo; 'economists can't agree' opens on footage before the two-sided card."
    ],
    "scenes": S,
    "cuts": CUTS,
}
json.dump(script, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
print(len(S), "scenes")
