# Fit Your Foursome round 3: AI scene ads (1080x1350, 1:1 safe zone x 64-1016, y 135-1215).
# The scene is a ChatGPT image in ai/; every word, the logo and the button are HTML so gw-safe.js still checks them.
# python build-ai.py writes gw-a*.html; python render-gw.py a renders them to out/ and checks the safe zones.
import os
import importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('gw', os.path.join(HERE, 'build-gw.py')); gw = importlib.util.module_from_spec(_s); _s.loader.exec_module(gw)
HEAD, LW, ENTER, FOOT, ENDS = gw.HEAD, gw.LW, gw.ENTER, gw.FOOT, gw.ENDS

CSS = ('.bg{{background-image:url(ai/{img});background-position:{pos}}}.shade{{background:{shade}}}'
       '.ad .giant,.ad .h,.ad .s,.ad .small,.ad .cap{{text-shadow:0 3px 28px rgba(0,0,0,.45)}}')
DARK = 'rgba(6,11,8,{})'


def grad(*stops):
    return 'linear-gradient(180deg,' + ','.join(f'{DARK.format(a)} {p}%' for p, a in stops) + ')'


ADS = {}


def ad(name, img, pos, shade, html):
    ADS[name] = (CSS.format(img=img, pos=pos, shade=shade), 'on-dark', '<div class="bg"></div><div class="shade"></div>' + html)



# A02 GOLD MINE: struck gold, wedge held up
ad('gw-a02-mine', 'ai-02-mine-v2.jpg', '50% 50%', grad((0, .45), (14, 0), (52, 0), (68, .6), (100, .95)), f'''
<div class="abs c" style="top:150px">{LW}</div>
<div class="abs c" style="top:800px"><h1 class="giant" style="font-size:200px">Strike gold</h1>
<p class="h" style="font-size:58px;margin-top:10px">Win new clubs for your whole foursome</p></div>
''' + FOOT.format(pos='bottom:150px', p='Free giveaway. Ends Nov 16.'))

# A03 LIQUID GOLD: the wedge out of a molten splash, clean black top
ad('gw-a03-liquid', 'ai-03-liquid-try1.jpg', '50% 100%;background-size:60% auto;background-color:#000', 'linear-gradient(90deg,#000 20%,rgba(0,0,0,0) 32%,rgba(0,0,0,0) 68%,#000 80%),radial-gradient(ellipse 60% 55% at 50% 62%,rgba(0,0,0,0) 60%,#000 100%),' + grad((0, 0), (78, 0), (100, .8)), f'''
<div class="abs c" style="top:150px">{LW}<p class="cap" style="margin-top:30px">Free giveaway</p>
<h1 class="giant" style="font-size:140px;margin-top:14px">Win 12 of these</h1>
<p class="s" style="margin-top:14px">3 for you. 3 for each of the buddies you pick.</p>
<p class="small" style="margin-top:6px">Plus a putter, a hybrid, 2 polos and 2 hats each.</p></div>
''' + FOOT.format(pos='bottom:150px', p=ENDS))

# A04 RAINBOW: the pot of gold is on the 18th green
ad('gw-a04-rainbow', 'ai-04-rainbow-try2.jpg', '50% 50%', grad((0, .55), (30, .2), (48, 0), (75, .25), (100, .9)), f'''
<div class="abs c" style="top:150px">{LW}<h1 class="giant" style="font-size:170px;margin-top:26px">Found it</h1>
<p class="h" style="font-size:58px;margin-top:10px">Win new clubs for you and 3 buddies</p></div>
<div class="sticker k" style="left:84px;top:500px;width:180px;height:180px;font-size:42px;transform:rotate(-10deg)">Free<br>give<br>away</div>
''' + FOOT.format(pos='bottom:150px', p=ENDS))


