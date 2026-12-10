# Fit Your Foursome v2 ads: 13 feed (1080x1350) + 3 stories (1080x1920), every one its own layout.
# Rules this set answers (Cole, Oct 13): you can tell it's a giveaway at a glance, the words are simple,
# every word sits in the safe zone, and the ads don't share one template.
# python build-gw.py writes gw-*.html; python render-gw.py renders them to out/ and checks the safe zones.
import os
HERE = os.path.dirname(os.path.abspath(__file__))

HEAD = ('<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="ads.css"><link rel="stylesheet" href="gw.css">'
        '<style>{css}</style></head><body class="{body}"><div class="ad {cls}">{html}</div><script src="gw-safe.js"></script></body></html>')
LW = '<img class="lg k" src="assets/logo-white.svg">'
LI = '<img class="lg k" src="assets/logo-ink.svg">'
ENTER = '<span class="cta k">Enter free</span>'
FOOT = '<div class="row abs" style="left:64px;right:64px;{pos}"><p class="small">{p}</p>' + ENTER + '</div>'
ENDS = 'Free to enter. Ends Nov 16.'
PRIZE = '3 wedges<i>&bull;</i>Putter<i>&bull;</i>Hybrid<i>&bull;</i>2 polos<i>&bull;</i>2 hats'

ADS = {}

# 01 POSTER: Takomo's "Mega giveaway", backlit prize on black
ADS['gw-01-poster'] = ('', 'poster on-dark', f'''<div class="glow"></div><div class="rays"></div><div class="floor"></div>
<div class="abs c" style="top:150px">{LW}<h1 class="giant" style="font-size:230px;margin-top:22px">Giveaway</h1></div>
<img class="cut" src="assets/stryker-card.webp" style="left:90px;top:560px;width:330px;transform:rotate(-8deg)">
<img class="cut" src="assets/lg-mallet-full-cut.webp" style="left:660px;top:560px;width:340px;transform:rotate(6deg)">
<img class="cut" src="assets/lg-gold-full-cut.webp" style="left:270px;top:430px;width:520px;filter:drop-shadow(0 0 60px rgba(237,210,124,.45)) drop-shadow(0 30px 30px rgba(0,0,0,.6))">
<div class="abs c" style="top:930px"><h2 class="h" style="font-size:74px">Win new clubs for your whole foursome</h2>
<p class="s" style="margin-top:14px">One set for you. One for each of your 3 buddies.</p></div>
''' + FOOT.format(pos='bottom:150px', p=ENDS))

# 02 STUDIO: four hats, four name tags, giant GIVEAWAY (Takomo's "YOUR NAME" bags)
hats = ''
for i, (x, f, rot, tag) in enumerate([(30, 'black', -6, 'You'), (270, 'white', 4, 'Buddy 1'), (520, 'black', -3, 'Buddy 2'), (760, 'white', 6, 'Buddy 3')]):
    hats += (f'<img class="hat" src="assets/lg-hat-{f}-gold-classic-cut.webp" style="left:{x}px;top:{560 + (i % 2) * 30}px;width:290px;transform:rotate({rot}deg)">'
             f'<span class="tag k" style="left:{x + 70}px;top:{800 + (i % 2) * 30}px;transform:rotate({-rot}deg)">{tag}</span>')
ADS['gw-02-studio'] = ('', 'studio', f'''<div class="abs c" style="top:150px">{LI}
<h2 class="h" style="font-size:84px;margin-top:30px">Win 4 full sets of Lucky gear</h2>
<p class="s" style="margin-top:16px;color:rgba(23,20,15,.75)">Keep one. Hand the other 3 to your buddies.</p></div>
{hats}
<div class="abs c" style="top:930px"><p class="cap" style="color:rgba(23,20,15,.6)">Lucky Golf &nbsp;|&nbsp; Fit Your Foursome &nbsp;|&nbsp; Ends Nov 16</p>
<h1 class="giant" style="font-size:250px;margin-top:20px">Giveaway</h1></div>''')

