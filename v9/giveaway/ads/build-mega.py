# Fit Your Foursome round 4: "mega" ads (1080x1350, 1:1 safe zone x 64-1016, y 135-1215).
# Cole, Oct 13: in one second you have to see it's a giveaway, what's in it, that it's $3,708 and free, and that it's
# for your whole foursome. Every product is a real cutout (never AI-drawn). The bag is an AI prop (not in the prize):
# ai/make-bag.py loads it with the real club cutouts -> assets/bag-loaded.png.
# python build-mega.py writes gw-m*.html; python render-gw.py m renders them to out/ and checks the safe zones.
import os
import importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('gw', os.path.join(HERE, 'build-gw.py')); gw = importlib.util.module_from_spec(_s); _s.loader.exec_module(gw)
HEAD, LW, FOOT, ENDS = gw.HEAD, gw.LW, gw.FOOT, gw.ENDS

A = 'assets/'
BAG = A + 'bag-loaded.png'
POLOS = [A + 'lg-polo-nightshade-cut.webp', A + 'lg-polo-signature-black-cut.webp']
HATS = [A + 'lg-hat-black-gold-classic-cut.webp', A + 'lg-hat-white-gold-classic-cut.webp']
PRIZE = '3 wedges<i>&bull;</i>Putter<i>&bull;</i>Hybrid<i>&bull;</i>2 polos<i>&bull;</i>2 hats'
NOBAG = 'Bags not included.'

CSS = '''.kit{position:absolute;width:560px;height:900px;transform-origin:0 0}
.kit img{position:absolute;filter:drop-shadow(0 16px 18px rgba(0,0,0,.4))}
.name{position:absolute;left:50%;top:930px;transform:translateX(-50%);background:var(--off);color:var(--ink);border-radius:8px;padding:14px 26px;
  font-variation-settings:'wdth' 74;font-weight:800;text-transform:uppercase;letter-spacing:.06em;font-size:46px;line-height:1;white-space:nowrap}
.val{font-variation-settings:'wdth' 62;font-weight:800;line-height:.8;letter-spacing:-.01em}
.ink-g{background:radial-gradient(ellipse 80% 55% at 50% 60%,#173A26 0%,#0B1E13 60%,#060F0A 100%)}
.blk{background:#050B07}
.glow{position:absolute;inset:0;background:radial-gradient(ellipse 55% 34% at 50% 62%,rgba(237,210,124,.42) 0%,rgba(194,154,43,.15) 45%,rgba(194,154,43,0) 75%)}
.floor{position:absolute;left:0;right:0;height:3px;background:linear-gradient(90deg,transparent,rgba(237,210,124,.55),transparent)}
.fair{position:absolute;inset:0;background:url(ai/fairway.jpg) 50% 100%/cover}
.ad .tsh{text-shadow:0 3px 28px rgba(0,0,0,.55)}
.nb{font-size:20px;font-weight:600;opacity:.75}'''


def kit(x, y, s=1.0, label='', polo=True, hat=True):
    """One prize set as it would stand on the range: the loaded bag, 2 polos behind it, 2 hats at its foot. 560x900 box."""
    t = f'<span class="name">{label}</span>' if label else ''
    pol = (f'<img src="{POLOS[0]}" style="left:40px;top:260px;width:270px;transform:rotate(-6deg)">'
           f'<img src="{POLOS[1]}" style="left:250px;top:285px;width:265px;transform:rotate(6deg)">') if polo else ''
    hts = (f'<img src="{HATS[0]}" style="left:50px;top:715px;width:225px;transform:rotate(-5deg)">'
           f'<img src="{HATS[1]}" style="left:285px;top:722px;width:215px;transform:rotate(5deg)">') if hat else ''
    return (f'<div class="kit" style="left:{x}px;top:{y}px;transform:scale({s})">{pol}'
            f'<img src="{BAG}" style="left:150px;top:0;width:260px">{hts}{t}</div>')


