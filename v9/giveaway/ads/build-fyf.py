# Builds the 15 Fit Your Foursome giveaway ads (fyf-01..15) + 3 stories as HTML from REAL photos and cutouts only.
# Render: python build-fyf.py  (writes the .html files), then render-fyf.ps1 renders them all to out/.
import os
HERE = os.path.dirname(os.path.abspath(__file__))
PRIZE = "Each of you gets 3 Carver wedges, an Eclipse putter, the Stryker hybrid, 2 polos and 2 hats."
CHIPS = '<div class="chips"><span><b>3</b>Wedges</span><span><b>1</b>Putter</span><span><b>1</b>Hybrid</span><span><b>2</b>Polos</span><span><b>2</b>Hats</span></div>'
HEAD = '<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="ads.css"><link rel="stylesheet" href="fyf.css"><style>{css}</style></head><body class="{body}"><div class="ad">{html}</div></body></html>'
LOGO_W = '<img class="logo-img" src="assets/logo-white.svg">'
LOGO_I = '<img class="logo-img" src="assets/logo-ink.svg">'
EYE = '<p class="eyebrow">Fit Your Foursome &middot; Free giveaway</p>'
ENDS = '<div class="row"><p>{p}</p><span class="cta">Enter free</span></div>'


def photo(bg, pos, h1, sub, size=128, chips=True, foot='Over $3,500 in gear.<br>Ends Nov 16.', story=False, extra=''):
    css = f".bg{{background-image:url(assets/{bg});background-position:{pos}}} .copy h1{{font-size:{size}px}}"
    html = (f'<div class="bg"></div><div class="shade"></div>{LOGO_W}<div class="copy">{EYE}'
            f'<h1 class="d">{h1}</h1>' + (f'<p class="sub">{sub}</p>' if sub else '') +
            (CHIPS if chips else '') + ENDS.format(p=foot) + f'</div>{extra}')
    return css, html, 'photo' + (' story' if story else '')


def phone(inner, h1, size=104, foot='Over $3,500 in gear. Ends Nov 16.', top=True):
    css = f".tile h1{{font-size:{size}px}}"
    html = (f'{LOGO_I if top else ""}<div class="tile"><p class="eyebrow">Fit Your Foursome &middot; Free giveaway</p>'
            f'<h1 class="d">{h1}</h1></div><div class="phone">{inner}</div>'
            f'<div class="foot">{ENDS.format(p=foot)}</div>')
    return css, html, 'light'


ADS = {}

# 01 prize stack, x4 (cutouts only)
ADS['fyf-01'] = ('', '''<div class="top"><p class="eyebrow ink">Fit Your Foursome &middot; Free giveaway</p><h1 class="d" style="font-size:150px;margin-top:26px">Win all of this.<br>Times four.</h1></div>
<div class="stage">
 <img class="cut" src="assets/lg-polo-nightshade-cut.webp" style="left:40px;top:150px;width:330px;transform:rotate(-6deg)">
 <img class="cut" src="assets/lg-polo-signature-black-cut.webp" style="left:230px;top:170px;width:330px;transform:rotate(4deg)">
 <img class="cut" src="assets/lg-gold-full-cut.webp" style="left:520px;top:-30px;width:300px;transform:rotate(-14deg)">
 <img class="cut" src="assets/lg-gold-full-cut.webp" style="left:600px;top:-10px;width:300px">
 <img class="cut" src="assets/lg-gold-full-cut.webp" style="left:680px;top:10px;width:300px;transform:rotate(14deg)">
 <img class="cut" src="assets/stryker-card.webp" style="left:560px;top:250px;width:290px;transform:rotate(-10deg)">
 <img class="cut" src="assets/lg-mallet-full-cut.webp" style="left:790px;top:240px;width:280px;transform:rotate(8deg)">
 <img class="cut" src="assets/lg-hat-black-gold-classic-cut.webp" style="left:70px;top:-10px;width:250px;transform:rotate(-8deg)">
 <img class="cut" src="assets/lg-hat-white-gold-classic-cut.webp" style="left:290px;top:0;width:230px;transform:rotate(6deg)">
</div><div class="x4"><span>x4</span></div>
<div class="bottom">''' + CHIPS + '''<div class="row"><p>One of you wins, then picks the other three.<br>Over $3,500 in gear. Ends Nov 16.</p><span class="cta">Enter free</span></div></div>''', 'light')

