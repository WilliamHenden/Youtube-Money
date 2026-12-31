"""Pepsi thumbnails, second set (31 December 2026). The owner didn't love the first set (out/pepsi-riots-thumbnails/old/): these
follow the America, Dubai and Singapore look, a cinematic dusk scene with one subject and huge white and yellow words.
Backgrounds: gpt-image-2 through the ElevenLabs connector (92 credits each), in out/pepsi-riots-thumbnails/backgrounds/. They are
plainly symbolic (a giant cap in the sky, a wave of caps), not pictures of the real riots. No Pepsi logo."""
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / 'out/pepsi-riots-thumbnails'
F = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
W, Y, R = '#ffffff', '#ffc20e', '#d81e22'
def font(s): return ImageFont.truetype(F, s)
def words(img, x, y, text, f, fill, anchor='la'):
    sw = max(8, f.size // 14)
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    d.text((x + 8, y + 12), text, font=f, fill=(0, 0, 0, 200), anchor=anchor, stroke_width=sw, stroke_fill=(0, 0, 0, 200))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    ImageDraw.Draw(img).text((x, y), text, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill='black')
def base(n, contrast=1.08, color=1.08, light=1.0):
    im = Image.open(OUT / 'backgrounds' / f'{n}.jpg').convert('RGB').resize((1280, 720), Image.LANCZOS)
    im = ImageEnhance.Brightness(im).enhance(light)
    im = ImageEnhance.Contrast(im).enhance(contrast); im = ImageEnhance.Color(im).enhance(color)
    return im.convert('RGBA')

im = base('sky-cap', light=1.1)
words(im, 44, 30, '$32', font(300), Y); words(im, 50, 335, 'BILLION', font(158), W); words(im, 50, 510, 'MISTAKE', font(152), W)
im.convert('RGB').save(OUT / 'test-1-32-billion.jpg', quality=92)

im = base('fire-cap', light=1.2)
words(im, 50, 115, 'YOU', font(272), W); words(im, 46, 380, 'WON!', font(272), Y)
im.convert('RGB').save(OUT / 'test-2-you-won.jpg', quality=92)

im = base('wave', light=1.08)
words(im, 40, 50, '800,000', font(212), Y); words(im, 46, 275, 'WINNERS', font(166), W)
im.convert('RGB').save(OUT / 'test-3-800000.jpg', quality=92)

names = ['test-1-32-billion', 'test-2-you-won', 'test-3-800000']
sheet = Image.new('RGB', (3 * 380 + 20, 340), '#0f0f0f')
for i, n in enumerate(names):
    t = Image.open(OUT / f'{n}.jpg')
    sheet.paste(t.resize((360, 202), Image.LANCZOS), (20 + i * 380, 10)); sheet.paste(t.resize((168, 94), Image.LANCZOS), (20 + i * 380, 230))
sheet.save(OUT / 'phone-size-check.jpg', quality=92)

earlier = [ROOT / 'out/america-debt-thumbnails/thumbnail-A-capitol.jpg', ROOT / 'out/dubai-tax-thumbnails/test-1-your-bill.jpg', ROOT / 'out/singapore-homes-thumbnails/test-1-99-years.jpg']
sheet = Image.new('RGB', (3 * 500 + 20, 2 * 325 + 10), '#0f0f0f'); d = ImageDraw.Draw(sheet)
for r, (label, files) in enumerate([('PEPSI (new): 1, 2, 3', [OUT / f'{n}.jpg' for n in names]), ('EARLIER VIDEOS', earlier)]):
    d.text((20, 10 + r * 325), label, font=font(22), fill='#cccccc')
    for c, f in enumerate(files):
        sheet.paste(Image.open(f).convert('RGB').resize((480, 270), Image.LANCZOS), (20 + c * 500, 42 + r * 325))
sheet.save(OUT / 'compare-with-earlier.jpg', quality=92)