ADS = {}


def ad(name, cls, html, css=''):
    ADS[name] = (CSS + css, cls, html)


# M01 ON THE FAIRWAY: four full sets lined up on the range, one per name
ad('gw-m01-fairway', 'on-dark', f'''<div class="fair"></div>
<div class="shade" style="background:linear-gradient(180deg,rgba(6,11,8,.7) 0%,rgba(6,11,8,.35) 26%,rgba(6,11,8,0) 40%,rgba(6,11,8,0) 72%,rgba(6,11,8,.85) 100%)"></div>
<div class="abs c tsh" style="top:150px">{LW}<p class="cap" style="margin-top:24px">Lucky Golf giveaway</p>
<h1 class="giant" style="font-size:104px;margin-top:12px">Win new clubs for<br>your whole foursome</h1></div>
{kit(-6, 560, .5, 'You')}{kit(244, 540, .5, 'Buddy 1')}{kit(494, 560, .5, 'Buddy 2')}{kit(744, 540, .5, 'Buddy 3')}
<div class="sticker k" style="left:806px;top:404px;width:172px;height:172px;font-size:46px;transform:rotate(8deg)">$3,708<br><span style="font-size:32px">free</span></div>
<div class="abs c tsh" style="top:1090px"><p class="dots small">{PRIZE} <i>&bull;</i>each</p></div>
''' + FOOT.format(pos='bottom:135px', p=ENDS + ' ' + f'<span class="nb">{NOBAG}</span>'))

# M02 $3,708 / $0
ad('gw-m02-zero', 'blk on-dark', f'''<div class="glow"></div><div class="floor" style="top:1010px"></div>
<div class="abs c" style="top:150px">{LW}<p class="cap" style="margin-top:24px">Lucky Golf mega giveaway</p></div>
<div class="abs" style="left:64px;top:260px"><p class="cap">Worth</p><p class="val" style="font-size:190px;margin-top:12px">$3,708</p></div>
<div class="abs" style="right:64px;top:260px;text-align:right"><p class="cap">Costs you</p><p class="val" style="font-size:190px;margin-top:12px">$0</p></div>
{kit(330, 440, .64)}
<div class="abs c" style="top:1040px"><p class="h" style="font-size:52px">One of these for you and each of 3 buddies</p></div>
''' + FOOT.format(pos='bottom:135px', p=ENDS + f' <span class="nb">{NOBAG}</span>'))

# M03 20 CLUBS: four bags, five clubs each, that's the haul
bags4 = ''.join(f'<img class="cut" src="{BAG}" style="left:{40 + i * 250}px;top:{470 + (i % 2) * 24}px;width:{250}px">' for i in range(4))
ad('gw-m03-twenty', 'ink-g on-dark', f'''<div class="glow"></div>
<div class="abs c" style="top:150px">{LW}<p class="cap" style="margin-top:24px">Lucky Golf giveaway</p>
<h1 class="giant" style="font-size:132px;margin-top:12px">Win 20 new clubs</h1>
<p class="h" style="font-size:50px;margin-top:14px">For you and 3 buddies. Free.</p></div>
<div class="abs" style="left:0;right:0;top:500px;height:520px;overflow:hidden">{bags4.replace('top:470px', 'top:0px').replace('top:494px', 'top:24px')}</div>
<div class="abs" style="left:0;right:0;top:980px;height:40px;background:linear-gradient(180deg,rgba(6,15,10,0),#0A1A11)"></div>
<div class="abs c" style="top:1040px"><p class="s">12 wedges, 4 putters, 4 hybrids, plus 8 polos and 8 hats. <b>$3,708</b> in all.</p></div>
''' + FOOT.format(pos='bottom:135px', p=ENDS + f' <span class="nb">{NOBAG}</span>'))