# 03 BANNER: slanted banner over a real photo, sticker
ADS['gw-03-banner'] = ('.bg{background-image:url(assets/two-gold-wedges.webp);background-position:55% 60%}'
    '.shade{background:linear-gradient(180deg,rgba(6,17,11,.75) 0%,rgba(6,17,11,.2) 34%,rgba(6,17,11,0) 50%,rgba(6,17,11,.55) 74%,rgba(6,17,11,.92) 100%)}',
    'on-dark', f'''<div class="bg"></div><div class="shade"></div>
<div class="abs c" style="top:150px">{LW}</div>
<div class="banner" style="top:250px"><h1 class="h" style="font-size:96px">Win new clubs for you<br>and 3 buddies</h1></div>
<div class="sticker k" style="right:84px;top:540px;width:190px;height:190px;font-size:44px;transform:rotate(10deg)">Free<br>give<br>away</div>
<div class="abs" style="left:64px;right:64px;top:950px"><p class="dots" style="font-size:30px">{PRIZE}</p>
<p class="s" style="margin-top:12px">Each. For all 4 of you.</p></div>
''' + FOOT.format(pos='bottom:150px', p=ENDS))

# 04 B&W STACKED: Takomo's Sawgrass ad, stacked type over a black-and-white photo
ADS['gw-04-bw'] = ('.bg{background-image:url(assets/green-read-fit.webp);background-position:42% 100%;filter:grayscale(1) contrast(1.05) brightness(1.05)}'
    '.shade{background:linear-gradient(180deg,rgba(255,255,255,.92) 0%,rgba(255,255,255,.8) 30%,rgba(255,255,255,0) 50%)}',
    '', f'''<div class="bg"></div><div class="shade"></div>
<div class="abs c" style="top:150px"><p class="h" style="font-size:64px">You &amp; 3 buddies win</p>
<h1 class="giant" style="font-size:210px;margin-top:6px">New clubs</h1>
<p class="dots" style="font-size:26px;margin-top:22px">{PRIZE}</p>
<p class="pill k" style="margin-top:26px;background:var(--ink);color:var(--off)">A free Lucky Golf giveaway. Enter online by Nov 16.</p></div>
<div class="abs" style="right:64px;bottom:150px">{ENTER}</div>''')

# 05 RECEIPT
rec = ''.join(f'<div class="ln"><span>{a}</span><span>{b}</span></div>' for a, b in [
    ('3 Carver 02 wedges', '$297'), ('Eclipse putter', '$229'), ('Stryker hybrid', '$209'), ('2 polos', '$134'), ('2 hats', '$58')])
ADS['gw-05-receipt'] = ('', '', f'''<div class="abs c" style="top:150px"><p class="cap" style="color:var(--gold-text)">Lucky Golf giveaway</p>
<h1 class="h" style="font-size:112px;margin-top:16px">Win $3,708 in<br>clubs and gear</h1></div>
<img class="cut" src="assets/lg-gold-full-cut.webp" style="right:-40px;top:520px;width:380px;transform:rotate(18deg)">
<div class="receipt" style="left:110px;top:440px;width:640px;transform:rotate(-2deg)">
<p class="rh">Fit Your Foursome</p>{rec}
<div class="ln rule"><span>One set</span><span>$927</span></div>
<div class="ln"><span>x 4 of you</span><span>x4</span></div>
<div class="ln big rule"><span>Total</span><span>$3,708</span></div>
<div class="ln pay"><span>You pay</span><span>$0</span></div></div>
''' + FOOT.format(pos='bottom:150px', p='For you and 3 buddies.<br>' + ENDS))

# 06 GROUP CHAT
chat = ''.join(f'<div class="msg {d}">' + (f'<i>{n}</i>' if n else '') + f'{t}</div>' for d, n, t in [
    ('in', 'Mike', 'lucky golf is giving away clubs to a whole foursome'), ('in', 'Dan', 'all 4 of us??'),
    ('in', 'Mike', 'yeah. whoever wins picks the other 3'), ('in', 'Dan', 'so who are you picking'),
    ('out', '', 'depends who enters with my link'), ('in', 'Chris', 'entered'), ('in', 'Dan', 'entered')])
