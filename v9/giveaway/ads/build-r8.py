# Fit Your Foursome round 8: every picture is a Codex gpt-6-astra scene (ai/r8/adNN.png), checked at 100% against truth/.
# Layouts and words come from build-r7.py (COPY-R6.md, word for word); this file swaps the pictures in and adds ads 7 and 10.
# Ad 1 is gw-r8-01-mega.html (hand built). python build-r8.py && python render-gw.py r8-
import os
import importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('r7', os.path.join(HERE, 'build-r7.py')); r7 = importlib.util.module_from_spec(_s); _s.loader.exec_module(r7)
HEAD, LW, LI, CSS, btn = r7.HEAD, r7.LW, r7.LI, r7.CSS, r7.btn
ADS = {k.replace('gw-r7-', 'gw-r8-'): (css, cls, html) for k, (css, cls, html) in r7.ADS.items()}


def ad(name, cls, html, css=''):
    ADS[name] = (CSS + css, cls, html)


def swap(name, old, new):
    css, cls, html = ADS[name]
    assert old in html or old in css, (name, old)
    ADS[name] = (css.replace(old, new), cls, html.replace(old, new))


# 02 + 03 studio: Astra grey studio prize set, shown at 0.9 on a matching grey
STUDIO = '''.ad{background:radial-gradient(ellipse 70% 60% at 50% 40%,#D9D9DA 0%,#C6C6C7 60%,#B2B2B3 100%)}
.scene{position:absolute;background:url(ai/r8/ad02e.png) 0 0/100% 100% no-repeat;
  -webkit-mask:linear-gradient(90deg,transparent 0,#000 7%,#000 93%,transparent 100%);mask:linear-gradient(90deg,transparent 0,#000 7%,#000 93%,transparent 100%)}'''
ad('gw-r8-02-studio', '', f'''<div class="scene" style="left:79px;top:-10px;width:922px;height:1382px"></div>
<div class="abs c" style="bottom:170px"><p class="cap" style="color:rgba(23,20,15,.75)">Lucky Golf &middot; Fit Your Foursome edition</p>
<h1 class="x" style="font-size:230px;margin-top:14px">Giveaway</h1></div>''', STUDIO)
ad('gw-r8-03-signup', '', f'''<div class="scene" style="left:79px;top:300px;width:922px;height:1382px"></div>
<div class="shade" style="background:linear-gradient(180deg,#D3D3D4 0%,#D3D3D4 30%,rgba(211,211,212,0) 42%)"></div>
<div class="abs c" style="top:162px"><h1 class="x" style="font-size:150px">Sign up to win</h1>
<p class="sb" style="margin-top:20px">4 sets of Lucky clubs. One of them's yours.</p></div>''', STUDIO)

# 04 flat lay: the Astra flat lay, callouts in the empty floor under it
calls = [('3 Carver 02 wedges', 'spin that checks up'), ('Eclipse putter', 'fully milled, rolls pure'), ('Stryker hybrid', "your 4-iron's replacement"),
         ('2 polos, 2 hats', 'for the photo'), ('Your 3 buddies', 'bring your own')]
cl = ''.join(f'<div class="cl"><b>{a}</b><span>{b}</span></div>' for a, b in calls)
ad('gw-r8-04-laidout', '', f'''<div class="photo" style="background-image:url(ai/r8/ad04.png);background-position:50% 100%"></div>
<div class="shade" style="background:linear-gradient(180deg,rgba(244,242,238,.95) 0%,rgba(244,242,238,.85) 22%,rgba(244,242,238,0) 30%)"></div>
<div class="abs c" style="top:162px"><h1 class="x" style="font-size:112px">Everything here,<br>times four.</h1></div>
<div class="abs grid" style="left:64px;right:64px;top:1010px">{cl}</div>''',
   '''.ad{background:#F4F2EE}.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px 26px}
.cl{display:flex;flex-direction:column;padding-top:8px;border-top:3px solid var(--ink)}
.cl b{font-variation-settings:'wdth' 74;font-weight:800;text-transform:uppercase;font-size:27px;line-height:1.05}
.cl span{font-size:23px;font-weight:500;color:rgba(23,20,15,.7);margin-top:4px}''')

