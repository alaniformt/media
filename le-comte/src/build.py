#!/usr/bin/env python3
"""Build Le Comte de Croix-Rousse: flip-book site, scroll page, PDF and video.

Usage (from the le-comte folder):  python3 src/build.py [site|pdf|video|all]
To add the handover photos, replace site/img/home-together.jpg and
site/img/home-family.jpg (any size, landscape or portrait), then run `all`.
"""
import json, html, os, re, sys, subprocess, textwrap, hashlib
from PIL import Image, ImageFilter, ImageDraw, ImageFont, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site'); IMG = os.path.join(SITE, 'img')
BUILD = os.path.join(ROOT, '.build')
D = json.load(open(os.path.join(ROOT, 'src', 'story.json')))
e = html.escape
PDF_NAME, MP4_NAME = 'Le-Comte-de-Croix-Rousse.pdf', 'Le-Comte-de-Croix-Rousse.mp4'

def pages():
    """Yield (kind, data) in reading order."""
    for ch in D['chapters']:
        a, b = ch['title'].split(': ', 1)
        yield 'chapter', (a, b, ch['pages'][0][0])
        for p in ch['pages']:
            yield 'page', (p[0], p[1], p[2] if len(p) > 2 else '')
    yield 'chapter', ('The End of the Beginning', 'Home', D['ending_pages'][-1][0])
    for p in D['ending_pages']:
        yield 'page', (p[0], p[1], '')

def norm_images():
    """Fix orientation/size of the handover photos if they were dropped in raw."""
    for n in ('home-together', 'home-family'):
        f = os.path.join(IMG, n + '.jpg')
        im = Image.open(f)
        if max(im.size) > 1400 or (im.getexif() or {}).get(274, 1) != 1:
            im = ImageOps.exif_transpose(im).convert('RGB'); im.thumbnail((1400, 1400)); im.save(f, quality=85)

# ---------------- website ----------------