ADS['gw-06-chat'] = ('.ad{background:var(--green)}', 'on-dark', f'''<div class="abs c" style="top:165px"><h1 class="giant" style="font-size:150px">Giveaway</h1>
<p class="h" style="font-size:58px;margin-top:10px">Win clubs for your whole group chat</p></div>
<div class="phone" style="left:150px;right:150px;top:410px;height:700px"><div class="bar"><b>Saturday 7:40</b><span>4 people</span></div>{chat}</div>
<div class="abs c" style="bottom:150px">{ENTER}</div>''')

# 07 SCORECARD
ADS['gw-07-card'] = ('.ad{background:var(--green)}', 'on-dark', f'''<div class="abs c" style="top:150px">{LW}
<h1 class="h" style="font-size:108px;margin-top:30px">Everybody on this card wins</h1></div>
<table class="card" style="left:90px;top:520px;width:900px">
<tr><th>Player</th><td>Clubs</td><td>Gear</td></tr>
<tr><th>You</th><td>3 wedges, putter, hybrid</td><td>2 polos, 2 hats</td></tr>
<tr><th>Buddy</th><td>3 wedges, putter, hybrid</td><td>2 polos, 2 hats</td></tr>
<tr><th>Buddy</th><td>3 wedges, putter, hybrid</td><td>2 polos, 2 hats</td></tr>
<tr><th>Buddy</th><td>3 wedges, putter, hybrid</td><td>2 polos, 2 hats</td></tr></table>
<div class="sticker k" style="right:90px;top:880px;width:170px;height:170px;font-size:38px;transform:rotate(12deg)">Free<br>give<br>away</div>
<div class="abs" style="left:64px;right:280px;top:930px"><p class="s">The Lucky Golf giveaway. One of you wins, then picks the other 3.</p></div>
''' + FOOT.format(pos='bottom:150px', p=ENDS))

# 08 ENTRIES
lad = ''.join(f'<div class="en"><b>+{n}</b><p>{a}<span>{b}</span></p></div>' for n, a, b in [
    (1, 'Enter with your email', 'That gets you in.'), (2, 'Add your phone number', 'Two more, just like that.'),
    (3, 'Every buddy who enters with your link', 'No limit. Send it to the whole group chat.')])
ADS['gw-08-entries'] = ('', '', f'''<div class="abs c" style="top:150px"><p class="cap" style="color:var(--gold-text)">Lucky Golf giveaway</p>
<h1 class="h" style="font-size:104px;margin-top:16px">Win new clubs for<br>you and 3 buddies</h1>
<p class="s" style="margin-top:16px;color:rgba(23,20,15,.75)">Here's how to stack your entries.</p></div>
<div class="ladder" style="left:90px;right:90px;top:560px">{lad}</div>
''' + FOOT.format(pos='bottom:150px', p=ENDS))

# 09 PRIZE STACK x4
ADS['gw-09-stack'] = ('', '', f'''<div class="abs c" style="top:150px">{LI}<h1 class="giant" style="font-size:210px;margin-top:24px">Win this</h1>
<p class="h" style="font-size:60px;margin-top:6px">Times 4. Free giveaway.</p></div>
<img class="cut" src="assets/lg-polo-nightshade-cut.webp" style="left:40px;top:560px;width:300px;transform:rotate(-6deg)">
<img class="cut" src="assets/lg-polo-signature-black-cut.webp" style="left:230px;top:580px;width:300px;transform:rotate(4deg)">
<img class="cut" src="assets/lg-gold-full-cut.webp" style="left:560px;top:430px;width:300px;transform:rotate(-14deg)">
<img class="cut" src="assets/lg-gold-full-cut.webp" style="left:640px;top:450px;width:300px">
<img class="cut" src="assets/lg-gold-full-cut.webp" style="left:720px;top:470px;width:300px;transform:rotate(14deg)">
<img class="cut" src="assets/stryker-card.webp" style="left:560px;top:690px;width:270px;transform:rotate(-10deg)">
<img class="cut" src="assets/lg-mallet-full-cut.webp" style="left:780px;top:690px;width:260px;transform:rotate(8deg)">
<img class="cut" src="assets/lg-hat-black-gold-classic-cut.webp" style="left:60px;top:440px;width:250px;transform:rotate(-8deg)">
<img class="cut" src="assets/lg-hat-white-gold-classic-cut.webp" style="left:290px;top:450px;width:230px;transform:rotate(6deg)">
<div class="sticker k" style="left:440px;top:560px;width:150px;height:150px;font-size:76px;transform:rotate(-8deg)">x4</div>
<div class="abs c" style="top:1035px"><p class="s">One set for you. One for each of the 3 buddies you pick.</p></div>
''' + FOOT.format(pos='bottom:150px', p=ENDS))

