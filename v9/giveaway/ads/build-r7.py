# Fit Your Foursome round 7 (1080x1350, every word inside x 64-1016, y 135-1215). Words: COPY-R6.md, approved by Cole, word for word.
# Ad 1 is gw-r7-01-mega.html (hand built on the checked ChatGPT scene). This file writes the rest: gw-r7-NN-*.html.
# Product pictures are real photos (Shopify heroes in truth/, shoot photos in assets/) or checked ChatGPT scenes in ai/r7/.
# python build-r7.py && python render-gw.py r7-
import os
import importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('gw', os.path.join(HERE, 'build-gw.py')); gw = importlib.util.module_from_spec(_s); _s.loader.exec_module(gw)
HEAD, LW, LI = gw.HEAD, gw.LW, gw.LI


def btn(t):
    return f'<span class="cta k">{t}</span>'


CSS = '''.tsh{text-shadow:0 4px 30px rgba(0,0,0,.55)}
.x{font-variation-settings:'wdth' 62;font-weight:800;text-transform:uppercase;line-height:.86;letter-spacing:-.01em;margin:0}
.hh{font-variation-settings:'wdth' 66;font-weight:800;line-height:.95;letter-spacing:-.01em;margin:0}
.sb{font-size:36px;font-weight:600;line-height:1.25;margin:0}
.photo{position:absolute;inset:0;background-size:cover;background-repeat:no-repeat}
'''
ADS = {}


def ad(name, cls, html, css=''):
    ADS[name] = (CSS + css, cls, html)


# 02 TAKOMO STUDIO: the prize on grey, giant GIVEAWAY, label (scene ai/r7/ad02.png, ChatGPT, checked head by head: ai/r7/qa-ad02)
STUDIO = '''.ad{background:radial-gradient(ellipse 70% 60% at 50% 40%,#C9C9CA 0%,#B4B4B4 60%,#9E9E9E 100%)}
.scene{position:absolute;background:url(ai/r7/ad02.png) 0 0/100% 100% no-repeat;
  -webkit-mask:linear-gradient(90deg,transparent 0,#000 9%,#000 91%,transparent 100%),linear-gradient(180deg,#000 82%,transparent 100%);-webkit-mask-composite:source-in;
  mask:linear-gradient(90deg,transparent 0,#000 9%,#000 91%,transparent 100%) intersect,linear-gradient(180deg,#000 82%,transparent 100%)}'''
ad('gw-r7-02-studio', '', f'''<div class="scene" style="left:130px;top:-40px;width:820px;height:1230px"></div>
<div class="abs c" style="bottom:170px"><p class="cap" style="color:rgba(23,20,15,.75)">Lucky Golf &middot; Fit Your Foursome edition</p>
<h1 class="x" style="font-size:250px;margin-top:14px">Giveaway</h1></div>''', STUDIO)

# 03 TAKOMO SIGN UP TO WIN: same studio scene, headline on top, the prize below it
ad('gw-r7-03-signup', '', f'''<div class="scene" style="left:130px;top:300px;width:820px;height:1230px"></div>
<div class="shade" style="background:linear-gradient(180deg,#B9B9BA 0%,#C2C2C3 30%,rgba(194,194,195,0) 44%)"></div>
<div class="abs c" style="top:162px"><h1 class="x" style="font-size:150px">Sign up to win</h1>
<p class="sb" style="margin-top:20px">4 sets of Lucky clubs. One of them's yours.</p></div>''', STUDIO)

# 04 ONE SET LAID OUT: the real product photos on white, each with its callout, the dry last line on its own
def item(x, y, w, img, a, b, blend=True):
    return (f'<img class="cut" src="{img}" style="left:{x}px;top:{y}px;width:{w}px;{"mix-blend-mode:multiply;" if blend else ""}filter:none">'
            f'<div class="cl abs" style="left:{x + 10}px;top:{y + w + 6}px;width:{w - 20}px"><b>{a}</b><span>{b}</span></div>')