# 07 FOURSOME + ARROWS
notes = [(148, 400, 'You', 'c'), (395, 330, 'Three-putt king', 'c'), (659, 400, 'Still owes you<br>from skins', 'c'), (939, 300, 'Hits it a mile,<br>finds it sometimes', 'r')]
ann = ''.join(f'<div class="an {d}" style="{"left:" + str(x) + "px" if d == "c" else "right:64px"};top:{y}px">{t}<i class="ar" style="{"" if d == "c" else "margin-left:auto;margin-right:" + str(1016 - x) + "px"}"></i></div>' for x, y, t, d in notes)
ad('gw-r8-07-they-win', 'on-dark', f'''<div class="photo" style="background-image:url(ai/r8/ad07.png);background-position:50% 0%"></div>
<div class="shade" style="background:linear-gradient(180deg,rgba(0,0,0,.45) 0%,rgba(0,0,0,0) 28%)"></div>
<div class="abs c tsh" style="top:162px"><h1 class="x" style="font-size:120px">If you win, they win.</h1></div>{ann}''',
   '''.an{position:absolute;font-family:'Segoe Print','Bradley Hand',cursive;font-size:34px;font-weight:700;line-height:1.1;color:#fff;text-shadow:0 2px 12px rgba(0,0,0,.85);white-space:nowrap}
.an.c{transform:translateX(-50%);text-align:center}.an.c .ar{margin:8px auto 0}.an.r{text-align:right}
.ar{display:block;width:4px;height:110px;background:#fff;margin:8px 0 0;position:relative;box-shadow:0 2px 8px rgba(0,0,0,.5)}
.ar::after{content:'';position:absolute;bottom:-4px;left:-8px;border:9px solid transparent;border-top:14px solid #fff;border-bottom:0}''')

# 09 one entry: no logo (it sat on his head)
css, cls, html = ADS['gw-r8-09-one-entry']
ADS['gw-r8-09-one-entry'] = (css, cls, html.replace(f'<div class="abs c tsh" style="top:150px">{LW}</div>', '').replace('url(assets/walk-off-green.webp);background-position:50% 40%', 'url(ai/r8/ad09.png);background-position:50% 30%'))

# 10 HEADLINE ONLY, GROUP PHOTO
ad('gw-r8-10-group-chat', 'on-dark', f'''<div class="photo" style="background-image:url(ai/r8/ad10.png);background-position:50% 0%"></div>
<div class="shade" style="background:linear-gradient(180deg,rgba(0,0,0,.35) 0%,rgba(0,0,0,0) 30%)"></div>
<div class="abs c tsh" style="top:162px"><h1 class="x" style="font-size:104px">New clubs for the<br>whole group chat.</h1></div>''')

swap('gw-r8-14-tpc', 'url(assets/green-read-fit.webp);background-position:42% 100%', 'url(ai/r8/ad14.png);background-position:50% 100%')
swap('gw-r8-15-putter', 'url(truth/putter-green.jpg);background-position:50% 70%', 'url(ai/r8/ad15.png);background-position:50% 60%')
swap('gw-r8-16-short-game', 'url(assets/two-gold-wedges.webp);background-position:55% 60%', 'url(ai/r8/ad16.png);background-position:50% 70%')
swap('gw-r8-16-short-game', '<h1 class="x" style="font-size:124px">', '<h1 class="x" style="font-size:104px">')
swap('gw-r8-17-twelve', 'url(truth/carver-back.jpg);background-size:150%;background-position:65% 70%', 'url(ai/r8/ad17.png);background-position:50% 100%')
swap('gw-r8-19-stryker', 'url(truth/stryker-course.jpg);background-position:45% 60%', 'url(ai/r8/ad19e.png);background-position:50% 60%')
swap('gw-r8-20-first-tee', 'url(assets/fit-sunset.webp);background-position:50% 40%', 'url(ai/r8/ad20.png);background-position:50% 30%')
swap('gw-r8-20-first-tee', f'<div class="abs c tsh" style="top:150px">{LW}</div>', '')

if __name__ == '__main__':
    for f in os.listdir(HERE):
        if f.startswith('gw-r8-') and f.endswith('.html') and not f.startswith('gw-r8-01'):
            os.remove(os.path.join(HERE, f))
    for name, (css, cls, html) in sorted(ADS.items()):
        with open(os.path.join(HERE, name + '.html'), 'w', encoding='utf-8') as fh:
            fh.write(HEAD.format(css=css, body='', cls=cls, html=html))
    print(len(ADS), 'written')
