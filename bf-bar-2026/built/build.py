"""Round 5 show page (Nov 19): real screenshots of preview v7.5 with the 'Buy 2 clubs, get a free wedge' wording.
Run from bf-bar-2026: python -I -X utf8 built/build.py -> built/index.html + built/img/*.webp + built/files.json"""
import pathlib, json
from PIL import Image
B = pathlib.Path(__file__).parent; R = B.parent
(B / 'img').mkdir(exist_ok=True)
use = {'v7': ['375-bag-1clubs', '375-bag-2clubs', '375-sheet-black', '375-bag-3free', '375-club-page-1clubs', '375-club-price-0clubs', '375-how'],
       'v6': ['375-sheet-1clubs-b', '375-bag-2clubs-putter', '375-bf-unlock', '1280-bag-2clubs'],
       'v8': ['bf-tiers'],
       'audit': ['1-wedge', '1-putter', '2-wedges', 'wedge-and-putter', '3-wedges', '2-putters-and-Stryker'],
       'takomo': ['375-cart-2wedge', '1280-cart-2wedge', '375-pdp-1under', '375-pdp-1under-scrolled']}
files = {}
for k, names in use.items():
    for n in names:
        src = R / ('shots-' + k) / (n + '.png')
        if not src.exists(): print('MISSING', src); continue
        im = Image.open(src).convert('RGB'); im.thumbnail((1400, 1700))
        out = B / 'img' / ('%s-%s.webp' % (k, n)); im.save(out, 'WEBP', quality=80)
        files['img/' + out.name] = str(out).replace('\\', '/')
s = open(R / 'plan' / 'index.html', encoding='utf-8').read()
css = s[s.index('<style'):s.index('/* ---------- mock screens')]

def fig(n, cap, cls=''):
    return '<figure class="%s"><a href="img/%s.webp"><img src="img/%s.webp" alt="%s" loading="lazy"></a><figcaption>%s</figcaption></figure>' % (cls, n, n, cap, cap)