ad('gw-r7-04-laidout', '', f'''<div class="abs c" style="top:162px"><h1 class="x" style="font-size:112px">Everything here,<br>times four.</h1></div>
{item(64, 380, 300, 'truth/carver-back.jpg', '3 Carver 02 wedges', 'spin that checks up')}
{item(390, 380, 300, 'truth/mallet-top.jpg', 'Eclipse putter', 'fully milled, rolls pure')}
{item(716, 380, 300, 'truth/stryker-crown.jpg', 'Stryker hybrid', "your 4-iron's replacement")}
<img class="cut" src="truth/P1.jpg" style="left:40px;top:800px;width:230px;mix-blend-mode:multiply;filter:none">
<img class="cut" src="truth/P4.jpg" style="left:230px;top:800px;width:230px;mix-blend-mode:multiply;filter:none">
<img class="cut" src="truth/H1.jpg" style="left:430px;top:820px;width:230px;mix-blend-mode:multiply;filter:none">
<img class="cut" src="truth/H2.jpg" style="left:610px;top:820px;width:230px;mix-blend-mode:multiply;filter:none">
<div class="cl abs" style="left:74px;top:1040px;width:560px"><b>2 polos, 2 hats</b><span>for the photo</span></div>
<div class="cl abs" style="left:700px;top:1040px;width:316px"><b>Your 3 buddies</b><span>bring your own</span></div>''',
   '''.ad{background:#fff}
.cl{display:flex;flex-direction:column;padding-top:10px;border-top:3px solid var(--ink)}
.cl b{font-variation-settings:'wdth' 74;font-weight:800;text-transform:uppercase;font-size:30px;line-height:1.05}
.cl span{font-size:25px;font-weight:500;color:rgba(23,20,15,.7);margin-top:4px}''')

# 05 BIG TYPE ON GREEN: the number, free, the button
ad('gw-r7-05-number', 'on-dark', f'''<div class="abs c" style="top:150px">{LW}</div>
<div class="abs" style="left:64px;right:64px;top:300px"><h1 class="x" style="font-size:300px;line-height:.82">$3,708</h1>
<h2 class="x" style="font-size:150px;margin-top:18px">in new clubs.</h2>
<h2 class="x" style="font-size:150px;margin-top:6px">Free.</h2></div>
<div class="abs" style="left:64px;bottom:150px">{btn('Enter free')}</div>''', '.ad{background:var(--green)}')

# 06 GROUP CHAT
def chat(msgs):
    return ''.join(f'<div class="msg {"out" if who == "You" else "in"}">' + ('' if who == 'You' else f'<i>{who}</i>') + f'{t}</div>' for who, t in msgs)


ad('gw-r7-06-chat', 'on-dark', f'''<div class="phone" style="left:110px;right:110px;top:200px;height:700px"><div class="bar"><b>The Foursome</b><span>4 people</span></div>
<div style="padding-top:40px">{chat([('You', 'entered the whole group in this'), ('Buddy 1', "what's the catch"), ('You', 'no catch. if I win you all get new clubs'), ('Buddy 2', 'always said you were my favorite')])}</div></div>
<div class="abs c" style="top:980px">{btn('Enter free &middot; Ends Nov 16')}</div>''',
   '.ad{background:var(--green)}.msg{font-size:34px;padding:14px 24px;max-width:84%}.msg i{font-size:20px}')

# 08 NOTES APP LIST
notes = ('<div class="notes"><p class="nt">Who gets the other 3 sets</p><p>1. Me</p><p>2. Whoever\'s driving</p><p>3. Guy who books the tee times</p>'
         '<p>4. <s>Dave</s> (still owes me $20)</p></div>')
ad('gw-r7-08-notes', '', f'''<div class="phone" style="left:110px;right:110px;top:230px;height:640px">{notes}</div>
<div class="abs c" style="top:960px">{btn('Enter free')}</div>''', '.ad{background:#F4F2EE}.notes p{font-size:50px;margin:20px 0}.notes .nt{font-size:58px;margin-bottom:36px}')

# 09 HANG ELEVEN: one real photo, quiet type
ad('gw-r7-09-one-entry', 'on-dark', f'''<div class="photo" style="background-image:url(assets/walk-off-green.webp);background-position:50% 40%"></div>
<div class="shade" style="background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,0) 32%,rgba(0,0,0,0) 62%,rgba(0,0,0,.75) 100%)"></div>
<div class="abs c tsh" style="top:150px">{LW}</div>
<div class="abs c tsh" style="bottom:140px"><h1 class="hh" style="font-size:116px">Four sets. One entry.</h1>
<p class="sb" style="margin-top:20px">You and 3 golf buddies. Free to enter.</p></div>''')