# A06 VAULT: the door swings open on shelves of wedges and putters
ad('gw-a06-vault', 'ai-06-vault-v2.jpg', '50% 50%', grad((0, .75), (30, .45), (44, 0), (80, 0), (100, .85)), f'''
<div class="abs c" style="top:150px">{LW}<p class="cap" style="margin-top:30px">Lucky Golf giveaway</p>
<h1 class="giant" style="font-size:150px;margin-top:14px">We opened<br>the vault</h1>
<p class="s" style="margin-top:14px">New clubs for you and 3 buddies. Free to enter.</p></div>
''' + FOOT.format(pos='bottom:150px', p='Ends Nov 16, 11:59 pm MT.'))



# A09 GOLD BUNKER: splash shot out of a bunker full of coins
ad('gw-a09-bunker', 'ai-09-bunker-v2.jpg', '50% 50%', 'radial-gradient(ellipse 70% 40% at 80% 20%,rgba(6,11,8,.35) 0%,rgba(6,11,8,0) 70%),' + grad((0, 0), (70, 0), (100, .75)), f'''
<div class="abs" style="left:560px;right:64px;top:150px;text-align:right"><img class="lg k" src="assets/logo-white.svg" style="margin-left:auto">
<p class="cap" style="margin-top:28px">Lucky Golf giveaway</p>
<h1 class="giant" style="font-size:160px;margin-top:12px">Splash<br>out</h1>
<p class="s" style="margin-top:14px">Win new clubs<br>for you and 3 buddies.</p></div>
''' + FOOT.format(pos='bottom:150px', p=ENDS))

# A10 SLOTS: three clovers on the reels, clubs pouring out of the tray
ad('gw-a10-slots', 'ai-10-slots-v2.jpg', '50% 50%', 'linear-gradient(90deg,rgba(6,11,8,.55) 0%,rgba(6,11,8,0) 60%),' + grad((0, .6), (22, .25), (32, 0), (72, 0), (100, .9)), f'''
<div class="abs" style="left:64px;right:420px;top:150px">{LW}<h1 class="giant" style="font-size:150px;margin-top:22px">Jackpot</h1></div>
<div class="abs" style="left:64px;right:64px;top:1000px"><p class="cap">Lucky Golf giveaway</p><p class="h" style="font-size:56px;margin-top:10px">New clubs for you and 3 buddies</p></div>
''' + FOOT.format(pos='bottom:150px', p=ENDS))

# A11 GOLDEN TICKET: held up at sunset, the buddies celebrating behind it
ad('gw-a11-ticket', 'ai-11-ticket-v2.jpg', '50% 50%', grad((0, .35), (22, .1), (30, 0), (62, 0), (80, .55), (100, .92)), f'''
<div class="abs c" style="top:150px">{LW}<h1 class="giant" style="font-size:170px;margin-top:20px">Admit 4</h1></div>
<div class="abs" style="left:360px;right:64px;top:920px;text-align:right"><p class="cap">Lucky Golf giveaway</p>
<p class="h" style="font-size:56px;margin-top:10px">New clubs for you<br>and 3 buddies</p></div>
''' + FOOT.format(pos='bottom:150px', p=ENDS))


# A13 THE WHOLE CARD WINS: a foursome losing it on 18, wedge up like a trophy
ad('gw-a13-eighteen', 'ai-13-eighteen-v2.jpg', '50% 50%', 'radial-gradient(ellipse 60% 42% at 82% 30%,rgba(6,11,8,.5) 0%,rgba(6,11,8,.25) 55%,rgba(6,11,8,0) 85%),' + grad((0, .2), (30, 0), (72, 0), (100, .85)), f'''
<div class="abs" style="left:640px;right:64px;top:150px;text-align:right"><img class="lg k" src="assets/logo-white.svg" style="margin-left:auto">
<p class="cap" style="margin-top:28px">Lucky Golf giveaway</p>
<h1 class="giant" style="font-size:132px;margin-top:12px">Whole<br>card<br>wins</h1>
<p class="s" style="margin-top:14px">New clubs for you and<br>the 3 buddies you pick.</p></div>
''' + FOOT.format(pos='bottom:150px', p=ENDS))

if __name__ == '__main__':
    for name, (css, cls, html) in ADS.items():
        with open(os.path.join(HERE, name + '.html'), 'w', encoding='utf-8') as f:
            f.write(HEAD.format(css=css, body='', cls=cls, html=html))
        print(name)