html = """<title>Lucky BF Bag Built</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&display=swap">
""" + css + """
.shots{display:flex;flex-wrap:wrap;gap:18px;justify-content:center;margin-top:14px}
figure{margin:0;display:grid;gap:8px;align-content:start}
figure img{display:block;width:100%;height:auto;border-radius:14px;border:1px solid var(--line);box-shadow:0 10px 30px rgba(0,0,0,.14)}
figcaption{font-size:13px;color:var(--mut);text-align:center}
figure.ph{width:250px;max-width:100%;border:0;border-radius:0;background:none;box-shadow:none;overflow:visible}
figure.dk{width:100%;max-width:1080px}
</style>
<div class="w">
  <div class="eye">Lucky Golf · Black Friday · preview v7.5 · Nov 20, round 10 · not published</div>
  <h1>Audited, <em>top to bottom.</em></h1>
  <p class="lead">I put 13 different bags together on the preview (wedges, a putter, the Stryker, a black wedge, a hat) and read back the exact words on the wedge page, the putter page, the Stryker page and in the bag. Every line below is what the site says now.</p>

  <h2>Under a club's price: it changes with the bag</h2>
  <div class="box">
    <div class="rows">
      <div class="row"><b>Empty bag, or only gear</b><span>Buy 2 clubs to unlock <em>your free wedge</em></span></div>
      <div class="row"><b>1 club in the bag, on the wedge page</b><span>Add this wedge to unlock <em>your free wedge</em></span></div>
      <div class="row"><b>1 club in the bag, on the putter or Stryker page</b><span>Add this club to unlock <em>your free wedge</em></span></div>
      <div class="row"><b>2 clubs in the bag, on the wedge page</b><span>Add this wedge, <em>it is free with your 2 clubs</em></span></div>
      <div class="row"><b>2 clubs in the bag, on the putter or Stryker page</b><span>Add this club for <em>$100 off your 3 clubs</em></span></div>
      <div class="row"><b>3 clubs in the bag</b><span>$100 off unlocked, <em>your clubs ship free</em></span></div>
    </div>
    <p class="mut">First part is white, second part is gold foil, then the gold Learn more. Same shape as Takomo's "Add this item to unlock your free wood".</p>
  </div>

  <h2>Pick one, in the bag at 2 clubs: yes, it is their own numbers</h2>
  <div class="box">
    <div class="rows pay">
      <div class="row"><b>2 wedges</b><span>Free wedge: $197, ships free. Stop at 2: $148.</span></div>
      <div class="row"><b>Wedge + putter</b><span>Free wedge: $307. Stop at 2: $258.</span></div>
      <div class="row"><b>Putter + Stryker</b><span>Free wedge: $377. Stop at 2: $328.</span></div>
      <div class="row"><b>2 wedges + a hat</b><span>Free wedge: $226, ships free. Stop at 2: $177.</span></div>
    </div>
    <p>The middle line, "Or add any other club, Putter or the Stryker, you get $100 off", is the same for everyone. It is true for every bag, and I cannot show a total until they pick which club.</p>
  </div>

  <h2>What the audit found wrong, now fixed</h2>
  <div class="box">
    <div class="rows">
      <div class="row"><b>Free wedge with no wedge</b><span>2 putters and a Stryker said "Free wedge unlocked". It now says "$100 off unlocked. 3 clubs in your bag." on the pages, the bar and in the bag.</span></div>
      <div class="row"><b>The box under the price</b><span>It said the same thing on every club page. Now it says wedge on the wedge page and club on the others, and changes at 0, 1, 2 and 3 clubs.</span></div>
      <div class="row"><b>Glow in the bag</b><span>The gold glow sat behind Pick one and read as if it was on top of the words. Gone. Plain black behind the picker.</span></div>
      <div class="row"><b>Glow on the deal cards</b><span>My mistake last round: I blended the photo into a gold card, so the card's glow showed through the club. The cards are plain black now.</span></div>
      <div class="row"><b>Gold behind the black Carver</b><span>No. All the relit shots sit on pure black, like the driver and the irons.</span></div>
      <div class="row"><b>Black wedge price in the bag</b><span>The "add a wedge" card showed black at $119. It shows $99 now, like everywhere else.</span></div>
      <div class="row"><b>Free shipping strip</b><span>It said "$96 from free shipping. Free over $195." twice over. Now it says it once.</span></div>
    </div>
  </div>

  <h2>Still not right, and why</h2>
  <div class="box">
    <div class="rows">
      <div class="row"><b>Black Carver is really $119 today</b><span>The preview shows it as $99 and free. The wedge page finish button still says "+$20". Both come right the moment the price is changed in Shopify. Your yes.</span></div>
      <div class="row"><b>Checkout</b><span>Shows $100 off split across 3 clubs, not a $0 wedge. Same total.</span></div>
      <div class="row"><b>Ready-made sets on the Black Friday page</b><span>Still list black at $119.</span></div>
      <div class="row"><b>Computer view</b><span>Not re-shot this round. The site's bot check blocks my wide screenshots. Phone is checked.</span></div>
    </div>
  </div>
</div>
<div class="wide"><div class="shots">""" + fig('audit-1-wedge', 'Bag · 1 wedge', 'ph') + fig('audit-1-putter', 'Bag · 1 putter', 'ph') + fig('audit-2-wedges', 'Bag · 2 wedges', 'ph') + fig('audit-wedge-and-putter', 'Bag · wedge + putter', 'ph') + fig('audit-3-wedges', 'Bag · 3 wedges', 'ph') + fig('audit-2-putters-and-Stryker', 'Bag · 2 putters + Stryker', 'ph') + """</div></div>
<div class="w">
  <h2>Where free shipping is</h2>
  <div class="box">
    <p>It was only two small words. Now it is in three places: on step 2 of the bar ("+ free shipping"), on the free wedge line in Pick one, and in the strip under the bar, which counts down: "$47 from free shipping. Your free wedge gets you there."</p>
  </div>

  <h2>The bag, on a phone</h2>
  <p>Relit photos, free shipping on the bar and in the strip under it. At 2 clubs, Pick one shows their own totals.</p>
</div>
<div class="wide"><div class="shots">""" + fig('audit-1-wedge', '1 club', 'ph') + fig('audit-2-wedges', '2 clubs: gold or black, free', 'ph') + fig('v7-375-sheet-black', 'Black picked: Free', 'ph') + fig('audit-3-wedges', 'Wedge in. Gear and apparel below', 'ph') + """</div></div>
<div class="w">
  <h2>Club page, Learn more, and Takomo</h2>
  <p>Learn more is now two boxes, 2 clubs and 3 clubs, not a 1-2-3-4 list. You were right that Takomo's is cleaner: one line and Learn more in the box under the price, and no extra line in the top band. Ours now does the same.</p>
</div>
<div class="wide"><div class="shots">""" + fig('v7-375-club-page-1clubs', 'Lucky · club page', 'ph') + fig('takomo-375-pdp-1under', 'Takomo · club page', 'ph') + fig('v7-375-how', 'Learn more', 'ph') + fig('v7-375-club-price-0clubs', 'Lucky · under the price', 'ph') + fig('takomo-375-pdp-1under-scrolled', 'Takomo · under the price', 'ph') + fig('v6-375-bag-2clubs-putter', 'Wedge + putter (before the black change)', 'ph') + fig('v6-375-bf-unlock', 'Black Friday page', 'ph') + """</div></div>
<div class="w">
  <h2>How Takomo opens the bag</h2>
  <p>On a computer it slides in from the right side and the page stays behind it. On a phone it fills the whole screen. Ours already does the same, so I would not change it. A bottom sheet is for small choices, and we use one for the loft picker.</p>
</div>
<div class="wide"><div class="shots">""" + fig('takomo-375-cart-2wedge', 'Takomo · phone, full screen', 'ph') + fig('audit-2-wedges', 'Lucky · phone, full screen', 'ph') + fig('takomo-1280-cart-2wedge', 'Takomo · computer, from the right', 'dk') + fig('v6-1280-bag-2clubs', 'Lucky · computer, from the right', 'dk') + """</div></div>
<div class="w">
  <h2>Every club photo is the relit one</h2>
  <div class="box">
    <p>The first relit set had an orange fog, so all five were redone to match the driver and the irons: pure black, crisp gold, marks checked against the real club. Those are what is on the preview now, in the bag, the loft picker, the shop cards and the combo rows.</p>
    <p>The last two old photos were the wedges on the Black Friday deal cards. Those are relit now too. The grass and course photos stay as they are; they are real photos, not studio shots.</p>
  </div>
</div>
<div class="wide"><div class="shots">""" + fig('v8-bf-tiers', 'Black Friday page · deal cards and tiles', 'ph') + fig('audit-2-wedges', 'Bag', 'ph') + fig('v7-375-sheet-black', 'Loft picker', 'ph') + """</div></div>
<div class="w">
  <h2>Shipping by weight</h2>
  <div class="box">
    <p>You were right, 1 club and 2 clubs was a count, not weight. Here it is by real weight, read off the store today. Two shipping profiles, each with weight bands. A mixed cart pays both, like Takomo.</p>
    <p><b>What each thing weighs in Shopify now</b></p>
    <div class="rows pay">
      <div class="row"><b>Carver 02 wedge</b><span>1.2 lb</span></div>
      <div class="row"><b>Stryker</b><span>1.0 lb</span></div>
      <div class="row"><b>Putters</b><span>2.0 lb. The gold mallet says 1.0 lb. That one is wrong.</span></div>
      <div class="row"><b>Polos</b><span>0 lb. No weight typed in. They need 0.5 lb.</span></div>
      <div class="row"><b>Hats, towels, covers, gloves</b><span>0.1 to 0.5 lb each.</span></div>
    </div>
    <p><b>Profile 1: Clubs</b></p>
    <div class="rows pay">
      <div class="row"><b>Up to 2.5 lb</b><span>$12. One wedge, one Stryker, one putter, or 2 wedges.</span></div>
      <div class="row"><b>2.5 to 6 lb</b><span>$16. Wedge + putter, 2 putters, 3 or 4 wedges.</span></div>
      <div class="row"><b>Over 6 lb</b><span>$22. Five clubs or more.</span></div>
    </div>
    <p><b>Profile 2: Apparel and gear</b></p>
    <div class="rows pay">
      <div class="row"><b>Up to 1 lb</b><span>$6. A polo, a hat or two, a towel, a cover.</span></div>
      <div class="row"><b>Over 1 lb</b><span>$9. Any bigger apparel order.</span></div>
    </div>
    <p><b>On top:</b> any order $195 or more ships free. So in practice most 2 club carts and every 3 club cart pay nothing. One wedge is $12. Two wedges are $12 ($160 shipped). A wedge and a polo are $18. A hat alone is $6. Today it is $8 flat on everything under $145.</p>
    <p><b>Takomo for comparison:</b> apparel $10, 1 or 2 wedges $19, putter or 3 to 6 wedges $25, iron set $29, all stacking, nothing free.</p>
    <p class="mut">To build it: fix the two weights, make the two profiles, add the bands, add the free shipping rule at $195, then run a test checkout to see the $195 counts after the deal comes off. All of that is in the live Shopify admin, so it waits for your yes. The Shopify connection in this chat is also signed out and needs a reconnect first.</p>
  </div>

  <details><summary>Still open, and what needs your yes</summary><div>
    <ul>
      <li><b>Black Carver at $99:</b> the preview shows it free. The real price change in Shopify ($119 to $99) happens at go-live, on your yes. The ready-made set cards on the Black Friday page still say $119.</li>
      <li><b>Shipping:</b> the two weight profiles above, free at $195. Or your numbers.</li>
      <li><b>Publish v7.5</b> and take the free-gift tag off 7 towel and divot products. Still waiting on your typed yes.</li>
      <li><b>"Usually $18" shipping</b> shown struck through on the Black Friday page is not the real rate. It should be the new rate once you pick one.</li>
      <li><b>Checkout</b> still shows the $100 split across the 3 clubs, not a $0 wedge. Same total.</li>
      <li><b>Early Bird view</b> of the Black Friday page is untouched. It ends tonight.</li>
    </ul>
  </div></details>
</div>
"""
assert '—' not in html
open(B / 'index.html', 'w', encoding='utf-8').write(html)
json.dump(files, open(B / 'files.json', 'w'), indent=0)
print(len(files), sum(pathlib.Path(v).stat().st_size for v in files.values()) // 1024, 'KB')