# 11 SCORECARD: how entries stack
ad('gw-r7-11-scorecard', 'on-dark', f'''<div class="abs c" style="top:162px"><h1 class="x" style="font-size:150px">More buddies,<br>more chances.</h1></div>
<table class="card" style="left:90px;top:560px;width:900px"><tr><th>Hole</th><th>What you do</th><th>Entries</th></tr>
<tr><td>1</td><td>Enter</td><td class="big">+1</td></tr><tr><td>2</td><td>Add your phone</td><td class="big">+2</td></tr>
<tr><td>3</td><td>Every buddy who enters with your link</td><td class="big">+3</td></tr></table>''',
   '.ad{background:var(--green)}.card th{font-size:22px;letter-spacing:.12em;text-transform:uppercase}.card td{font-size:34px;padding:26px 18px}.card td.big{font-variation-settings:\'wdth\' 62;font-weight:800;font-size:64px}')

# 12 SHARE SHEET
share = ''.join(f'<div class="ap"><i style="background:{c}"></i><span>{n}</span></div>' for n, c in [('Messages', '#34C759'), ('Mail', '#0A84FF'), ('WhatsApp', '#25D366'), ('Copy link', '#8E8E93')])
ad('gw-r7-12-share', '', f'''<div class="abs c" style="top:162px"><h1 class="x" style="font-size:104px">Every buddy you send in is 3 more entries.</h1></div>
<div class="phone" style="left:170px;right:170px;top:500px;height:520px;background:#F2F2F7"><div class="lk"><b>luckygolf.com/pages/giveaway</b><span>Your link</span></div>
<div class="aps">{share}</div></div>
<div class="abs c" style="top:1080px">{btn('Get your link')}</div>''',
   '''.ad{background:#F4F2EE}.lk{background:#fff;border-radius:16px;padding:22px 24px;margin-top:20px}.lk b{display:block;font-size:26px}.lk span{font-size:20px;color:#888}
.aps{display:flex;justify-content:space-between;margin-top:46px}.ap{text-align:center;width:22%}.ap i{display:block;width:96px;height:96px;border-radius:22px;margin:0 auto 10px}.ap span{font-size:19px}''')

# 13 RECEIPT
lines = [('3 Carver 02 wedges', '$297'), ('Eclipse putter', '$229'), ('Stryker hybrid', '$209'), ('2 polos', '$134'), ('2 hats', '$58')]
rc = ''.join(f'<div class="ln"><span>{a}</span><span>{b}</span></div>' for a, b in lines)
ad('gw-r7-13-receipt', '', f'''<div class="receipt" style="left:170px;top:170px;width:740px;transform:rotate(-1.5deg)"><div class="rh">Fit Your Foursome</div>{rc}
<div class="ln rule"><span>x4</span><span></span></div><div class="ln big"><span>Total</span><span>$3,708</span></div>
<div class="ln pay"><span>You pay</span><span>$0.00</span></div></div>
<p class="note k" style="right:90px;top:1000px">read that last line again</p>''',
   '''.ad{background:#E6E3DE}.receipt .ln{font-size:34px;padding:12px 0}.receipt .ln.big,.receipt .ln.pay{font-size:46px}.receipt .rh{font-size:26px}
.note{position:absolute;font-family:'Segoe Print','Bradley Hand',cursive;font-size:44px;color:#B3261E;transform:rotate(-5deg)}''')

# 14 TAKOMO TPC: black and white photo, stacked type, pill
ad('gw-r7-14-tpc', '', f'''<div class="photo" style="background-image:url(assets/green-read-fit.webp);background-position:42% 100%;filter:grayscale(1) contrast(1.05) brightness(1.05)"></div>
<div class="shade" style="background:linear-gradient(180deg,#fff 0%,rgba(255,255,255,.92) 30%,rgba(255,255,255,0) 50%)"></div>
<div class="abs c" style="top:162px"><h1 class="x" style="font-size:118px">You &amp; 3 buddies</h1>
<h1 class="x" style="font-size:118px;margin-top:6px">on new Lucky clubs</h1>
<p class="pill k" style="margin-top:30px;background:var(--ink);color:var(--off)">Free giveaway. Enter by Nov 16.</p></div>''')

