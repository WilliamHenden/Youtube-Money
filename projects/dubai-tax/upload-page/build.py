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
    {"file": "thumbnail-A-you-are.jpg", "name": "A", "alt": "Dubai skyline at dusk with the words YOU ARE.", "idea": "the skyline at dusk, “YOU ARE.” It answers the title's question."},
    {"file": "thumbnail-B-the-catch.jpg", "name": "B", "alt": "A receipt unrolling from Burj Khalifa with THE CATCH", "idea": "a receipt unrolling from Burj Khalifa, “THE CATCH”."},
    {"file": "thumbnail-C-zero.jpg", "name": "C", "alt": "Burj Khalifa with a gold 0% and a red question mark", "idea": "Burj Khalifa, a gold “0%” and a red question mark."},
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
(root / "out/dubai-upload-page/index.html").write_text(html)
print("ok", parts, "video parts,", len(chapters), "chapters")
