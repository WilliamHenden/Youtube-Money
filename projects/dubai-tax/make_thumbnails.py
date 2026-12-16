"""Dubai thumbnail testers (16 December 2026). Backgrounds: gpt-image-2 via ElevenLabs, in out/dubai-tax-thumbnails/backgrounds/. Words added here in Inter Display Black, the channel look."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import pathlib
ROOT=pathlib.Path(__file__).resolve().parents[2]
D=str(ROOT/'out/dubai-tax-thumbnails/backgrounds')
OUT=str(ROOT/'out/dubai-tax-thumbnails')
F='/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
W,Y='#ffffff','#ffc20e'
def font(s): return ImageFont.truetype(F,s)
def fit(text,maxw,start):
    s=start
    while font(s).getbbox(text)[2]>maxw: s-=4
    return font(s)
def words(img,x,y,text,f,fill,anchor='la',sw=None):
    sw=sw or max(8,f.size//14)
    sh=Image.new('RGBA',img.size,(0,0,0,0)); d=ImageDraw.Draw(sh)
    d.text((x+8,y+12),text,font=f,fill=(0,0,0,200),anchor=anchor,stroke_width=sw,stroke_fill=(0,0,0,200))
    sh=sh.filter(ImageFilter.GaussianBlur(10)); img.alpha_composite(sh)
    d=ImageDraw.Draw(img); d.text((x,y),text,font=f,fill=fill,anchor=anchor,stroke_width=sw,stroke_fill='black')
    return d.textbbox((x,y),text,font=f,anchor=anchor,stroke_width=sw)
def base(n,contrast=1.12):
    im=Image.open(f'{D}/{n}.jpg').convert('RGB').resize((1280,720))
    im=ImageEnhance.Contrast(im).enhance(contrast); im=ImageEnhance.Color(im).enhance(1.1)
    return im.convert('RGBA')
def vignette(img,top=0.0,alpha=150):
    g=Image.new('L',(1,720))
    for yy in range(720): g.putpixel((0,yy),int(alpha*max(0,1-yy/(720*0.45)))) if top else None
    sh=Image.new('RGBA',img.size,(0,0,0,0)); sh.putalpha(g.resize(img.size)); img.alpha_composite(sh)

# 1 receipt: YOUR BILL
im=base('receipt'); vignette(im,1,140)
f=font(190); words(im,48,30,'YOUR',f,W); words(im,48,215,'BILL',font(230),Y)
im.convert('RGB').save(f'{OUT}/test-1-your-bill.jpg',quality=92)

# 2 burj: BURJ DUBAI struck, KHALIFA
im=base('burj',1.08)
f=fit('BURJ DUBAI',820,180); sw=f.size//14
words(im,40,60,'BURJ DUBAI',f,W)
ink=ImageDraw.Draw(im).textbbox((40,60),'BURJ DUBAI',font=f,anchor='la')
cap=f.getbbox('B',anchor='ls'); base_y=60+f.getmetrics()[0]; my=base_y+cap[1]//2
x0,x1=ink[0]-14,ink[2]+14
sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).line([(x0,my+6),(x1,my-6)],fill=(0,0,0,255),width=26); im.alpha_composite(sh)
ImageDraw.Draw(im).line([(x0+3,my+5),(x1-3,my-5)],fill='#e4002b',width=14)
f2=fit('KHALIFA',800,220); words(im,40,base_y+40,'KHALIFA',f2,Y)
im.convert('RGB').save(f'{OUT}/test-2-renamed.jpg',quality=92)

# 3 barrel: NOT OIL
im=base('barrel'); vignette(im,1,130)
f=font(230); b=words(im,640,20,'NOT OIL',f,W,anchor='ma')
# recolour NOT in yellow
fw=font(230); words(im,b[0]+fw.size//14,20,'NOT',f,Y,anchor='la')
im.convert('RGB').save(f'{OUT}/test-3-not-oil.jpg',quality=92)

# phone-size check sheet: each at 360 and 168 wide
names=['test-1-your-bill','test-2-renamed','test-3-not-oil']
sheet=Image.new('RGB',(3*380+20,220+120),'#0f0f0f')
for i,n in enumerate(names):
    t=Image.open(f'{OUT}/{n}.jpg')
    sheet.paste(t.resize((360,202),Image.LANCZOS),(20+i*380,10))
    sheet.paste(t.resize((168,94),Image.LANCZOS),(20+i*380,230))
sheet.save(f'{OUT}/phone-size-check.jpg')
