# Mega Giveaway R9: built from Takomo's "MEGA GIVEAWAY" poster. Copy = COPY-R9.md (approved by Cole 2026-10-14).
# Picture: ai/r8/ad01-final-src.png (Astra, already paid for), QA'd at 100% in ai/r9/qa/.
# python build-r9.py && python render-gw.py r9- s9-
import os
HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = open(os.path.join(HERE, 'assets', 'logo-white.svg'), encoding='utf-8').read()

HEAD = '''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="ads.css"><link rel="stylesheet" href="gw.css"><style>
.ad{background:#0A0806;overflow:hidden;color:#F4F3F0}
.scene{position:absolute;background:url(ai/r8/ad01-final-src.png) 0 0/100% 100% no-repeat}
.fade{position:absolute;left:0;right:0}
.logo{display:block;margin:0 auto}.logo svg{height:100%;width:auto;display:block;margin:0 auto}
.mega{font-variation-settings:'wdth' 62;font-weight:800;text-transform:uppercase;line-height:.82;letter-spacing:-.012em;text-align:center}
.sub{font-variation-settings:'wdth' 70;font-weight:800;text-transform:uppercase;letter-spacing:.005em;line-height:1.05;text-align:center}
.end{font-weight:600;text-align:center;color:rgba(244,243,240,.78)}
.tsh{text-shadow:0 4px 34px rgba(0,0,0,.8)}
'''


def page(cls, css, body):
    return HEAD + css + f'</style></head><body class="{cls}"><div class="ad">{body}</div><script src="gw-safe.js"></script></body></html>'


ADS = {}
# 4:5 feed. Headline block on black, the set under it.
ADS['gw-r9-01-mega'] = page('', '''
.scene{left:141px;top:92px;width:799px;height:1198px;-webkit-mask:linear-gradient(90deg,transparent 0,#000 9%,#000 91%,transparent 100%),linear-gradient(0deg,transparent 0,#000 7%);-webkit-mask-composite:source-in}
.fade.t{top:0;height:560px;background:linear-gradient(180deg,#0A0806 0%,rgba(10,8,6,.9) 55%,rgba(10,8,6,0) 100%)}
.fade.s{inset:0;background:linear-gradient(90deg,rgba(10,8,6,.55),rgba(10,8,6,0) 18%,rgba(10,8,6,0) 82%,rgba(10,8,6,.55))}
''', f'''<div class="scene"></div><div class="fade t"></div><div class="fade s"></div>
<div class="abs c tsh" style="top:138px"><div class="logo k" style="height:38px">{LOGO}</div>
<h1 class="mega" style="font-size:196px;margin-top:18px">Mega<br>Giveaway</h1></div>
<div class="abs c tsh" style="top:1126px"><p class="sub" style="font-size:42px">Win new Lucky clubs for you and 3 buddies</p>
<p class="end" style="font-size:27px;margin-top:10px">Ends Nov 16</p></div>''')

# 9:16 story. Same order as Takomo's story: logo, giant head, the set, the line.
ADS['gw-s9-01-mega'] = page('story', '''
.scene{left:28px;top:430px;width:1024px;height:1536px;-webkit-mask:linear-gradient(90deg,transparent 0,#000 6%,#000 94%,transparent 100%),linear-gradient(0deg,transparent 0,#000 8%);-webkit-mask-composite:source-in}
.fade.t{top:0;height:1000px;background:linear-gradient(180deg,#0A0806 0%,#0A0806 30%,rgba(10,8,6,.85) 75%,rgba(10,8,6,0) 100%)}
.fade.s{inset:0;background:linear-gradient(90deg,rgba(10,8,6,.5),rgba(10,8,6,0) 16%,rgba(10,8,6,0) 84%,rgba(10,8,6,.5))}
''', f'''<div class="scene"></div><div class="fade t"></div><div class="fade s"></div>
<div class="abs c tsh" style="top:290px"><div class="logo k" style="height:44px">{LOGO}</div>
<h1 class="mega" style="font-size:236px;margin-top:26px">Mega<br>Giveaway</h1>
<p class="sub" style="font-size:46px;margin-top:34px">Win new Lucky clubs for you and 3 buddies</p>
<p class="end" style="font-size:30px;margin-top:12px">Ends Nov 16</p></div>''')