# 10 WEDGE PHOTO
ADS['gw-10-wedges'] = ('.bg{background-image:url(assets/air-life-39.jpg);background-position:22% 50%}'
    '.shade{background:linear-gradient(180deg,rgba(6,17,11,.85) 0%,rgba(6,17,11,.55) 30%,rgba(6,17,11,0) 48%,rgba(6,17,11,0) 62%,rgba(6,17,11,.85) 82%,rgba(6,17,11,.95) 100%)}',
    'on-dark', f'''<div class="bg"></div><div class="shade"></div>
<div class="abs" style="left:64px;right:64px;top:150px">{LW}<h1 class="giant" style="font-size:170px;margin-top:28px">Win 12 Carver<br>02 wedges</h1>
<p class="s" style="margin-top:18px">3 for you. 3 for each of your buddies.</p></div>
<div class="sticker k" style="right:80px;top:640px;width:190px;height:190px;font-size:44px;transform:rotate(10deg)">Free<br>give<br>away</div>
<div class="abs" style="left:64px;right:64px;top:1000px"><p class="small">Plus a putter, a hybrid, 2 polos and 2 hats each.</p></div>
''' + FOOT.format(pos='bottom:150px', p=ENDS))

# 11 THE LIST
ADS['gw-11-list'] = ('.ad{background:var(--green)}', 'on-dark list', f'''
<img class="cut" src="assets/lg-mallet-full-cut.webp" style="right:-90px;top:430px;width:560px;transform:rotate(-20deg);filter:drop-shadow(0 30px 30px rgba(0,0,0,.6))">
<div class="abs" style="left:64px;top:150px">{LW}<div class="ls" style="margin-top:34px">
<p><b>12</b>Wedges</p><p><b>4</b>Putters</p><p><b>4</b>Hybrids</p><p><b>8</b>Polos</p><p><b>8</b>Hats</p>
<p class="last"><span><b>1</b>Giveaway</span></p></div></div>
<div class="abs" style="left:64px;right:64px;top:1010px"><p class="s">Split 4 ways. You and the 3 buddies you pick.</p></div>
''' + FOOT.format(pos='bottom:150px', p=ENDS))

# 12 COUNTDOWN (last week)
cal = ''.join(f'<div class="{c}"><small>{d}</small><b>{n}</b></div>' for d, n, c in [
    ('Mon', 10, 'gone'), ('Tue', 11, 'gone'), ('Wed', 12, ''), ('Thu', 13, ''), ('Fri', 14, ''), ('Sat', 15, ''), ('Sun', 16, 'end')])
ADS['gw-12-lastweek'] = ('', '', f'''<div class="abs c" style="top:150px">{LI}<h1 class="giant" style="font-size:200px;margin-top:28px">Last week<br>to enter</h1></div>
<div class="cal" style="left:64px;right:64px;top:600px">{cal}</div>
<p class="abs c cap" style="top:770px;text-align:right;color:var(--gold-text)">Ends Sunday, 11:59 pm MT</p>
<div class="abs c" style="top:860px"><h2 class="h" style="font-size:74px">Win new clubs for your whole foursome</h2>
<p class="s" style="margin-top:14px;color:rgba(23,20,15,.75)">The Lucky Golf giveaway. Free to enter.</p></div>
<div class="abs c" style="bottom:150px">{ENTER}</div>''')

# 13 NOTES
notes = ('<div class="notes"><p class="nt">If I win the Lucky giveaway</p><p>1. Me</p><p>2. Mike, he drives</p>'
         '<p>3. Dan, he books the tee times</p><p>4. <s>Steve</s> Steve. Fine.</p></div>')
