import json,re,sys
p='templates/index.json'
raw=open(p,encoding='utf-8').read()
m=re.match(r'(\s*/\*.*?\*/\s*)',raw,flags=re.S)
head=m.group(1) if m else ''
d=json.loads(raw[len(head):])
S=d['sections']
def blk(sec,typ):
    return [S[sec]['blocks'][b] for b in S[sec]['block_order'] if S[sec]['blocks'][b]['type']==typ]

h=S['lg-hero']['settings']
h['eyebrow']=''
h['heading']='Golf, the <em>lucky</em> way.'
h['lede']="Clubs and gear for the shots you never forget. Tour quality, fair price."

cards=blk('lg-cards','card')
cards[0]['settings']['line']="Forged for feel and spin. Did we mention it's gold?"
cards[1]['settings']['line']="The same forged wedge, blacked out. You know who you are."
cards[3]['settings']['line']="A big, stable head that holds its line when you miss the center. Fully milled."

sp=S['lg-split']['settings']
sp['body']="<p>Catch one off the toe and it still holds its line. Fully milled, so every putt feels solid. Four-footers just got a lot less interesting.</p>"

s2=S['lg-split-2']['settings']
s2['eyebrow']='Why Lucky'
s2['heading']='Luck keeps us coming back.'
s2['heading_tag']='h2'
s2['body']="<p>Every golfer has the shot they still talk about. The chip-in from 80 yards. The putt that dropped to win the scramble. Skill or luck, it doesn't really matter. We make the clubs and gear that back you up when it happens.</p>"

c=S['lg-claims']['settings']
c['eyebrow']='What we stand on'
c['heading']='Tour quality. Fair <em>price.</em>'
cl=blk('lg-claims','claim')
cl[0]['settings'].update(title='Built for the moments', text="The chip-in, the long putt that drops, the first ace. That's why we play, and that's who we make things for.")
cl[1]['settings'].update(title='Real quality', text="Tour-level quality in everything we make, on the course and off it.")
cl[2]['settings'].update(title='A fair price', text="We sell direct and put the money into what you use. Pay for the club, not the logo.")

g=S['lg-gtiles']['settings']
g['eyebrow']='Apparel'
g['heading']='On the course and <em>off it</em>'

S['lg-callout']['settings']['body']="We put ad money behind the videos that do well. Your first club is 35% off, and it's refunded after seven approved videos. You earn a share of what your ads sell, and there's no follower minimum."

o=d['order']
for k in ['lg-split-2','lg-claims']: o.remove(k)
i=o.index('lg-cards')+1
o[i:i]=['lg-split-2','lg-claims']
open(p,'w',encoding='utf-8',newline='\n').write(head+json.dumps(d,indent=2,ensure_ascii=False)+'\n')
print(o)