def build_site():
    v = hashlib.md5(b''.join(open(os.path.join(IMG, n + '.jpg'), 'rb').read() for n in ('home-together', 'home-family'))).hexdigest()[:8]
    P = []
    P.append(f'<div class="page hard cover" data-density="hard"><div class="pc"><img class="cimg" src="img/{D["cover"]}.jpg" alt=""><div class="ctext"><div class="once">Il était une fois…</div><h1>Le Comte<br>de Croix-Rousse</h1><div class="csub">{e(D["subtitle"])}</div></div></div></div>')
    P.append(f'<div class="page"><div class="pc center"><div class="orn">❦</div><p class="ded">{e(D["dedication"]).replace(". With", ".<br><br>With")}</p><div class="orn">❦</div></div></div>')
    P.append(f'<div class="page"><div class="pc"><h3>Bonjour!</h3><p class="story intro">{e(D["intro"])}</p></div></div>')
    n = 0; scroll = []
    for kind, d in pages():
        if kind == 'chapter':
            a, b, first = d
            P.append(f'<div class="page"><div class="pc center"><div class="chn">{e(a)}</div><h2>{e(b)}</h2><div class="orn">❦</div></div></div>')
            P.append(f'<div class="page"><div class="pc center"><img class="vign" src="img/{first}.jpg?v={v}" alt=""></div></div>')
            scroll.append(f'<section class="chapter"><h2><small>{e(a)}</small><br>{e(b)}</h2></section>')
        else:
            pid, txt, where = d; n += 1
            q = f'?v={v}' if pid.startswith('home-') else ''
            P.append(f'<div class="page photo"><div class="pc"><img src="img/{pid}.jpg{q}" alt=""><div class="pn">{2*n-1}</div></div></div>')
            P.append(f'<div class="page"><div class="pc"><p class="story">{e(txt)}</p><div class="where">{e(where)}</div><div class="pn">{2*n}</div></div></div>')
            scroll.append(f'<article class="spage {"flip" if n % 2 == 0 else ""}"><figure><img src="img/{pid}.jpg{q}" alt="" loading="lazy"></figure><div class="text"><p>{e(txt)}</p><div class="where">{e(where)}</div></div></article>')
    P.append(f'<div class="page"><div class="pc center"><div class="fin">{e(D["fin"])}</div><div class="orn">❦</div></div></div>')
    P.append('<div class="page hard back" data-density="hard"><div class="pc center"><div class="orn">❦</div><p>Paris &amp; Lyon<br>December 2026</p><p class="small">A foster family’s gift to<br>Eileen &amp; Jarred</p></div></div>')
    head = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Le Comte de Croix-Rousse</title><meta property="og:title" content="Le Comte de Croix-Rousse"><meta property="og:description" content="{e(D['subtitle'])}"><meta property="og:image" content="img/{D['cover']}.jpg">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,700;1,9..144,400&family=Nunito:wght@400;600;700&display=swap" rel="stylesheet">'''
    flip = head + f'''<style>{FLIP_CSS}</style></head><body>
<div class="top">Swipe, click the corners, or use the arrow keys to turn the pages</div>
<div id="book">
{chr(10).join(P)}
</div>
<div class="bar"><button id="prev">‹ Back</button><span id="count"></span><button id="next">Next ›</button></div>
<div class="links"><a href="{MP4_NAME}">Watch the video</a> · <a href="{PDF_NAME}">Download the PDF</a> · <a href="scroll.html">Read as one long page</a></div>
<script src="page-flip.browser.js"></script>
<script>
const book=new St.PageFlip(document.getElementById('book'),{{width:520,height:700,size:'stretch',minWidth:280,maxWidth:900,minHeight:380,maxHeight:1200,maxShadowOpacity:0.5,showCover:true,mobileScrollSupport:false,flippingTime:900}});
book.loadFromHTML(document.querySelectorAll('.page'));window.book=book;
const c=document.getElementById('count'),N=book.getPageCount();
const upd=()=>c.textContent=(book.getCurrentPageIndex()+1)+' / '+N;upd();book.on('flip',upd);
document.getElementById('prev').onclick=()=>book.flipPrev();document.getElementById('next').onclick=()=>book.flipNext();
document.addEventListener('keydown',ev=>{{if(ev.key==='ArrowRight')book.flipNext();if(ev.key==='ArrowLeft')book.flipPrev();}});
</script></body></html>'''
    open(os.path.join(SITE, 'index.html'), 'w').write(flip)
    sc = head + f'''<style>{SCROLL_CSS}</style></head><body>
<header class="cover" style="background-image:linear-gradient(rgba(30,12,16,.35),rgba(30,12,16,.75)),url(img/{D['cover']}.jpg)"><div><div class="sub">Il était une fois…</div><h1>{e(D["title"])}</h1><div class="sub">{e(D["subtitle"])}</div><div class="ded">{e(D["dedication"])}</div><div class="scroll"><a href="index.html">Open the picture book</a> · scroll to read ↓</div></div></header>
<main><p class="intro">{e(D["intro"])}</p>
<section style="max-width:900px;margin:0 auto 3rem"><video controls preload="metadata" poster="img/{D['cover']}.jpg" style="width:100%;border-radius:8px"><source src="{MP4_NAME}?v={v}" type="video/mp4"></video></section>
{chr(10).join(scroll)}
<div class="fin">{e(D["fin"])}</div></main>
<footer><a href="index.html">Picture book</a> · <a href="{PDF_NAME}">PDF</a> · <a href="{MP4_NAME}">Video</a><br>Paris &amp; Lyon · December 2026</footer></body></html>'''
    open(os.path.join(SITE, 'scroll.html'), 'w').write(sc)
    print('site: index.html + scroll.html,', n, 'story pages')

