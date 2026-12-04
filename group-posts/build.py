"""Generate the Montana for the Many group post graphics (1080x1350) and render them to PNG.

Run from anywhere: python3 build.py  (needs Playwright + internet access for Google Fonts)
"""
import json, pathlib, subprocess

HERE = pathlib.Path(__file__).resolve().parent

POSTS = [
    dict(slug="01-school-board", hero="hero-village.jpg", pos="center 60%",
         h1="Run for school board", h1size=92,
         sub="Filing opens about Dec. 10 for May 4 elections.",
         items=[("🏫", "<b>About 400 school boards</b> across Montana"),
                ("🗓️", "<b>File with your district clerk,</b> about Dec. 10 to Feb. 8"),
                ("🙋", "<b>A volunteer seat,</b> no big campaign required"),
                ("📘", "<b>Learn what trustees do</b> at montanaforthemany.com")],
         note="Exact dates vary by district. Confirm with your district clerk."),
    dict(slug="02-legislature", hero="hero-mountains.jpg", pos="center 35%",
         h1="Be heard in Helena", h1size=98,
         sub="from home! The Legislature starts Monday, Jan. 4.",
         items=[("🗺️", "<b>Find your</b> state representative & senator"),
                ("💻", "<b>Set up a free account</b> at participate.legmt.gov"),
                ("🎤", "<b>Testify by Zoom</b> or send written testimony"),
                ("📞", "<b>Leave any legislator a message:</b> (406) 444-4800")],
         note="Step-by-step guide at montanaforthemany.com/laws"),
    dict(slug="03-run-anyway", hero="hero-people.jpg", pos="center 40%",
         h1="You don't have to win", h1size=90,
         sub="to make a difference. Every race builds the bench.",
         items=[("🤝", "<b>Meet your neighbors</b> and learn what they need"),
                ("🗣️", "<b>Put issues on the table</b> that others ignore"),
                ("🌱", "<b>Build name recognition</b> and experience for next time"),
                ("🗳️", "<b>Give voters a real choice</b> on the ballot")],
         note="Thinking about it? Start at montanaforthemany.com/run"),
    dict(slug="04-county-party", hero="hero-village.jpg", pos="center 30%",
         h1="Your county party", h1size=98,
         sub="needs you! 2027 conventions: April 15 to May 31.",
         items=[("📍", "<b>Find your county Democrats</b> and sign up"),
                ("🗳️", "<b>Precinct seats</b> are open in every county"),
                ("📅", "<b>Most of the work happens</b> between elections"),
                ("🎯", "<b>Get involved now</b> to have a say in who leads")],
         note="Find yours at montanaforthemany.com/get-involved"),
    dict(slug="05-who-decides", hero="hero-mountains.jpg", pos="center 60%",
         h1="Who decides what you pay?", h1size=75,
         sub="A lot of it is decided close to home.",
         items=[("⚡", "<b>Public Service Commission:</b> utility rates"),
                ("🏠", "<b>County & city:</b> local budgets and tax levies"),
                ("🏫", "<b>School boards:</b> school budgets and levies"),
                ("🗣️", "<b>Budget hearings</b> are open to every taxpayer")],
         note="How budgets work: montanaforthemany.com/budgets"),
]

CSS = """
:root{--navy:#1f3a6b;--green:#3a7034;--gold:#e0a93a;--cream:#faf6eb;}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;background:var(--cream);font-family:'Barlow',sans-serif;color:var(--navy);overflow:hidden;position:relative}
.hero{position:absolute;top:0;left:0;width:1080px;height:600px;background-size:cover;background-repeat:no-repeat}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(to bottom,rgba(250,246,235,0) 45%,var(--cream) 100%)}
.content{position:absolute;top:450px;left:90px;right:90px}
h1{font-family:'DM Serif Display',serif;font-weight:400;line-height:1;white-space:nowrap;letter-spacing:-1px}
.sub{font-family:'DM Serif Display',serif;font-size:40px;color:var(--green);margin-top:16px;line-height:1.15}
ul{list-style:none;margin-top:40px}
li{display:flex;align-items:center;gap:26px;font-size:35px;font-weight:500;line-height:1.2;margin-bottom:26px}
.ic{flex:none;width:72px;height:72px;border-radius:50%;background:#fff;border:3px solid var(--gold);display:flex;align-items:center;justify-content:center;font-size:36px;font-family:'Noto Color Emoji'}
li b{font-weight:600}
.note{font-family:'DM Serif Display',serif;font-size:32px;margin-top:20px}
.foot{position:absolute;left:0;right:0;bottom:0;height:190px;background:var(--navy);display:flex;align-items:center;padding:0 90px;gap:30px}
.badge{width:138px;height:138px;border-radius:50%;background:var(--cream);display:flex;align-items:center;justify-content:center;flex:none}
.badge img{width:112px}
.wm{font-family:'Barlow Semi Condensed',sans-serif;font-weight:700;line-height:.95}
.wm .a{font-size:52px;color:#fff;letter-spacing:1px}
.wm .b{font-size:40px;color:#8fc37f;letter-spacing:1px}
.url{margin-left:auto;text-align:right;font-family:'Barlow Semi Condensed',sans-serif;font-weight:600;color:var(--gold);font-size:30px;letter-spacing:2px;line-height:1.3}
.url small{display:block;color:#fff;font-size:22px;letter-spacing:1px;font-family:'Barlow',sans-serif;font-weight:500}
"""

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Barlow+Semi+Condensed:'
         'wght@600;700&family=Barlow:wght@500;600&display=block" rel="stylesheet">')


def page(p):
    items = "\n".join(f'<li><span class="ic">{i}</span><span>{t}</span></li>' for i, t in p["items"])
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>
<div class="hero" style="background-image:url({p['hero']});background-position:{p['pos']}"></div>
<div class="content">
  <h1 style="font-size:{p['h1size']}px">{p['h1']}</h1>
  <div class="sub">{p['sub']}</div>
  <ul>{items}</ul>
  <div class="note">{p['note']}</div>
</div>
<div class="foot">
  <div class="badge"><img src="mark.png"></div>
  <div class="wm"><div class="a">MONTANA</div><div class="b">FOR THE MANY</div></div>
  <div class="url"><small>Free guide for every Montanan</small>MONTANAFORTHEMANY.COM</div>
</div></body></html>"""


for p in POSTS:
    (HERE / f"{p['slug']}.html").write_text(page(p))

js = f"""
const {{chromium}}=require('playwright');
(async()=>{{const b=await chromium.launch();const pg=await b.newPage({{viewport:{{width:1080,height:1350}}}});
for (const s of {json.dumps([p['slug'] for p in POSTS])}) {{
  await pg.goto('file://{HERE}/'+s+'.html');await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(600);
  const over=await pg.evaluate(()=>{{const c=document.querySelector('.content').getBoundingClientRect();const h=document.querySelector('h1');return [c.bottom, h.scrollWidth, document.querySelector('.content').clientWidth]}});
  console.log(s, 'contentBottom', Math.round(over[0]), 'h1', over[1], '/', over[2]);
  await pg.screenshot({{path:'{HERE}/'+s+'.png'}});
}}
await b.close();}})();
"""
subprocess.run(["node", "-e", js], check=True)