# M04 SOMEBODY'S FOURSOME: four hats lined up over one full set
hats4 = ''.join(f'<img class="cut" src="{HATS[i % 2]}" style="left:{54 + i * 240}px;top:{452 + (i % 2) * 12}px;width:{232}px;transform:rotate({(-1) ** i * 5}deg)">' for i in range(4))
ad('gw-m04-lucky', 'blk on-dark', f'''<div class="glow"></div><div class="floor" style="top:1040px"></div>
<div class="abs c" style="top:150px">{LW}<p class="cap" style="margin-top:24px">Free Lucky Golf giveaway</p>
<h1 class="giant" style="font-size:100px;margin-top:12px">Somebody's foursome<br>is about to get lucky</h1></div>
{hats4}
{kit(372, 640, .44, hat=False)}
<div class="abs" style="left:64px;top:690px;width:290px"><p class="val" style="font-size:120px">$3,708</p><p class="s" style="margin-top:14px">in clubs and gear. Free.</p></div>
<div class="abs" style="right:64px;top:690px;width:290px;text-align:right"><p class="val" style="font-size:120px">4 sets</p><p class="s" style="margin-top:14px">You and 3 buddies get one each.</p></div>
''' + FOOT.format(pos='bottom:135px', p=ENDS + f' <span class="nb">{NOBAG}</span>'))

# M05 THE MEGA GIVEAWAY: poster, four sets glowing on one stage
ad('gw-m05-mega', 'blk on-dark', f'''<div class="glow" style="background:radial-gradient(ellipse 60% 36% at 50% 66%,rgba(237,210,124,.5) 0%,rgba(194,154,43,.16) 45%,rgba(194,154,43,0) 75%)"></div>
<div class="floor" style="top:1066px"></div>
<div class="abs c" style="top:150px">{LW}
<h1 class="giant" style="font-size:180px;margin-top:22px">Mega<br>giveaway</h1>
<p class="h" style="font-size:52px;margin-top:16px">$3,708 of Lucky. Free for your foursome.</p></div>
{kit(0, 640, .46)}{kit(820, 640, .46)}{kit(220, 610, .5)}{kit(580, 610, .5)}
<div class="abs c" style="top:1080px"><p class="dots small">Each of you gets: {PRIZE}</p></div>
''' + FOOT.format(pos='bottom:135px', p=ENDS + f' <span class="nb">{NOBAG}</span>'))

# M06 ONE ENTRY, FOUR WINNERS: big type, the four tags, one set
ad('gw-m06-one-entry', 'ink-g on-dark', f'''<div class="glow" style="background:radial-gradient(ellipse 45% 34% at 72% 64%,rgba(237,210,124,.36) 0%,rgba(194,154,43,0) 75%)"></div>
<div class="abs" style="left:64px;top:150px">{LW}<p class="cap" style="margin-top:24px">Lucky Golf giveaway</p>
<h1 class="giant" style="font-size:150px;margin-top:14px">One entry.<br>Four winners.</h1></div>
<div class="abs" style="left:64px;top:560px;width:420px">
<p class="s">You win, and you pick the 3 buddies who win with you.</p>
<p class="val" style="font-size:150px;margin-top:34px">$3,708</p><p class="s" style="margin-top:12px">in clubs and gear, free.</p>
<p class="dots small" style="margin-top:26px;line-height:1.6">Each: {PRIZE.replace('<i>&bull;</i>Putter', '<br>Putter').replace('<i>&bull;</i>2 polos', '<br>2 polos')}</p></div>
{kit(520, 545, .6)}
''' + FOOT.format(pos='bottom:135px', p=ENDS + f' <span class="nb">{NOBAG}</span>'))

if __name__ == '__main__':
    for f in os.listdir(HERE):
        if f.startswith('gw-m') and f.endswith('.html'): os.remove(os.path.join(HERE, f))
    for name, (css, cls, html) in ADS.items():
        with open(os.path.join(HERE, name + '.html'), 'w', encoding='utf-8') as f:
            f.write(HEAD.format(css=css, body='', cls=cls, html=html))
        print(name)