# 02 sunset putt
ADS['fyf-02'] = photo('putt-sunset.webp', '58% 50%', 'Win new clubs for your whole foursome', '', 128,
                      foot='Each of you. Over $3,500 in gear.<br>Ends Nov 16.')

# 03 the set, itemized
ADS['fyf-03'] = ('', '''<div class="top"><p class="eyebrow ink">Fit Your Foursome &middot; Free giveaway</p><h1 class="d" style="font-size:132px;margin-top:24px">Over $900 a set.<br>Times four.</h1></div>
<div class="receipt"><p class="rh">One set. Four of them.</p>
 <div class="ln"><span>3 Carver wedges</span><b>$297</b></div>
 <div class="ln"><span>Eclipse putter</span><b>$229</b></div>
 <div class="ln"><span>Stryker hybrid</span><b>$209</b></div>
 <div class="ln"><span>2 Classic Polos</span><b>$134</b></div>
 <div class="ln"><span>2 Lucky hats</span><b>$58</b></div>
 <div class="ln tot"><span>One set</span><b>$927</b></div>
 <div class="ln tot gold"><span>All four of you</span><b>$3,708</b></div></div>
<img class="cut" src="assets/lg-gold-full-cut.webp" style="left:620px;top:420px;width:330px;transform:rotate(-10deg)">
<img class="cut" src="assets/stryker-card.webp" style="left:700px;top:640px;width:300px;transform:rotate(8deg)">
<img class="cut" src="assets/lg-mallet-full-cut.webp" style="left:640px;top:820px;width:290px;transform:rotate(-6deg)">
<div class="bottom"><div class="row"><p>Free to enter. One of you wins and<br>picks the other three. Ends Nov 16.</p><span class="cta">Enter free</span></div></div>''', 'light')

# 04 group chat
chat = '''<div class="bar"><b>the boys</b><span>Dave, Tony, Mike</span></div>
<div class="msg in"><i>Mike</i>lucky is giving new clubs to a whole foursome</div>
<div class="msg in"><i>Dave</i>like all four of us?</div>
<div class="msg in"><i>Mike</i>one guy wins and picks the other three</div>
<div class="msg in pic"><img src="assets/two-gold-wedges.webp"></div>
<div class="msg out">I've been your partner for six years. just saying</div>
<div class="msg in"><i>Dave</i>you still owe me 20 from saturday</div>'''
ADS['fyf-04'] = phone(chat, 'Send this to the group chat.', 104,
                      foot='3 Carver wedges, an Eclipse putter, the Stryker,<br>2 polos and 2 hats each. Ends Nov 16.')

# 05 notes app
notes = '''<div class="notes"><p class="nt">who I'm taking if I win</p>
<p>1. Dave. Chunked four chips Saturday.</p><p>2. Tony. Three-putts from six feet.</p><p>3. Mike. Still owes me 20 bucks.</p>
<p class="nd">each of us gets 3 wedges, a putter, the hybrid, 2 polos, 2 hats</p>
<img src="assets/gold-wedge-bag.webp"></div>'''
ADS['fyf-05'] = phone(notes, 'Win it, and you pick the three.', 104, foot='Free to enter. Over $3,500 in gear.<br>Ends Nov 16.')

# 06 entries stack
ADS['fyf-06'] = ('', '''<div class="top"><p class="eyebrow ink">Fit Your Foursome &middot; Free giveaway</p><h1 class="d" style="font-size:132px;margin-top:24px">Your buddies are worth 3 entries each.</h1></div>
<div class="entries">
 <div class="en"><span>Enter with your email</span><b>1</b></div>
 <div class="en"><span>Add your phone</span><b>+2</b></div>
 <div class="en"><span>Buddy 1 enters with your link</span><b>+3</b></div>
 <div class="en"><span>Buddy 2</span><b>+3</b></div>
 <div class="en"><span>Buddy 3</span><b>+3</b></div></div>
<img class="cut" src="assets/lg-gold-full-cut.webp" style="left:690px;top:640px;width:380px;transform:rotate(-12deg)">
<div class="bottom"><p class="prize">''' + PRIZE + '''</p><div class="row"><p>Ends Nov 16.</p><span class="cta">Enter free</span></div></div>''', 'light')

