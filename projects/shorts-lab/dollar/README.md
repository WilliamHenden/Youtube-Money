# $1 a day for 50 years (trial Short, 1 January 2027)

The owner's own example of the topics they want. First Short in Drew's voice (`q0IMILNRPxOgtBTS4taI`, American; about 380 credits). 36.5 seconds. Draft, not approved.

**The picture idea:** the little man walks along the graph itself. There is one stack of gold coins for each year, to scale, and his beard grows as the years pass. In 2008 the stack drops under him. At the end the camera steps back, and the last six years are red.

## Remaking it (free; the voice is cached)
1. `.venv/bin/python pipeline/voice/tts.py shorts-lab --cut dollar1`, then `python3 quicken.py dollar1` (see `../README.md`).
2. `python dollar/scene.py FRAMES_DIR 720 8` with the Blender Python; carries on where it stopped, about 50 minutes. It also writes `track.json` (the money and year on screen); copy that into `track.js` as `window.TRACK = ...;`.
3. `.venv/bin/python dollar/mix.py OUT.wav`
4. `node daft/render.mjs dollar1-q OUT.mp4 --bg FRAMES_DIR --audio OUT.wav --w 1080 --crf 22`

## Fact sheet (worked out on 1 January 2027; `python3 dollar/figures.py` repeats it)
**How it was worked out:** US dollars. $1 for every day from 1 January 1977 to 31 December 2026, buying the S&P 500 index at each month's average price, with every dividend put straight back in. No fees, no tax, and no adjustment for inflation. Nobody could buy the index itself for no cost, so a real saver would have ended with a little less.

| Line in the script | Figure |
|---|---|
| saved about eighteen thousand dollars | $18,262 paid in (about $40,400 in today's money) |
| after ten years, nine thousand | $9,154 at the end of 1986, from $3,652 paid in |
| almost thirty years to reach a hundred thousand | passed in October 2006, so 29 years and 10 months |
| about half of it disappears | $116,708 in October 2007, $59,831 in March 2009: down 49% |
| more than eight hundred thousand | $814,790 at the end of 2026 |
| more than half turned up in the last six years | $380,033 at the end of 2020, so $434,757 came after it |

- **Sources:** monthly prices, dividends and US consumer prices from Robert Shiller's data (github.com/datasets/s-and-p-500); closing price of 7,265.61 on 31 December 2026 from CNBC and Motley Fool (search), and the daily index at FRED.
- **Second check:** the published calendar-year total returns give $833,354 at the end of 2026, $394,332 at the end of 2020, $107,198 at the end of 2006 and $8,891 at the end of 1986. Every line in the script is true either way.
- **Assumption:** dividends for October to December 2026 aren't out yet, so they're taken as $82 a year, the last known rate.
- **If you ask "what if":** spending the dividends leaves $323,686. A 0.2% yearly fee leaves $749,044.
- "Past growth doesn't promise future growth" is on screen at the end, because this must not sound like advice.
