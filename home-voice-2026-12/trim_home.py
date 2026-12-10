import json,sys
p='templates/index.json'
raw=open(p,encoding='utf-8').read()
i=raw.index('{'); head,body=raw[:i],raw[i:]
d=json.loads(body); S=d['sections']
# merge Why Lucky into the claims section
c=S['lg-claims']['settings']
c['eyebrow']='Why Lucky'
c['heading']='Luck keeps us coming back.'
c['lede']="Every golfer has the shot they still talk about. The chip-in from 80 yards. The putt that dropped to win the scramble. Skill or luck, it doesn't really matter. We make the clubs and gear that back you up when it happens."
cl=S['lg-claims']
bo=cl['block_order']
texts=[("Real quality","Tour-level quality in everything we make, on the course and off it."),
       ("A fair price","We sell direct and put the money into what you use. Pay for the club, not the logo."),
       ("For every golfer","Easy to start with if you're new. Good enough for the player who knows their gear.")]
for bid,(t,x) in zip(bo,texts):
    cl['blocks'][bid]['settings']['title']=t; cl['blocks'][bid]['settings']['text']=x
for k in ['lg-split-2','lg-finder','lg-pband']:
    S[k]['disabled']=True
# signoff: drop the repeated stars lines
S['lg-signoff']['settings']['trust']="Sixty-day returns\nShips in 1 to 2 business days"
new=['bf','lg-hero','lg-trust','lg-cards','lg-reviews-band','lg-claims','lg-split','lg-gtiles','lg-wild','lg-callout','lg-signoff','lg-split-2','lg-finder','lg-pband']
assert sorted(new)==sorted(d['order']),(sorted(d['order']))
d['order']=new
open(p,'w',encoding='utf-8',newline='\n').write(head+json.dumps(d,indent=2,ensure_ascii=False)+'\n')
print('ok')
