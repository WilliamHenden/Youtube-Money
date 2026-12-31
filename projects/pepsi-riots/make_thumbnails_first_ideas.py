"""Pepsi Riots thumbnail ideas (30 December 2026): three samples for the owner to choose a direction from, not final.
Free Pixabay photos and a drawn cap (make_cap.cjs), so no credits used. No Pepsi logo. Words in Inter Display Black, as on the other videos."""
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps, ImageChops
ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / 'out/pepsi-riots-thumbnails'; PH = ROOT / 'projects/pepsi-riots/photos'
F = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
W, Y, R = '#ffffff', '#ffc20e', '#d81e22'
def font(s): return ImageFont.truetype(F, s)
def words(img, x, y, text, f, fill, anchor='la'):
    sw = max(8, f.size // 14)
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((x + 8, y + 12), text, font=f, fill=(0, 0, 0, 200), anchor=anchor, stroke_width=sw, stroke_fill=(0, 0, 0, 200))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    ImageDraw.Draw(img).text((x, y), text, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill='black')
def cover(name, zoom=1.0, cx=.5, cy=.5):
    im = Image.open(PH / f'{name}.jpg').convert('RGB')
    s = max(1280 / im.width, 720 / im.height) * zoom
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = round((im.width - 1280) * cx), round((im.height - 720) * cy)
    return im.crop((x, y, x + 1280, y + 720))
def cap(img, x, y, size, rot=-8, shadow=.75):
    c = Image.open(OUT / 'cap-349.png').convert('RGBA').rotate(-rot, resample=Image.BICUBIC).resize((size, size), Image.LANCZOS)
    s = Image.new('RGBA', img.size, (0, 0, 0, 0)); k = Image.new('RGBA', c.size, (0, 0, 0, 255)); k.putalpha(c.split()[3].point(lambda v: int(v * shadow)))
    s.alpha_composite(k, (max(0, x - size // 2 + 14), max(0, y - size // 2 + 24))) if x - size // 2 + 14 >= 0 else s.paste(k, (x - size // 2 + 14, y - size // 2 + 24), k)
    img.alpha_composite(s.filter(ImageFilter.GaussianBlur(20)))
    l = Image.new('RGBA', img.size, (0, 0, 0, 0)); l.paste(c, (x - size // 2, y - size // 2), c); img.alpha_composite(l)

# A: the owner's idea. A burning vehicle at night, the winning cap in front, YOU WON!
im = ImageEnhance.Color(cover('thumb-burning-car', 1.0, .5, .5)).enhance(1.12).convert('RGBA')
cap(im, 985, 385, 540, 8); words(im, 44, 95, 'YOU', font(238), W); words(im, 44, 345, 'WON!', font(238), Y)
im.convert('RGB').save(OUT / 'idea-A-you-won.jpg', quality=92)

# B: the cap in someone's hand, fire behind. DEADLY JACKPOT
h0 = Image.open(PH / 'thumb-hand-cap.jpg').convert('L'); h0 = h0.resize((round(h0.width * 1.12), round(h0.height * 1.12)), Image.LANCZOS)
g = Image.new('L', (1280, 720), 0); g.paste(h0, (930 - 671, 425 - 605))
flood = g.point(lambda v: 0 if v < 9 else 255).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(15)).filter(ImageFilter.GaussianBlur(4))
skin = ImageOps.colorize(g, '#120603', '#ffd9ae', mid='#a4592f').convert('RGB')
bg = cover('thumb-burning-car', 1.0, .5, .5).filter(ImageFilter.GaussianBlur(5))
im = Image.composite(skin, bg, flood).convert('RGBA')
dark = Image.linear_gradient('L').rotate(-90).resize((1280, 720)).point(lambda v: int(v * .6)); im = Image.composite(Image.new('RGBA', im.size, '#0a0402'), im, dark)
cap(im, 930, 420, 400, 12)
words(im, 40, 130, 'DEADLY', font(178), Y); words(im, 40, 330, 'JACKPOT', font(150), W)
im.convert('RGB').save(OUT / 'idea-B-hand.jpg', quality=92)

# C: the screen buried in winning caps. 800,000 WINNERS
import random; random.seed(5)
im = Image.new('RGBA', (1280, 720), '#1a0e05'); pts = [(x + random.randint(-38, 38), y + random.randint(-30, 30)) for y in range(0, 800, 98) for x in range(0, 1380, 112)]; random.shuffle(pts)
for x, y in pts: cap(im, x, y, random.randint(165, 215), random.randint(-40, 40), .6)
v = Image.new('L', (1280, 720), 0); ImageDraw.Draw(v).rectangle((0, 190, 1280, 560), fill=205); v = v.filter(ImageFilter.GaussianBlur(70))
im = Image.composite(Image.new('RGBA', im.size, '#0a0502'), im, v)
words(im, 640, 285, '800,000', font(270), Y, 'mm'); words(im, 640, 500, 'WINNERS', font(200), W, 'mm')
im.convert('RGB').save(OUT / 'idea-C-800000.jpg', quality=92)

names = ['idea-A-you-won', 'idea-B-hand', 'idea-C-800000']
sheet = Image.new('RGB', (3 * 380 + 20, 340), '#0f0f0f')
for i, n in enumerate(names):
    t = Image.open(OUT / f'{n}.jpg'); sheet.paste(t.resize((360, 202), Image.LANCZOS), (20 + i * 380, 10)); sheet.paste(t.resize((168, 94), Image.LANCZOS), (20 + i * 380, 230))
sheet.save(OUT / 'phone-size-check.jpg', quality=92)
