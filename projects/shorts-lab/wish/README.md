# The Cash Machine (the Shorts series)

**Draft 1 made 31 December 2026, waiting on the owner.** The owner asked for a Shorts format that stands out from the AI videos that all look the same, with a consistent theme that hooks people.

## The format
One toy town, one little man and one grumpy red cash machine that gives him **exactly** what he asks for.
- **Three wishes in every Short.** Each one is more careful than the last, and each goes wrong for a real, checkable reason. The third nearly works.
- **The running gag:** after each disaster the music stops dead, the machine sticks out its receipt like a tongue and says "Be specific."
- **The count never resets.** This Short is wishes 1 to 3, the next is 4 to 6.
- **The town never gets repaired.** His wrecked house and the mountain of dimes stay in the background of the next Shorts.
- **It loops:** he goes back and tries again, and the machine's screen reads "What do you want?", as it did in the first picture.
- **Why it isn't like the rest:** it's one continuing world with rules and a memory, and the jokes are real sums. The models are built and animated by code, not by an AI video generator.

Everything in "The Shorts house style" (docs/05) still applies: question first, steady light, captions on all the time, true facts, no spoken subscribe ask.

## Wishes that suit it (from docs/21)
A job paid by the rat's tail; a really big coin (Sweden's 20-kilo plate); being the richest man alive (Mansa Musa's gold); a bank full of something safe (the cheese vault); a tax nobody can dodge (the wee tax).

## Fact sheet, wishes 1 to 3
| Line | Working | Source |
|---|---|---|
| $1 billion is ten million $100 notes, ten tonnes | A note weighs about 1 g whatever its value | uscurrency.gov, Currency Facts |
| It just about fits in a bedroom | A note is 6.14 × 2.61 × 0.0043 in, so 10 million is about 11.3 m³. A 12 m² bedroom, 2.4 m high, holds about 29 m³: the pile would be waist-high | Bureau of Engraving and Printing FAQ (archived 2004) |
| The floor was built for two | US house rules ask for 30 lb per sq ft in bedrooms: about 1.8 tonnes over 12 m². It's the design load, not the point where it breaks | Residential code table R301.5, as published by Washington and Minnesota |
| The dime is the smallest American coin | 17.91 mm across, 1.35 mm thick, 2.268 g | US Mint, Coin Specifications |
| Ten billion dimes weigh more than two Eiffel Towers | 22,680 tonnes, against 2 × about 10,100 | US Mint; toureiffel.paris |
| America once made a $100,000 note | Gold certificate, printed December 1934 to January 1935, used between Federal Reserve Banks only | Bureau of Engraving and Printing |
| The billion fits in a backpack | 10,000 notes: 10 kg, about 11 litres. 42,000 were printed, so enough existed | uscurrency.gov podcast transcript for the 42,000 |
| It's illegal to own them | "Cannot be legally held by currency note collectors"; the Atlanta Fed says they remain unlawful for collectors to possess | BEP; Atlanta Fed |

Read through search on 31 December, because bep.gov doesn't open from this machine. **Before publishing, open the BEP and Mint pages and confirm.**

## Making it
- Words: `script.json`, cut `wish1`. Voice: `.venv/bin/python pipeline/voice/tts.py shorts-lab --cut wish1 --voice 2mltbVQP21Fq8XgIfRQJ --no-listen` (Axell, my guess until the owner picks), then `python quicken.py wish1 38.5`.
- Pictures: `python wish/scene.py FRAMES 540 8` (Blender module, see ../README.md; about 40 minutes; carries on where it stopped). Stills: add times, `0,5.2,13`. Falling money is real physics, worked out once.
- Sound: `python wish/mix.py OUT.wav`. The machine's voice is James through a tin-speaker effect.
- Join: `node daft/render.mjs wish1-q OUT.mp4 --bg FRAMES --audio OUT.wav`. Captions and counters: `wish/overlay.js`.
- Cost: about 850 ElevenLabs credits, music (450) included.