# 15 PUTTER ON THE GREEN
ad('gw-r7-15-putter', 'on-dark', f'''<div class="photo" style="background-image:url(truth/putter-green.jpg);background-position:50% 70%"></div>
<div class="shade" style="background:linear-gradient(180deg,rgba(0,0,0,.7) 0%,rgba(0,0,0,.35) 30%,rgba(0,0,0,0) 45%)"></div>
<div class="abs c tsh" style="top:162px"><h1 class="hh" style="font-size:96px">Your group's been three-putting for years.</h1>
<p class="sb" style="margin-top:22px">Here are 4 new putters. Free to enter.</p></div>''')

# 16 LAZRUS: clubs on course, headline, boxed tag
ad('gw-r7-16-short-game', 'on-dark', f'''<div class="photo" style="background-image:url(assets/two-gold-wedges.webp);background-position:55% 60%"></div>
<div class="shade" style="background:linear-gradient(180deg,rgba(0,0,0,.65) 0%,rgba(0,0,0,0) 38%)"></div>
<div class="abs c tsh" style="top:162px"><h1 class="x" style="font-size:124px">Win your whole group<br>a short game.</h1></div>
<div class="abs c" style="bottom:150px"><span class="box k">Free entry</span></div>''',
   '.box{display:inline-block;border:4px solid var(--off);padding:16px 34px;font-variation-settings:\'wdth\' 74;font-weight:800;text-transform:uppercase;font-size:40px;letter-spacing:.06em;background:rgba(0,0,0,.35)}')

# 17 CARVER MACRO
ad('gw-r7-17-twelve', 'on-dark', f'''<div class="photo" style="background-image:url(truth/carver-back.jpg);background-size:150%;background-position:65% 70%"></div>
<div class="shade" style="background:linear-gradient(180deg,rgba(0,0,0,.75) 0%,rgba(0,0,0,.2) 34%,rgba(0,0,0,0) 50%)"></div>
<div class="abs c tsh" style="top:162px"><h1 class="x" style="font-size:150px">12 of these are going out.</h1>
<p class="sb" style="margin-top:20px">3 for you. 3 for each buddy you pick.</p></div>''')

# 18 VICE WALL + CARDS
wall = ''.join(f'<div class="wl" style="top:{-30 + i * 172}px;left:{-40 - (i % 2) * 200}px"></div>' for i in range(8))
cards = ''.join(f'<div class="vc" style="left:{x}px;top:{y}px;width:300px;height:380px;transform:rotate({r}deg)"><span class="vn">0{n}</span><img src="truth/{f}"><span class="vl k">{t}</span></div>'
                for n, (x, y, r, f, t) in enumerate([(70, 520, -5, 'carver-back.jpg', 'Carver 02 wedges'), (390, 490, 2, 'mallet-top.jpg', 'Eclipse putter'), (710, 520, 6, 'stryker-crown.jpg', 'Stryker hybrid')], 1))
ad('gw-r7-18-vice', 'on-dark', f'''{wall}<div class="abs c" style="top:162px"><h1 class="x" style="font-size:200px">Giveaway</h1></div>{cards}
<div class="sticker k" style="left:440px;top:960px;width:200px;height:200px;font-size:96px">x4</div>''',
   '''.ad{background:var(--green)}
.wl::before{content:'Giveaway Giveaway Giveaway'}
.wl{position:absolute;white-space:nowrap;font-variation-settings:'wdth' 62;font-weight:800;text-transform:uppercase;font-size:200px;line-height:1;color:transparent;-webkit-text-stroke:2px rgba(244,243,240,.18)}
.vc{position:absolute;background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 30px 50px -24px rgba(0,0,0,.7)}
.vc img{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover}
.vn{position:absolute;left:16px;top:6px;z-index:1;font-variation-settings:'wdth' 62;font-weight:800;font-size:90px;line-height:1;color:transparent;-webkit-text-stroke:2px rgba(23,20,15,.5)}
.vl{position:absolute;left:50%;bottom:16px;transform:translateX(-50%);background:var(--ink);color:var(--off);border-radius:8px;padding:10px 16px;white-space:nowrap;
  font-variation-settings:'wdth' 74;font-weight:800;text-transform:uppercase;letter-spacing:.05em;font-size:22px;line-height:1;z-index:1}''')

