# Fit Your Foursome round 5: the best giveaway ads out there, rebuilt for Lucky (1080x1350, 1:1 safe zone x 64-1016, y 135-1215).
# Cole, Oct 13: round 4 all looked the same and the composited bag looked fake. Each ad here copies one proven layout
# (Takomo, Vice, Hang Eleven, Lazrus, Antler Rings, Medik8). AI scenes come from ChatGPT with our real product photos
# as references and were checked against the club facts; everything else is a real Lucky photo.
# python build-recreate.py writes gw-r*.html; python render-gw.py gw-r renders them and checks the safe zones.
import os
import importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('gw', os.path.join(HERE, 'build-gw.py')); gw = importlib.util.module_from_spec(_s); _s.loader.exec_module(gw)
HEAD, LW, LI, ENTER, FOOT = gw.HEAD, gw.LW, gw.LI, gw.ENTER, gw.FOOT

PRIZE = '3 wedges<i>&bull;</i>Putter<i>&bull;</i>Hybrid<i>&bull;</i>2 polos<i>&bull;</i>2 hats'
CSS = '''.bg{position:absolute;inset:0;background-size:cover;background-repeat:no-repeat}
.tsh{text-shadow:0 3px 28px rgba(0,0,0,.5)}
.sub{color:rgba(244,243,240,.82)}
.pic{position:absolute;background-size:100% 100%;-webkit-mask-image:radial-gradient(ellipse 50% 50% at 50% 50%,#000 72%,transparent 100%);mask-image:radial-gradient(ellipse 50% 50% at 50% 50%,#000 72%,transparent 100%)}
.sent{text-transform:none;font-variation-settings:'wdth' 100;font-weight:800;letter-spacing:-.02em;line-height:1}
'''

ADS = {}


def ad(name, cls, html, css=''):
    ADS[name] = (CSS + css, cls, html)


# R1 TAKOMO "MEGA GIVEAWAY": backlit reveal on black, giant type up top, the deal underneath
ad('gw-r1-mega', 'on-dark', f'''<div class="pic" style="left:80px;top:70px;width:920px;height:1150px;background-image:url(ai/r-mega-z.jpg)"></div>
<div class="shade" style="background:linear-gradient(180deg,rgba(0,0,0,.6) 0%,rgba(0,0,0,0) 34%,rgba(0,0,0,0) 66%,rgba(0,0,0,.85) 80%,#000 100%)"></div>
<div class="abs c tsh" style="top:150px">{LW}<h1 class="giant" style="font-size:150px;margin-top:18px">Mega giveaway</h1></div>
<div class="abs c tsh" style="top:960px"><h2 class="h" style="font-size:56px">Win $3,708 of Lucky for your whole foursome</h2>
<p class="s sub" style="margin-top:14px;font-size:30px">One set for you. Three for your buddies, even the one who never buys a round.</p>
<p class="dots small" style="margin-top:20px;font-size:21px;opacity:.75">Free to enter<i>&bull;</i>Ends Nov 16</p></div>''', '.ad{background:#000}')

# R2 TAKOMO STUDIO "GIVEAWAY": the prize on seamless grey, the giant word over it
ad('gw-r2-studio', '', f'''<div class="pic" style="left:158px;top:186px;width:764px;height:955px;background-image:url(ai/r-studio-z.jpg)"></div>
<div class="abs c" style="top:180px"><h1 class="giant" style="font-size:210px">Giveaway</h1></div>
<div class="abs c" style="top:1010px"><h2 class="h" style="font-size:60px">Win this. Times four.</h2>
<p class="s" style="margin-top:10px;font-size:28px;color:rgba(23,20,15,.75)">One for you, one for each of your 3 buddies. $3,708 in all.</p>
<div class="row" style="margin-top:22px;justify-content:center;gap:24px">{LI.replace('class="lg k"','class="lg k" style="height:26px"')}<p class="cap" style="font-size:18px;color:rgba(23,20,15,.6)">Free to enter &nbsp;|&nbsp; Ends Nov 16</p></div></div>''',
   '.ad{background:radial-gradient(ellipse 90% 70% at 50% 45%,#b3b0ae 0%,#8f8c8b 55%,#6f6d6d 100%)}')

# R3 VICE: a wall of GIVEAWAY, the three clubs on numbered cards in front of it
wall = ''.join(f'<div class="wl" data-t="Giveaway Giveaway" style="top:{-40 + i * 168}px;left:{-60 - (i % 2) * 180}px"></div>' for i in range(5))
cards = ''
for x, y, w, h, n, img, pos, lab in [(64, 470, 290, 400, '02', 'lib/mallet-4.webp', '50% 60%', 'Eclipse putter'),
                                     (726, 470, 290, 400, '03', 'lib/h4.webp', '50% 45%', 'Stryker hybrid'),
                                     (330, 330, 420, 560, '01', 'lib/w5.webp', '50% 55%', '3 Carver 02 wedges')]:
    cards += (f'<div class="vc" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><span class="vn" data-t="{n}"></span>'
              f'<img src="assets/{img}" style="object-position:{pos}"></div>'
              f'<span class="vl k" style="left:{x + w / 2}px;top:{y + h - 26}px">{lab}</span>')
