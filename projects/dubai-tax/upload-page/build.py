"""Builds the Dubai upload page (index.html) from description.txt and the packaging notes.
Media (video parts, Shorts, thumbnails) are in out/dubai-upload-page/, which is git-ignored."""
import json, re, pathlib, shutil
here = pathlib.Path(__file__).parent
root = here.parents[2]
desc = (here.parent / "description.txt").read_text().strip()
chapters = re.findall(r"^(\d+:\d\d) (.+)$", desc.split("CHAPTERS", 1)[1].split("SOURCES", 1)[0], re.M)
parts = len(list((root / "out/dubai-upload-page").glob("video-*.mp4")))
data = {
  "titles": ["Dubai Charges No Income Tax. So Who's Paying?", "Dubai Has No Income Tax. Here's Who Pays Instead.", "How Dubai Pays for Everything Without Taxing Your Salary."],
  "description": desc,
  "chapters": chapters,
  "tags": "Dubai, Dubai tax, no income tax, UAE, Burj Khalifa, Abu Dhabi, tax free, economics, money",
  "videoParts": parts,
  "thumbs": [
    {"file": "test-3-not-oil.jpg", "name": "Not oil", "alt": "An empty rusty oil barrel on the sand in front of the Dubai skyline, with the words NOT OIL", "idea": "An empty oil barrel in front of Dubai. It says the money isn't coming from where you'd guess (oil is about 4% of the budget), so you want to know what is.", "mine": True},
    {"file": "test-2-renamed.jpg", "name": "Renamed", "alt": "Burj Khalifa at dusk, the words BURJ DUBAI crossed out in red, KHALIFA below", "idea": "The tower's first name crossed out. Why would the world's tallest building change its name on opening day?"},
    {"file": "test-1-your-bill.jpg", "name": "Your bill", "alt": "A long till receipt unrolling over the Dubai skyline, with the words YOUR BILL", "idea": "A receipt as long as a skyscraper. It says the cost lands on you, without saying how."}
  ],
  "feed": [
    {"file": "feed-norway.jpg", "title": "Norway's $2.3 Trillion Vs Britain's Nothing"},
    {"file": "DUBAI", "title": "Dubai Charges No Income Tax. So Who's Paying?"},
    {"file": "feed-america.jpg", "title": "America's Infinite Money Glitch"}
  ],

  "shorts": [
    {"file": "short-burj.mp4", "save": "dubai-short-1-burj.mp4", "when": "Today, with the video", "len": "48 seconds · the strongest",
     "title": "The World's Tallest Building Changed Its Name on Opening Day",
     "desc": "In 2009 Dubai couldn't pay its bills. Three weeks after Abu Dhabi stepped in, Burj Dubai opened with a new name. The full story of who pays for Dubai is on the channel. #Shorts #Dubai #BurjKhalifa"},
    {"file": "short-bill.mp4", "save": "dubai-short-2-bill.mp4", "when": "Two or three days later", "len": "39 seconds · loops",
     "title": "Dubai Has No Income Tax. Here's What It Charges You Instead",
     "desc": "No income tax, but a fee for almost everything else. Figures from Dubai's own budget law and government sites. The full story is on the channel. #Shorts #Dubai #Tax"},
    {"file": "short-oil.mp4", "save": "dubai-short-3-oil.mp4", "when": "Two or three days after that", "len": "43 seconds",
     "title": "Dubai Isn't Rich Because of Oil",
     "desc": "Only about 4% of Dubai's budget was expected to come from oil. Here's where the rest comes from. Source: Dubai's budget law (Law No. 20 of 2023). The full story is on the channel. #Shorts #Dubai #Oil"},
  ],
}
html = (here / "template.html").read_text().replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("<", "\\u003c"))
page = root / "out/dubai-upload-page"
# thumbnails: the three test options, plus Norway and America for the phone-feed preview
from PIL import Image
for t in data["thumbs"]:
    shutil.copy(root / "out/dubai-tax-thumbnails" / t["file"], page / t["file"])
for src, dst in [("out/norway-fund-thumbnails/thumbnail-D-chatgpt.jpg", "feed-norway.jpg"),
                 ("out/america-debt-thumbnails/thumbnail-A-capitol.jpg", "feed-america.jpg")]:
    Image.open(root / src).convert("RGB").resize((640, 360), Image.LANCZOS).save(page / dst, quality=85)
for old in page.glob("thumbnail-*.jpg"):
    old.unlink()
(page / "index.html").write_text(html)
print("ok", parts, "video parts,", len(chapters), "chapters")