ADS['gw-13-notes'] = ('', '', f'''<div class="abs c" style="top:165px"><h1 class="giant" style="font-size:150px">Giveaway</h1>
<p class="h" style="font-size:64px;margin-top:10px">Win, then pick your 3 buddies</p></div>
<div class="phone" style="left:170px;right:170px;top:410px;height:570px">{notes}</div>
<div class="abs c" style="top:1010px"><p class="s">New clubs and gear for all 4 of you.</p></div>
<div class="abs c" style="bottom:150px">{ENTER}</div>''')

# STORIES (1080x1920): key content y 270-1248, the bottom 35% is picture only
ADS['gw-s1-poster'] = ('.poster .glow{background:radial-gradient(ellipse 50% 22% at 50% 44%,rgba(237,210,124,.55) 0%,rgba(194,154,43,.2) 45%,rgba(0,0,0,0) 75%)}'
    '.poster .rays{top:500px;height:620px}.poster .floor{top:1010px}',
    'poster on-dark', f'''<div class="glow"></div><div class="rays"></div><div class="floor"></div>
<div class="abs c" style="top:290px">{LW}<h1 class="giant" style="font-size:240px;margin-top:22px">Giveaway</h1></div>
<img class="cut" src="assets/stryker-card.webp" style="left:80px;top:720px;width:330px;transform:rotate(-8deg)">
<img class="cut" src="assets/lg-mallet-full-cut.webp" style="left:670px;top:720px;width:340px;transform:rotate(6deg)">
<img class="cut" src="assets/lg-gold-full-cut.webp" style="left:270px;top:600px;width:520px;filter:drop-shadow(0 0 60px rgba(237,210,124,.45)) drop-shadow(0 30px 30px rgba(0,0,0,.6))">
<div class="abs c" style="top:1040px"><h2 class="h" style="font-size:62px">Win new clubs for your whole foursome</h2>
<p class="small" style="margin-top:10px">One set for you. One for each of your 3 buddies.<br>Free to enter. Ends Nov 16.</p></div>''')

ADS['gw-s2-chat'] = ('.ad{background:var(--green)}', 'on-dark', f'''<div class="abs c" style="top:305px"><h1 class="giant" style="font-size:160px">Giveaway</h1>
<p class="h" style="font-size:56px;margin-top:10px">Win clubs for your whole group chat</p></div>
<div class="phone" style="left:150px;right:150px;top:530px;height:705px"><div class="bar"><b>Saturday 7:40</b><span>4 people</span></div>{chat}</div>''')

ADS['gw-s3-list'] = ('.ad{background:var(--green)}', 'on-dark list', f'''
<img class="cut" src="assets/lg-mallet-full-cut.webp" style="right:-90px;top:620px;width:560px;transform:rotate(-20deg);filter:drop-shadow(0 30px 30px rgba(0,0,0,.6))">
<div class="abs" style="left:64px;top:290px">{LW}<div class="ls" style="margin-top:30px">
<p><b>12</b>Wedges</p><p><b>4</b>Putters</p><p><b>4</b>Hybrids</p><p><b>8</b>Polos</p><p><b>8</b>Hats</p>
<p class="last"><span><b>1</b>Giveaway</span></p></div></div>
<div class="abs" style="left:64px;right:64px;top:1150px"><p class="small">Split 4 ways. Free to enter. Ends Nov 16.</p></div>
<img class="cut" src="assets/lg-hat-black-gold-classic-cut.webp" style="left:120px;top:1420px;width:420px;transform:rotate(-8deg)">
<img class="cut" src="assets/lg-hat-white-gold-classic-cut.webp" style="left:520px;top:1440px;width:400px;transform:rotate(7deg)">''')

if __name__ == '__main__':
    for name, (css, cls, html) in ADS.items():
        body = ('story' if '-s' in name[2:5] else '')
        with open(os.path.join(HERE, name + '.html'), 'w', encoding='utf-8') as f:
            f.write(HEAD.format(css=css, body=body, cls=cls, html=html))
        print(name)
