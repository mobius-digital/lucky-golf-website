import json
p='templates/index.json'
raw=open(p,encoding='utf-8').read(); i=raw.index('{'); head,body=raw[:i],raw[i:]
d=json.loads(body); S=d['sections']
h=S['lg-hero']['settings']
h.update({"image":"shopify://shop_images/lg-from-the-cup.webp","focus_x":50,"focus_y":60,"focus_mx":52,"focus_my":62,
  "heading":"It's better to be <em>lucky.</em>","lede":"Clubs and gear for the shots you never forget. Tour quality, fair price.",
  "btn_label":"Shop the clubs","btn_url":"#families","stamp":"","stamp_b":""})
S['lg-finish']={"type":"lg-finish-pair","settings":{"anchor":"families","eyebrow":"The wedge that started it all","heading":"Pick your <em>finish</em>"},
 "blocks":{
  "gold":{"type":"half","settings":{"product":"lucky-golf-lgw02-gold","finish":"Gold","eyebrow":"Carver 02","name":"Gold","foil":True,"dark":False,
     "line":"Forged for feel and spin. Did we mention it's gold?","btn":"Shop gold","asset":"lg-bf3-cut-gold.webp"}},
  "black":{"type":"half","settings":{"product":"lucky-golf-lgw02-gold","finish":"Black","eyebrow":"Carver 02","name":"Black","foil":False,"dark":True,
     "line":"The same forged wedge, blacked out. You know who you are.","btn":"Shop black","asset":"lg-bf3-cut-black.webp"}}},
 "block_order":["gold","black"]}
S['lg-bagrow']={"type":"lg-bag-row","settings":{"eyebrow":"The rest of the bag","heading":"Round out the <em>bag</em>","link_label":"See every club","link_url":"/collections/lucky-golf-clubs"},
 "blocks":{
  "blade":{"type":"club","settings":{"product":"signature-gold-putters","line":"Fully milled, and it tells you where you hit it.","asset":"lg-bf-cut-blade.webp"}},
  "mallet":{"type":"club","settings":{"product":"limited-edition-mallet-putter","line":"A big, stable head that holds its line when you miss the center.","asset":"lg-bf-cut-mallet.webp"}},
  "stryker":{"type":"club","settings":{"product":"lucky-striker-hybrid-limited-edition","line":"Gets it up from lies your 4-iron wants no part of.","asset":"lg-bf-cut-stryker.webp"}}},
 "block_order":["blade","mallet","stryker"]}
s2=S['lg-split-2']; s2.pop('disabled',None)
s2['settings'].update({"image":"shopify://shop_images/lg-walk-off-green.webp","pos":"object-position:45% 50%","text_first":True,"no_top":False,
 "eyebrow":"Why Lucky","heading":"Luck keeps us <em>coming back.</em>","heading_tag":"h2",
 "body":"<p>Every golfer has the shot they still talk about. The chip-in from 80 yards. The putt that dropped to win the scramble. Skill or luck, it doesn't really matter. We make the clubs and gear that back you up when it happens.</p><p><strong>Real quality.</strong> Tour-level, on the course and off it.<br><strong>A fair price.</strong> We sell direct. Pay for the club, not the logo.<br><strong>For every golfer.</strong> Easy to start with, good enough for the player who knows their gear.</p>",
 "btn_label":"","link_label":"See the side by side","link_url":"/pages/compare"})
w=S['lg-wild']['settings']
w.update({"eyebrow":"The crew","heading":"Out there with <em>Lucky</em>",
 "sub":"Real golfers, real rounds. Stuck one close or holed one out? Tag @luckygolfofficial and you might end up here.",
 "note":"Some of them make videos with us.","note_label":"Meet the ambassadors","note_url":"/pages/become-apart-of-the-team"})
S['lg-gift']={"type":"lg-gift-strip","settings":{"eyebrow":"Gifting","heading":"Not sure which club?",
 "body":"Send a gift card. It lands in their inbox, and they pick the club.","btn_label":"Shop gift cards","btn_url":"/products/lucky-wedges-gift-card"}}
S['lg-signoff']['settings']['lede']="Every golfer has a lucky club. Go find yours."
for k in ['lg-cards','lg-claims','lg-split','lg-callout','lg-finder','lg-pband']:
    S[k]['disabled']=True
d['order']=['bf','lg-hero','lg-trust','lg-finish','lg-bagrow','lg-reviews-band','lg-split-2','lg-wild','lg-gtiles','lg-gift','lg-signoff',
            'lg-cards','lg-claims','lg-split','lg-callout','lg-finder','lg-pband']
assert set(d['order'])==set(S), set(S)^set(d['order'])
open(p,'w',encoding='utf-8',newline='\n').write(head+json.dumps(d,indent=2,ensure_ascii=False)+'\n'); print('ok')