FLIP_CSS = r''':root{--paper:#fbf6ec;--ink:#3b2a24;--wine:#7a2333;--gold:#c99a3c}
html,body{margin:0;height:100%}body{background:radial-gradient(circle at 50% 30%,#5a2a33,#22101a 70%);font-family:Nunito,system-ui,sans-serif;color:var(--ink);display:flex;flex-direction:column;align-items:center}
.top{color:#f6e3b8;font:italic 1rem Fraunces,serif;margin:14px 0 6px;text-align:center;opacity:.85}
#book{margin:6px auto;width:min(96vw,calc((100vh - 130px)*1.486))}@media (max-aspect-ratio:1/1){#book{width:min(94vw,calc((100vh - 130px)*0.743))}}
.page{background:var(--paper);box-shadow:inset 0 0 40px rgba(120,90,60,.12);overflow:hidden}.page.photo{background:#2a1a1e}
.pc{position:absolute;inset:0;padding:8% 9%;display:flex;flex-direction:column;justify-content:center}
.photo .pc{padding:6%;align-items:center}.photo img{max-width:100%;max-height:100%;width:auto;height:auto;border:8px solid #fff;box-sizing:border-box;background:#fff;box-shadow:0 6px 20px rgba(0,0,0,.4)}
.center{align-items:center;text-align:center}
.story{font:400 clamp(13px,2.05vmin,22px)/1.65 Fraunces,serif;margin:0}.intro{font-size:clamp(11px,1.75vmin,19px)}
.intro::first-letter{float:left;font-size:3.6em;line-height:.8;padding:.06em .08em 0 0;color:var(--wine);font-weight:700}
.where{margin-top:1.4em;font-size:clamp(10px,1.4vmin,14px);color:#8a7568;font-style:italic}
h2{font:700 clamp(22px,4.5vmin,46px)/1.15 Fraunces,serif;color:var(--wine);margin:.2em 0}h3{font:700 clamp(18px,3vmin,30px) Fraunces,serif;color:var(--wine);margin:0 0 .6em}
.chn{font:italic clamp(14px,2.2vmin,22px) Fraunces,serif;color:#8a7568}.orn{color:var(--gold);font-size:clamp(18px,3vmin,30px);margin:.5em}
.ded{font:italic clamp(14px,2.3vmin,24px)/1.6 Fraunces,serif}.vign{max-width:80%;max-height:70%;object-fit:cover;border-radius:50%;aspect-ratio:1;border:6px solid #fff;box-shadow:0 6px 20px rgba(60,30,20,.25)}
.pn{position:absolute;bottom:3%;left:0;right:0;text-align:center;font-size:11px;color:#a89484}.photo .pn{color:#c9b8a8}
.fin{font:italic 700 clamp(36px,7vmin,72px) Fraunces,serif;color:var(--wine)}
.cover{background:var(--wine)!important}.cover .pc{padding:0}.cimg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.55}
.ctext{position:relative;text-align:center;color:#fff;padding:0 8%;margin-top:auto;margin-bottom:12%}.ctext h1{font:700 clamp(26px,5.6vmin,58px)/1.05 Fraunces,serif;margin:.15em 0;text-shadow:0 2px 12px rgba(0,0,0,.6)}
.once,.csub{font:italic clamp(13px,2.2vmin,22px) Fraunces,serif;color:#f6e3b8;text-shadow:0 1px 8px rgba(0,0,0,.7)}
.back{background:var(--wine)!important;color:#f6e3b8}.back p{font:italic clamp(16px,2.6vmin,26px)/1.5 Fraunces,serif}.back .small{font-size:clamp(12px,1.8vmin,18px);opacity:.85}
.bar{position:relative;z-index:50;display:flex;gap:14px;align-items:center;margin:10px 0 6px}.bar button{background:#f6e3b8;color:var(--wine);border:0;border-radius:999px;padding:10px 22px;font:700 16px Nunito;cursor:pointer}.bar span{color:#f6e3b8;font-size:14px;min-width:90px;text-align:center}
.links{position:relative;z-index:50;color:#d9c2a0;font-size:14px;margin:8px 0 22px;text-align:center}.links a{color:#f6e3b8}'''

SCROLL_CSS = r''':root{--paper:#fbf6ec;--ink:#3b2a24;--wine:#7a2333;--gold:#c99a3c;--muted:#7d6b60}*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:18px/1.65 Nunito,system-ui,sans-serif}
header.cover{min-height:100vh;display:grid;place-items:center;text-align:center;padding:2rem;background-size:cover;background-position:center;color:#fff}
.cover h1{font:700 clamp(2.4rem,7vw,5rem)/1.05 Fraunces,serif;margin:.2em 0}.cover .sub{font:italic clamp(1.1rem,3vw,1.6rem) Fraunces,serif;color:#f6e3b8}.cover .ded{margin-top:2rem;opacity:.9}.scroll{margin-top:3rem;font-size:.95rem}.scroll a{color:#f6e3b8}
main{max-width:1100px;margin:0 auto;padding:3rem 1.25rem}.intro{max-width:720px;margin:2rem auto 4rem;font:1.25rem/1.75 Fraunces,serif}.intro::first-letter{float:left;font-size:4.2em;line-height:.8;padding:.08em .1em 0 0;color:var(--wine);font-weight:700}
.chapter h2{font:700 clamp(1.6rem,4vw,2.4rem) Fraunces,serif;color:var(--wine);text-align:center;margin:5rem 0 2.5rem}.chapter small{font:italic 400 .6em Fraunces,serif;color:var(--muted)}.chapter h2::after{content:"❦";display:block;color:var(--gold);font-size:1.4rem}
.spage{display:grid;grid-template-columns:1.1fr 1fr;gap:2.5rem;align-items:center;margin:0 0 4.5rem}.spage.flip figure{order:2}
figure{margin:0;background:#fff;padding:12px 12px 16px;border-radius:6px;box-shadow:0 10px 30px rgba(60,30,20,.18);transform:rotate(-1.2deg)}.flip figure{transform:rotate(1.2deg)}figure img{width:100%;max-height:78vh;object-fit:contain;display:block}
.text p{font:1.3rem/1.7 Fraunces,serif;margin:0 0 1rem}.where{font-size:.9rem;color:var(--muted)}.fin{font:italic 700 3rem Fraunces,serif;color:var(--wine);text-align:center;margin:2rem 0 4rem}
footer{text-align:center;color:var(--muted);font-size:.9rem;padding:2rem 1rem 3rem;border-top:1px solid #e6dccb}footer a{color:var(--wine)}
@media (max-width:760px){.spage{grid-template-columns:1fr;gap:1.25rem}.spage.flip figure{order:0}}'''

