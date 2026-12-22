"""Singapore thumbnails (22 December 2026): three ideas for Test & Compare, each hooking without the title (docs/05).
Backgrounds are the video's own Pixabay photos (projects/singapore-homes/photos). Words in Inter Display Black, the channel look."""
import math, pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
ROOT = pathlib.Path(__file__).resolve().parents[2]
PH = ROOT / 'projects/singapore-homes/photos'
OUT = ROOT / 'out/singapore-homes-thumbnails'; OUT.mkdir(parents=True, exist_ok=True)
F = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
W, Y, R = '#ffffff', '#ffc20e', '#e5383b'
def font(s): return ImageFont.truetype(F, s)
def words(img, x, y, text, f, fill, anchor='la'):
    sw = max(8, f.size // 14)
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    d.text((x + 8, y + 12), text, font=f, fill=(0, 0, 0, 200), anchor=anchor, stroke_width=sw, stroke_fill=(0, 0, 0, 200))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    ImageDraw.Draw(img).text((x, y), text, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill='black')
def base(n, crop=None, contrast=1.15, color=1.1, dark=1.0):
    im = Image.open(PH / f'{n}.jpg').convert('RGB')
    if crop: im = im.crop(crop)
    w, h = im.size; th = int(w * 9 / 16)
    if th <= h: im = im.crop((0, (h - th) // 2, w, (h - th) // 2 + th))
    im = im.resize((1280, 720), Image.LANCZOS)
    im = ImageEnhance.Contrast(im).enhance(contrast); im = ImageEnhance.Color(im).enhance(color); im = ImageEnhance.Brightness(im).enhance(dark)
    return im.convert('RGBA')
def side_shade(img, left=True, alpha=170, width=0.6):
    g = Image.new('L', (1280, 1))
    for x in range(1280):
        f = x / (1280 * width) if left else (1280 - x) / (1280 * width)
        g.putpixel((x, 0), int(alpha * max(0, 1 - f)))
    sh = Image.new('RGBA', img.size, (0, 0, 0, 255)); sh.putalpha(g.resize(img.size)); img.alpha_composite(sh)
def clock(img, cx, cy, r, frac, width=46, red_at=0.8):
    """The lease clock from the video: dark dial, yellow arc for the years used, red for the last stretch."""
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    d.ellipse((cx - r - 30, cy - r - 30 + 18, cx + r + 30, cy + r + 30 + 18), fill=(0, 0, 0, 170))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(img)
    d.ellipse((cx - r - 22, cy - r - 22, cx + r + 22, cy + r + 22), fill='#0b1524')
    box = (cx - r, cy - r, cx + r, cy + r)
    d.arc(box, 0, 360, fill='#243247', width=width)
    used = 360 * frac; red_from = 360 * red_at
    d.arc(box, -90, -90 + min(used, red_from), fill=Y, width=width)
    if used > red_from: d.arc(box, -90 + red_from, -90 + used, fill=R, width=width)
    a = math.radians(-90 + used); hx, hy = cx + (r - width / 2) * math.cos(a), cy + (r - width / 2) * math.sin(a)
    d.ellipse((hx - 30, hy - 30, hx + 30, hy + 30), fill='#f4ecd8', outline='#0a121e', width=7)
    for i in range(12):
        a = math.radians(i * 30); d.line((cx + (r - 70) * math.cos(a), cy + (r - 70) * math.sin(a), cx + (r - 92) * math.cos(a), cy + (r - 92) * math.sin(a)), fill='#5b6b82', width=6)

# A: 99 YEARS. Grey towers, the lease clock almost run out.
im = base('hdb-3', contrast=1.2, color=0.85, dark=0.8); side_shade(im, True, 200, 0.65)
clock(im, 930, 360, 220, 0.61, red_at=0.45)  # 39 years left: the oldest flats on sale (fact row 26)
ImageDraw.Draw(im).text((930, 360), '39', font=font(150), fill=Y, anchor='mm', stroke_width=6, stroke_fill='#0b1524')
ImageDraw.Draw(im).text((930, 455), 'YEARS LEFT', font=font(34), fill='#c9d3e0', anchor='mm')
words(im, 50, 120, '99', font(330), Y); words(im, 56, 470, 'YEARS', font(150), W)
im.convert('RGB').save(OUT / 'test-1-99-years.jpg', quality=92)

# B: 9 IN 10 OWN, bright colourful flats... for now.
im = base('hdb-skyline', contrast=1.1, color=1.2); side_shade(im, True, 190, 0.7)
words(im, 50, 60, '9 IN 10', font(230), W); words(im, 56, 300, 'OWN', font(230), Y)
words(im, 60, 560, 'FOR NOW', font(96), R)
im.convert('RGB').save(OUT / 'test-2-9-in-10.jpg', quality=92)

# C: EXPIRY DATE on an older estate, with a red stamp.
im = base('hdb-old', contrast=1.15, color=0.95, dark=0.85); side_shade(im, False, 170, 0.7)
st = Image.new('RGBA', (900, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(st)
d.rounded_rectangle((10, 10, 890, 250), 26, outline=R, width=18)
d.text((450, 132), 'EXPIRY DATE', font=font(128), fill=R, anchor='mm')
st = st.rotate(8, expand=True, resample=Image.BICUBIC)
sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.alpha_composite(st, (330, 330))
shadow = Image.new('RGBA', im.size, (0, 0, 0, 0)); shadow.paste((0, 0, 0, 200), (0, 0), sh.split()[3])
im.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(8)), (6, 10)); im.alpha_composite(sh)
words(im, 1230, 40, 'YOUR HOME', font(140), W, anchor='ra'); words(im, 1230, 200, 'HAS AN', font(110), W, anchor='ra')
im.convert('RGB').save(OUT / 'test-3-expiry.jpg', quality=92)

# phone-size check: each at 360 and 168 wide, as in a feed
names = ['test-1-99-years', 'test-2-9-in-10', 'test-3-expiry']
sheet = Image.new('RGB', (3 * 380 + 20, 340), '#0f0f0f')
for i, n in enumerate(names):
    t = Image.open(OUT / f'{n}.jpg')
    sheet.paste(t.resize((360, 202), Image.LANCZOS), (20 + i * 380, 10)); sheet.paste(t.resize((168, 94), Image.LANCZOS), (20 + i * 380, 230))
sheet.save(OUT / 'phone-size-check.jpg')