# 07 Stryker hero (Air)
ADS['fyf-07'] = photo('air-life-02.jpg', '50% 62%', 'Every one of you gets the Stryker.',
                      'Plus 3 Carver wedges, an Eclipse putter, 2 polos and 2 hats each.', 128, chips=False)

# 08 putter
ADS['fyf-08'] = photo('putter-in-hand.webp', '40% 50%', 'Four putters. One for each of you.',
                      'Plus 3 Carver wedges, the Stryker hybrid, 2 polos and 2 hats each.', 128, chips=False)

# 09 polos + hats
ADS['fyf-09'] = photo('walk-off-green.webp', '42% 40%', 'Your foursome, but it looks like it has a sponsor.',
                      '2 polos and 2 hats each, plus 3 Carver wedges, an Eclipse putter and the Stryker.', 112, chips=False)

# 10 search
search = '''<div class="search"><div class="q">how to get my buddies new golf clubs</div>
<div class="res"><img src="assets/lg-gold-full-cut.webp"><div><p class="u">luckygolf.com &rsaquo; giveaway</p><p class="t">Fit Your Foursome: win new clubs for all four of you</p>
<p class="s">One of you wins and picks the other three. Each gets 3 Carver wedges, an Eclipse putter, the Stryker, 2 polos and 2 hats. Free to enter. Ends Nov 16.</p></div></div></div>'''
ADS['fyf-10'] = phone(search, 'Found it.', 150, foot='Over $3,500 in gear.<br>Free to enter.')

# 11 comment reply
reply = '''<div class="post"><img src="assets/two-hats-mallet.webp"></div>
<div class="cm"><b>dave_hits_fairways</b> wait is this real? all four of us get clubs?</div>
<div class="cm rp"><b>luckygolfofficial</b> yep. one of you wins and picks the other three. everybody gets 3 carver wedges, an eclipse putter, the stryker, 2 polos and 2 hats. free to enter, ends nov 16.</div>'''
ADS['fyf-11'] = phone(reply, 'All four of you. Really.', 120, foot='Over $3,500 in gear.<br>Enter at the link.')

# 12 scorecard
rows = ''.join(f'<tr><th>{n}</th><td>3 wedges</td><td>putter</td><td>hybrid</td><td>2 polos</td><td>2 hats</td></tr>' for n in ['Dave', 'Tony', 'Mike', 'You'])
ADS['fyf-12'] = ('', f'''{LOGO_W}<div class="copy" style="top:150px;bottom:auto">{EYE}<h1 class="d" style="font-size:132px;margin-top:24px">Everybody on this card wins.</h1></div>
<table class="card"><tr><th>Player</th><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td></tr>{rows}</table>
<img class="cut" src="assets/lg-gold-full-cut.webp" style="left:560px;top:880px;width:380px;transform:rotate(-24deg)">
<div class="copy">{ENDS.format(p="One of you wins and picks the other three.<br>Over $3,500 in gear. Ends Nov 16.")}</div>''', 'green')

# 13 the Saturday bet (Air)
ADS['fyf-13'] = photo('air-life-07.jpg', '50% 45%', 'Usually one guy wins on Saturday.',
                      'This time all four of you do. ' + PRIZE, 124, chips=False)

# 14 reverse
ADS['fyf-14'] = photo('two-gold-wedges.webp', '50% 50%', "Don't send this to your foursome.",
                      'Unless you want to hear about their new wedges every single round.', 128, chips=True,
                      foot='Each of you gets the full set.<br>Ends Nov 16.')

# 15 last week
ADS['fyf-15'] = photo('fit-sunset.webp', '62% 30%', 'Ends Nov 16. Your three are waiting.', PRIZE, 128, chips=False,
                      foot='Over $3,500 in gear.<br>Free to enter.')

# stories
ADS['fyf-02-story'] = photo('putt-sunset.webp', '52% 50%', 'Win new clubs for your whole foursome', PRIZE, 150, story=True,
                            foot='One of you wins, then picks the other three.<br>Ends Nov 16.')
ADS['fyf-07-story'] = photo('air-life-02.jpg', '40% 62%', 'Every one of you gets the Stryker.',
                            'Plus 3 Carver wedges, an Eclipse putter, 2 polos and 2 hats each.', 150, chips=False, story=True)

for name, (css, html, body) in ADS.items():
    with open(os.path.join(HERE, name + '.html'), 'w', encoding='utf-8') as f:
        f.write(HEAD.format(css=css, html=html, body=body))
print(len(ADS), 'files')