ad('gw-r3-vice', 'on-dark', f'''{wall}{cards}
<div class="abs c" style="top:968px"><h2 class="h" style="font-size:66px">One set for you. Three for your buddies.</h2>
<p class="s sub" style="margin-top:12px;font-size:28px">Plus 2 polos and 2 hats each. $3,708 of gear, free to enter.</p></div>
<div class="row abs" style="left:64px;right:64px;bottom:135px">{LW}<p class="small">Ends Nov 16</p></div>''',
   '''.ad{background:var(--green)}
.wl{position:absolute;white-space:nowrap;font-variation-settings:'wdth' 62;font-weight:800;text-transform:uppercase;font-size:200px;line-height:1;letter-spacing:-.01em;color:var(--off)}
.wl:nth-child(even){color:transparent;-webkit-text-stroke:3px rgba(244,243,240,.85)}
.wl::before{content:attr(data-t) ' ' attr(data-t)}
.vc{position:absolute;background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 30px 50px -24px rgba(0,0,0,.7)}
.vc img{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;mix-blend-mode:multiply}
.vn{position:absolute;left:18px;top:6px;z-index:1;font-variation-settings:'wdth' 62;font-weight:800;font-size:150px;line-height:1;color:transparent;-webkit-text-stroke:2.5px rgba(23,20,15,.55)}
.vn::before{content:attr(data-t)}
.vl{position:absolute;transform:translateX(-50%);background:var(--foil);color:var(--ink);border-radius:8px;padding:10px 18px;white-space:nowrap;
  font-variation-settings:'wdth' 74;font-weight:800;text-transform:uppercase;letter-spacing:.05em;font-size:24px;line-height:1}''')

# R4 TAKOMO "TPC SAWGRASS": stacked type on white over a black-and-white course photo
ad('gw-r4-tpc', '', f'''<div class="bg" style="background-image:url(assets/putt-sunset.webp);background-position:60% 70%;background-size:auto 820px;top:530px;filter:grayscale(1) contrast(1.08)"></div>
<div class="shade" style="background:linear-gradient(180deg,#fff 0%,#fff 39%,rgba(255,255,255,0) 52%)"></div>
<div class="abs c" style="top:160px"><p class="h" style="font-size:52px">You &amp; 3 buddies, teeing it up with</p>
<h1 class="giant" style="font-size:150px;margin-top:10px">$3,708 of new Lucky</h1>
<p class="dots" style="font-size:25px;margin-top:22px">{PRIZE}<i>&bull;</i>Each</p>
<p class="pill k" style="margin-top:26px;background:var(--ink);color:var(--off)">Lucky Golf giveaway. Free to enter by Nov 16.</p></div>''',
   '.ad{background:#fff}')

# R5 HANG ELEVEN "TWO WARDROBES. ONE ENTRY.": one real photo, two short lines in the middle, logo at the foot
ad('gw-r5-one-entry', 'on-dark', f'''<div class="bg" style="background-image:url(assets/walk-off-green.webp);background-position:47% 50%"></div>
<div class="shade" style="background:radial-gradient(ellipse 75% 30% at 50% 52%,rgba(0,0,0,.42) 0%,rgba(0,0,0,0) 80%),linear-gradient(180deg,rgba(0,0,0,0) 70%,rgba(0,0,0,.55) 100%)"></div>
<div class="abs c tsh" style="top:500px"><p class="cap" style="font-size:22px;margin-bottom:22px">Lucky Golf giveaway</p><h1 class="sent" style="font-size:96px">Four sets.<br>One entry.</h1>
<p class="s" style="margin-top:22px;font-size:32px">You and 3 buddies each win <b>$927</b> of new Lucky. $3,708 in all.</p></div>
<div class="abs tsh" style="left:64px;top:150px">{LW}</div><div class="abs tsh" style="right:64px;top:156px"><p class="small" style="font-size:22px">Free to enter. Ends Nov 16.</p></div>''')