# R9b: Takomo's MEGA GIVEAWAY layout redone in Lucky: Astra scene ai/r9/mega01-fix.png (Lucky bag, gold clubs, a foursome walking in),
# hybrid replaced with the real Shopify Stryker cutout -> ai/r9/mega02-real.png (941x1672). QA in ai/r9/qa/.
BAG = '''
.scene{background-image:url(ai/r9/mega02-real.png);-webkit-mask:linear-gradient(90deg,transparent 0,#000 12%,#000 88%,transparent 100%),linear-gradient(180deg,transparent 0,#000 10%);-webkit-mask-composite:source-in}
.end{color:rgba(244,243,240,.82)}
'''
ADS['gw-r9-02-bag'] = page('', BAG + '''.scene{left:190px;top:140px;width:700px;height:1244px}''', f'''<div class="scene"></div>
<div class="abs c tsh" style="top:135px"><div class="logo k" style="height:36px">{LOGO}</div>
<h1 class="mega" style="font-size:154px;margin-top:16px">Mega<br>Giveaway</h1></div>
<div class="abs c tsh" style="top:1132px"><p class="sub" style="font-size:42px">Win new Lucky clubs for you and 3 buddies</p>
<p class="end" style="font-size:27px;margin-top:8px">Ends Nov 16</p></div>''')
ADS['gw-s9-02-bag'] = page('story', BAG + '''.scene{left:0;top:392px;width:1080px;height:1919px;-webkit-mask:linear-gradient(180deg,transparent 0,#000 12%)}''', f'''<div class="scene"></div>
<div class="abs c tsh" style="top:280px"><div class="logo k" style="height:42px">{LOGO}</div>
<h1 class="mega" style="font-size:212px;margin-top:22px">Mega<br>Giveaway</h1>
<p class="sub" style="font-size:44px;margin-top:28px">Win new Lucky clubs for you and 3 buddies</p>
<p class="end" style="font-size:29px;margin-top:10px">Ends Nov 16</p></div>''')

# R9 ad 3: Takomo "Back to Golf" staging. Astra empty locker room ai/r9/scene02.png + real Shopify product photos (ai/r9/compose2.py).
LOCK = '''
.bgimg{position:absolute;inset:0;background-size:100% 100%;background-repeat:no-repeat}
.top{position:absolute;left:0;right:0;top:0;height:420px;background:linear-gradient(180deg,rgba(10,8,6,.55),rgba(10,8,6,0))}
.banner{left:40px;right:40px;padding:22px 30px 26px}
.banner h1{font-variation-settings:'wdth' 66;font-weight:800;text-transform:uppercase;line-height:.9;letter-spacing:-.005em}
.sticker{transform:rotate(-8deg)}
.tag{font-size:25px;padding:9px 14px 9px 28px}
'''
def stk(size, fs):
    return f'<div class="sticker k" style="width:{size}px;height:{size}px;font-size:{fs}px">Mega<br>Giveaway</div>'
LAB = '''.lab{position:absolute;font-variation-settings:'wdth' 72;font-weight:800;text-transform:uppercase;letter-spacing:.02em;font-size:30px;line-height:1.05;
  color:#F4F3F0;text-shadow:0 2px 14px rgba(0,0,0,.9),0 0 4px rgba(0,0,0,.6);white-space:nowrap}
.lab small{display:block;font-size:22px;font-weight:600;letter-spacing:.01em;text-transform:none;opacity:.9}
.lab i{position:absolute;width:3px;background:#F4F3F0;box-shadow:0 0 8px rgba(0,0,0,.7)}'''
def lab(x, y, t, sub='', line=None):
    ln = f'<i style="{line}"></i>' if line else ''
    sb = f'<small>{sub}</small>' if sub else ''
    return f'<div class="lab" style="left:{x}px;top:{y}px">{t}{sb}{ln}</div>'
SC4 = '''.ad{background:#0A0806}
.sc{position:absolute;background:url(ai/r9/scene04.png) no-repeat}
.feed .sc{left:102px;top:-130px;width:876px;height:1557px;-webkit-mask:linear-gradient(90deg,transparent 0,#000 9%,#000 91%,transparent 100%)}
.story .sc{left:0;top:0;width:1080px;height:1919px}
.sc{background-size:100% 100%}'''
CLUBS = '3 Carver 02 wedges<br>Eclipse putter<br>Stryker hybrid'
ADS['gw-r9-03-locker'] = page('feed', LOCK + LAB + SC4, f'''<div class="sc"></div>
<div class="banner" style="top:152px;left:170px;right:60px;padding:16px 24px 20px"><h1 style="font-size:50px">You and 3 buddies could<br>win all of this</h1></div>
<div class="abs" style="left:84px;top:146px">{stk(124,25)}</div>
{lab(770,520,'2 Classic Polos')}
{lab(140,930,'2 hats')}
<div class="lab" style="left:120px;top:1110px;font-size:24px;line-height:1.25">{CLUBS}</div>
<div class="abs" style="left:880px;top:960px">{stk(112,38).replace('Mega<br>Giveaway','x4')}</div>
{lab(828,1080,'One set<br>each')}''')
ADS['gw-s9-03-locker'] = page('story', LOCK + LAB + SC4, f'''<div class="sc"></div>
<div class="banner" style="top:300px;left:150px;right:46px"><h1 style="font-size:58px">You and 3 buddies could<br>win all of this</h1></div>
<div class="abs" style="left:76px;top:296px">{stk(136,27)}</div>
{lab(790,700,'2 Classic Polos')}
{lab(150,1190,'2 hats')}
<div class="abs" style="left:870px;top:1110px">{stk(118,40).replace('Mega<br>Giveaway','x4')}</div>
{lab(770,1215,'One set each')}''')

if __name__ == '__main__':
    for n, h in ADS.items():
        open(os.path.join(HERE, n + '.html'), 'w', encoding='utf-8').write(h)
        print('wrote', n)