# ---------------- PDF ----------------
def build_pdf():
    from reportlab.lib.pagesizes import landscape, letter
    from reportlab.pdfgen import canvas
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import Paragraph, Frame
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.utils import ImageReader
    pdfmetrics.registerFont(TTFont('Serif', '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'))
    pdfmetrics.registerFont(TTFont('SerifB', '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'))
    pdfmetrics.registerFont(TTFont('SerifI', '/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf'))
    W, H = landscape(letter); PAPER = (0.984, 0.965, 0.925); WINE = (0.48, 0.14, 0.2); INK = (0.23, 0.16, 0.14)
    c = canvas.Canvas(os.path.join(SITE, PDF_NAME), pagesize=(W, H)); c.setTitle(D['title'])
    body = ParagraphStyle('b', fontName='Serif', fontSize=15, leading=23, textColor=INK)
    small = ParagraphStyle('s', fontName='SerifI', fontSize=11, leading=14, textColor=(0.45, 0.38, 0.34))
    def bg(): c.setFillColorRGB(*PAPER); c.rect(0, 0, W, H, fill=1, stroke=0)
    def photo(pid, x, y, w, h):
        ir = ImageReader(os.path.join(IMG, pid + '.jpg')); iw, ih = ir.getSize(); s = min(w/iw, h/ih); dw, dh = iw*s, ih*s
        px, py = x+(w-dw)/2, y+(h-dh)/2
        c.setFillColorRGB(1, 1, 1); c.rect(px-8, py-8, dw+16, dh+16, fill=1, stroke=0); c.drawImage(ir, px, py, dw, dh)
    clean = lambda t: t.replace('❤️', '♥')
    bg(); photo(D['cover'], W*0.52, 60, W*0.42, H-120)
    c.setFillColorRGB(*WINE); c.setFont('SerifI', 18); c.drawString(50, H-150, 'Il était une fois…')
    c.setFont('SerifB', 36); c.drawString(50, H-200, 'Le Comte'); c.drawString(50, H-245, 'de Croix-Rousse')
    Frame(46, H-360, W*0.44, 90, showBoundary=0).addFromList([Paragraph(D['subtitle'], ParagraphStyle('t', fontName='SerifI', fontSize=17, leading=22, textColor=INK))], c)
    Frame(50, 60, W*0.42, 150, showBoundary=0).addFromList([Paragraph(D['dedication'], small)], c); c.showPage()
    bg(); c.setFillColorRGB(*WINE); c.setFont('SerifB', 26); c.drawCentredString(W/2, H-90, 'Bonjour!')
    Frame(100, 50, W-200, H-170, showBoundary=0).addFromList([Paragraph(D['intro'], ParagraphStyle('i', parent=body, fontSize=16, leading=26))], c); c.showPage()
    n = 0
    for kind, d in pages():
        bg()
        if kind == 'chapter':
            a, b, _ = d; c.setFillColorRGB(*WINE); c.setFont('SerifI', 22); c.drawCentredString(W/2, H/2+30, a)
            c.setFont('SerifB', 34); c.drawCentredString(W/2, H/2-20, b)
        else:
            pid, txt, where = d; n += 1; left = n % 2 == 1
            photo(pid, 40 if left else W*0.47, 50, W*0.5, H-100)
            flow = [Paragraph(clean(e(txt)), body)] + ([Paragraph('<br/>' + e(where), small)] if where else [])
            Frame(W*0.6 if left else 50, 90, W*0.36, H-180, showBoundary=0).addFromList(flow, c)
            c.setFillColorRGB(0.6, 0.5, 0.45); c.setFont('Serif', 9); c.drawCentredString(W/2, 22, str(n))
        c.showPage()
    bg(); c.setFillColorRGB(*WINE); c.setFont('SerifB', 54); c.drawCentredString(W/2, H/2, 'Fin.'); c.showPage(); c.save()
    print('pdf:', n, 'story pages')