# R6 LAZRUS "GOLF SET GIVEAWAY": the prize out on the course, big type up top, an outlined FREE ENTRY box
ad('gw-r6-course', 'on-dark', f'''<div class="bg" style="background-image:url(ai/r-plinth.jpg);background-position:50% 50%"></div>
<div class="shade" style="background:linear-gradient(180deg,rgba(6,11,8,.5) 0%,rgba(6,11,8,.1) 22%,rgba(6,11,8,0) 30%,rgba(6,11,8,0) 80%,rgba(6,11,8,.75) 100%)"></div>
<div class="abs c tsh" style="top:160px"><h1 class="giant" style="font-size:104px">Foursome giveaway</h1>
<p class="h" style="font-size:40px;margin-top:14px">$3,708 of new Lucky, free</p></div>
<div class="abs tsh" style="left:64px;bottom:140px;width:560px"><p class="s" style="font-size:28px">New clubs for you and 3 buddies.<br>Excuses not included.</p></div>
<div class="abs" style="right:64px;bottom:140px;text-align:right"><span class="box k">Free entry</span>{LW.replace('class="lg k"', 'class="lg k" style="margin:14px 0 0 auto;height:24px"')}</div>''',
   '''.box{display:inline-block;border:3px solid var(--off);padding:12px 22px;font-variation-settings:'wdth' 74;font-weight:800;text-transform:uppercase;letter-spacing:.08em;font-size:28px;line-height:1}''')

# R7 ANTLER RINGS "WIN OVER $5,000": two real photos, the number huge, a slanted ribbon
ad('gw-r7-over', 'on-dark', f'''<div class="ph" style="left:0;background-image:url(assets/air-life-07.jpg);background-position:50% 40%"></div>
<div class="ph" style="left:543px;background-image:url(assets/two-hats-mallet.webp);background-position:50% 60%"></div>
<div class="shade" style="background:linear-gradient(180deg,rgba(11,46,31,.35) 0%,rgba(11,46,31,0) 18%,rgba(11,46,31,0) 34%,var(--green) 50%)"></div>
<div class="abs c tsh" style="top:150px">{LW}</div>
<div class="abs c" style="top:640px"><h1 class="giant" style="font-size:150px">Win over $3,500<br>of Lucky gear</h1>
<p class="s sub" style="margin-top:20px;font-size:32px">For you and 3 buddies, so nobody has to share.</p></div>
<div class="rib"><p class="dots" style="font-size:34px">Free giveaway<i>&bull;</i>Ends Nov 16</p></div>''',
   '''.ad{background:var(--green)}.ph{position:absolute;top:0;width:537px;height:700px;background-size:cover}
.rib{position:absolute;left:-40px;right:-40px;top:1080px;background:var(--foil);color:var(--ink);padding:22px 0;text-align:center;transform:rotate(-4deg);box-shadow:0 18px 34px -16px rgba(0,0,0,.6)}''')

# R8 MEDIK8 SPLIT: photo up top, the prize list in a panel, the products along the bottom
items = ''.join(f'<img class="cut" src="assets/{f}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg)">' for f, x, y, w, r in [
    ('lg-hat-black-gold-classic-cut.webp', 70, 1100, 190, -6), ('lg-gold-full-cut.webp', 300, 1040, 200, -10),
    ('lg-mallet-full-cut.webp', 560, 1060, 200, 8), ('lg-hat-white-gold-classic-cut.webp', 810, 1105, 190, 6)])
ad('gw-r8-split', 'on-dark', f'''<div class="ph" style="background-image:url(assets/fit-sunset.webp)"></div>
<div class="panel"></div>{items}
<div class="abs c" style="top:470px"><p class="cap" style="font-size:20px">Lucky Golf giveaway &nbsp;|&nbsp; Sign up to win</p>
<p class="h" style="font-size:54px;margin-top:18px;line-height:1.02">3 Carver 02 wedges<br>Eclipse putter<br>Stryker hybrid<br>2 polos + 2 hats</p>
<p class="cap" style="font-size:20px;margin-top:20px">Worth $927 a set</p>
<p class="h" style="font-size:48px;margin-top:10px">&times; 4 = $3,708, free</p>
<p class="s sub" style="font-size:28px;margin-top:8px">One for you, three for your buddies. Pick wisely.</p></div>''',
   '''.ad{background:var(--tile)}.ph{position:absolute;left:0;right:0;top:0;height:440px;background-size:cover;background-position:50% 30%}
.ph::after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.45),rgba(0,0,0,0) 45%)}
.panel{position:absolute;left:0;right:0;top:440px;height:640px;background:var(--green)}''')

if __name__ == '__main__':
    for f in os.listdir(HERE):
        if f.startswith('gw-r') and f.endswith('.html'): os.remove(os.path.join(HERE, f))
    for name, (css, cls, html) in ADS.items():
        with open(os.path.join(HERE, name + '.html'), 'w', encoding='utf-8') as f:
            f.write(HEAD.format(css=css, body='', cls=cls, html=html))
        print(name)