# 19 STRYKER
ad('gw-r7-19-stryker', 'on-dark', f'''<div class="photo" style="background-image:url(truth/stryker-course.jpg);background-position:45% 60%"></div>
<div class="shade" style="background:linear-gradient(180deg,rgba(0,0,0,.75) 0%,rgba(0,0,0,.3) 32%,rgba(0,0,0,0) 46%)"></div>
<div class="abs c tsh" style="top:162px"><h1 class="hh" style="font-size:104px">Four 4-irons are about to retire.</h1>
<p class="sb" style="margin-top:20px">Win a Stryker for you and 3 buddies.</p></div>''')

# 20 SUNSET COURSE
ad('gw-r7-20-first-tee', 'on-dark', f'''<div class="photo" style="background-image:url(assets/fit-sunset.webp);background-position:50% 40%"></div>
<div class="shade" style="background:linear-gradient(180deg,rgba(0,0,0,.5) 0%,rgba(0,0,0,0) 30%,rgba(0,0,0,0) 60%,rgba(0,0,0,.7) 100%)"></div>
<div class="abs c tsh" style="top:150px">{LW}</div>
<div class="abs c tsh" style="bottom:150px"><h1 class="hh" style="font-size:110px">First tee. Four new sets.</h1>
<div style="margin-top:34px">{btn('Enter free')}</div></div>''')

# 21 COCKY BIG TYPE
ad('gw-r7-21-somebody', '', f'''<div class="abs" style="left:64px;right:64px;top:290px"><h1 class="x" style="font-size:186px">Somebody's foursome is winning this.</h1>
<p class="hh" style="font-size:96px;margin-top:50px;color:var(--gold-text)">Might as well be yours.</p></div>
<div class="abs" style="left:64px;bottom:150px">{LI}</div>''', '.ad{background:#F4F2EE}')

# 22 CALENDAR (hold for Nov 10+)
days = ''.join(f'<div class="dy{" on" if d == 16 else ""}"><i>{w}</i>{d}</div>' for w, d in [('Mon', 10), ('Tue', 11), ('Wed', 12), ('Thu', 13), ('Fri', 14), ('Sat', 15), ('Sun', 16)])
ad('gw-r7-22-sunday', '', f'''<div class="abs c" style="top:162px"><h1 class="x" style="font-size:170px">Ends Sunday.</h1>
<p class="sb" style="margin-top:20px">Win Lucky clubs for you and 3 buddies. Free.</p></div>
<div class="cal abs" style="left:64px;right:64px;top:520px">{days}</div>
<div class="abs c" style="top:760px"><span class="sixteen">16</span></div>''',
   '''.ad{background:#F4F2EE}.cal{display:flex;gap:10px}.dy{flex:1;background:#fff;border-radius:12px;text-align:center;padding:14px 0;font-variation-settings:'wdth' 62;font-weight:800;font-size:56px;color:rgba(23,20,15,.35)}
.dy i{display:block;font-style:normal;font-size:18px;letter-spacing:.14em;text-transform:uppercase;font-weight:700}.dy.on{background:var(--ink);color:var(--off)}
.sixteen{font-variation-settings:'wdth' 62;font-weight:800;font-size:420px;line-height:.8;color:var(--ink)}''')

# 23 GROUP CHAT, LAST CALL (hold for Nov 10+)
ad('gw-r7-23-last-call', 'on-dark', f'''<div class="phone" style="left:110px;right:110px;top:330px;height:560px"><div class="bar"><b>The Foursome</b><span>4 people</span></div>
<div style="padding-top:60px">{chat([('You', 'giveaway ends Sunday'), ('Buddy 1', 'you entered us right'), ('You', '...entering us now')])}</div></div>''',
   '.ad{background:var(--green)}.msg{font-size:38px;padding:16px 26px;max-width:84%}.msg i{font-size:20px}')

if __name__ == '__main__':
    for f in os.listdir(HERE):
        if f.startswith('gw-r7-') and f.endswith('.html') and not f.startswith('gw-r7-01'):
            os.remove(os.path.join(HERE, f))
    for name, (css, cls, html) in ADS.items():
        with open(os.path.join(HERE, name + '.html'), 'w', encoding='utf-8') as fh:
            fh.write(HEAD.format(css=css, body='', cls=cls, html=html))
    print(len(ADS), 'written')
