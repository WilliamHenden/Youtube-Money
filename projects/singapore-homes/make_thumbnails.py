"""Singapore thumbnails (22 December 2026): three ideas for Test & Compare, each hooking without the title (docs/05).
Backgrounds: gpt-image-2 via the ElevenLabs connector, in out/singapore-homes-thumbnails/backgrounds/ (the clock is part of the first one:
three fifths of the ring lit = 60 of 99 years used, 39 left; fact row 26). Words added here in Inter Display Black, the channel look.
The first set, on the video's own photos, is in out/singapore-homes-thumbnails/old/."""
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / 'out/singapore-homes-thumbnails'
F = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
W, Y, R = '#ffffff', '#ffc20e', '#d81e22'
def font(s): return ImageFont.truetype(F, s)
def words(img, x, y, text, f, fill, anchor='la'):
    sw = max(8, f.size // 14)
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    d.text((x + 8, y + 12), text, font=f, fill=(0, 0, 0, 200), anchor=anchor, stroke_width=sw, stroke_fill=(0, 0, 0, 200))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    ImageDraw.Draw(img).text((x, y), text, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill='black')
def base(n, contrast=1.08, color=1.08):
    im = Image.open(OUT / 'backgrounds' / f'{n}.jpg').convert('RGB').resize((1280, 720), Image.LANCZOS)
    im = ImageEnhance.Contrast(im).enhance(contrast); im = ImageEnhance.Color(im).enhance(color)
    return im.convert('RGBA')

# 1: 99 YEARS. Lit towers at dusk, the lease clock with 39 years left.
im = base('towers-clock')
words(im, 50, 90, '99', font(350), Y); words(im, 56, 455, 'YEARS', font(165), W)
im.convert('RGB').save(OUT / 'test-1-99-years.jpg', quality=92)

# 2: 9 IN 10 OWN. Colourful flats at sunset... for now.
im = base('colour-flats')
words(im, 44, 50, '9 IN 10', font(200), W); words(im, 48, 250, 'OWN', font(240), Y)
tag = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(tag)  # red letters were lost against the sunset at 168 px
d.rounded_rectangle((48, 545, 584, 685), 22, fill=R); d.text((316, 615), 'FOR NOW', font=font(104), fill=W, anchor='mm')
shadow = Image.new('RGBA', im.size, (0, 0, 0, 0)); shadow.paste((0, 0, 0, 220), (0, 0), tag.split()[3])
im.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(10)), (5, 10)); im.alpha_composite(tag)
im.convert('RGB').save(OUT / 'test-2-9-in-10.jpg', quality=92)

# 3: EXPIRY DATE. An old block at sunset, with a solid red stamp (a red outline disappears against the red sky).
im = base('old-estate')
st = Image.new('RGBA', (900, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(st)
d.rounded_rectangle((0, 0, 899, 259), 30, fill=R)
d.rounded_rectangle((16, 16, 883, 243), 20, outline=W, width=9)
d.text((450, 130), 'EXPIRY DATE', font=font(126), fill=W, anchor='mm')
st = st.rotate(7, expand=True, resample=Image.BICUBIC)
sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.alpha_composite(st, (1280 - st.width - 20, 335))
shadow = Image.new('RGBA', im.size, (0, 0, 0, 0)); shadow.paste((0, 0, 0, 230), (0, 0), sh.split()[3])
im.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(12)), (6, 12)); im.alpha_composite(sh)
words(im, 1235, 30, 'YOUR HOME', font(140), W, anchor='ra'); words(im, 1235, 190, 'HAS AN', font(110), W, anchor='ra')
im.convert('RGB').save(OUT / 'test-3-expiry.jpg', quality=92)

# phone-size check: each at 360 and 168 wide, as in a feed
names = ['test-1-99-years', 'test-2-9-in-10', 'test-3-expiry']
sheet = Image.new('RGB', (3 * 380 + 20, 340), '#0f0f0f')
for i, n in enumerate(names):
    t = Image.open(OUT / f'{n}.jpg')
    sheet.paste(t.resize((360, 202), Image.LANCZOS), (20 + i * 380, 10)); sheet.paste(t.resize((168, 94), Image.LANCZOS), (20 + i * 380, 230))
sheet.save(OUT / 'phone-size-check.jpg', quality=92)

# side by side with the earlier videos' thumbnails, in the same feed
rows = [('SINGAPORE (new)', [OUT / f'{n}.jpg' for n in names]),
        ('DUBAI', [ROOT / 'out/dubai-tax-thumbnails' / f for f in ('test-1-your-bill.jpg', 'test-2-renamed.jpg', 'test-3-not-oil.jpg')]),
        ('AMERICA', [ROOT / 'out/america-debt-thumbnails' / f for f in ('thumbnail-A-capitol.jpg', 'thumbnail-B-glitch-tunnel.jpg', 'thumbnail-C-glitch-fan.jpg')])]
sheet = Image.new('RGB', (3 * 500 + 20, 3 * 325 + 10), '#0f0f0f'); d = ImageDraw.Draw(sheet)
for r, (label, files) in enumerate(rows):
    d.text((20, 10 + r * 325), label, font=font(22), fill='#cccccc')
    for c, f in enumerate(files):
        sheet.paste(Image.open(f).convert('RGB').resize((480, 270), Image.LANCZOS), (20 + c * 500, 42 + r * 325))
sheet.save(OUT / 'compare-with-earlier.jpg', quality=90)