# ---------------- video ----------------
def build_video():
    os.makedirs(BUILD, exist_ok=True)
    W, H = 1920, 1080
    fB = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', 84)
    fI = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf', 54)
    fT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf', 40)
    def short(t):
        s = re.split(r'(?<=[.!?"])\s+(?=[A-Z"(])', t.replace('❤️', 'love')); out = s[0]
        while len(out) < 80 and len(s) > 1: s.pop(0); out += ' ' + s[0]
        return out
    def slide(pid, caption=None, big=None, sub=None):
        base = Image.open(os.path.join(IMG, pid + '.jpg')).convert('RGB')
        bg = base.copy(); r = max(W/bg.width, H/bg.height); bg = bg.resize((int(bg.width*r)+1, int(bg.height*r)+1)).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(30))
        bg = Image.blend(bg, Image.new('RGB', (W, H), (20, 10, 12)), 0.45)
        ph = base.copy(); ph.thumbnail((W-200, H-(300 if caption else 120)))
        bg.paste(ph, ((W-ph.width)//2, 40 if caption else (H-ph.height)//2)); dr = ImageDraw.Draw(bg, 'RGBA')
        if caption:
            lines = textwrap.wrap(caption, 70)[:4]; bh = len(lines)*54+50; dr.rectangle((0, H-bh, W, H), fill=(251, 246, 236, 235))
            for i, l in enumerate(lines): dr.text((W/2, H-bh+28+i*54), l, font=fT, fill=(59, 42, 36), anchor='ma')
        if big:
            dr.rectangle((0, H/2-170, W, H/2+150), fill=(20, 10, 12, 150))
            if sub: dr.text((W/2, H/2-110), sub, font=fI, fill=(246, 227, 184), anchor='ma')
            dr.text((W/2, H/2-30), big, font=fB, fill='white', anchor='ma')
        return bg
    seq = [(slide(D['cover'], big='Le Comte de Croix-Rousse', sub='Il était une fois…'), 5),
           (slide('s22-merci', caption='Once upon a time, a little schnauzer in a Paris shop wished for a family of his own. Two kind travellers became his foster family, to show him the world and take him to his forever home.'), 7)]
    for kind, d in pages():
        if kind == 'chapter': seq.append((slide(d[2], big=d[1], sub=d[0]), 3))
        else: seq.append((slide(d[0], caption=short(d[1])), 6 if d[0].startswith('home-') else 5))
    seq.append((slide('home-family', big='Fin.', sub='Welcome home, Le Comte'), 5))
    clips = []
    for i, (im, dur) in enumerate(seq):
        jpg = os.path.join(BUILD, f'f{i:03d}.jpg'); im.save(jpg, quality=90)
        key = hashlib.md5(open(jpg, 'rb').read() + str(dur).encode()).hexdigest()[:12]
        mp4 = os.path.join(BUILD, f'c_{key}.mp4')
        if not os.path.exists(mp4):
            subprocess.run(['ffmpeg', '-nostdin', '-y', '-loglevel', 'error', '-loop', '1', '-framerate', '30', '-t', str(dur), '-i', jpg,
                            '-vf', f'fade=t=in:st=0:d=0.5,fade=t=out:st={dur-0.5}:d=0.5,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22', mp4], check=True)
        clips.append(mp4)
    lst = os.path.join(BUILD, 'concat.txt'); open(lst, 'w').write(''.join(f"file '{c}'\n" for c in clips))
    subprocess.run(['ffmpeg', '-nostdin', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', os.path.join(SITE, MP4_NAME)], check=True)
    print('video:', len(seq), 'slides,', sum(s[1] for s in seq), 's')

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    norm_images()
    if what in ('site', 'all'): build_site()
    if what in ('pdf', 'all'): build_pdf()
    if what in ('video', 'all'): build_video()
