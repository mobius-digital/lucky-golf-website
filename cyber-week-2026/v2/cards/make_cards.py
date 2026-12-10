# Card pictures built the way Takomo's are: light gradient, thin hatched box behind the head, real club cut-out
# (the site's own product cut-outs) with the shaft running straight off the bottom edge. No generated pixels.
import numpy as np
from PIL import Image, ImageDraw
W,H=1080,1200
def bg():
    y=np.linspace(0,1,H)[:,None]
    top=np.array([250,250,249.]); bot=np.array([214,213,210.])
    g=top*(1-y[...,None])+bot*y[...,None]
    g=np.repeat(g,W,axis=1)
    return Image.fromarray(g.astype(np.uint8)).convert('RGBA')
def hatch(im,box):
    x0,y0,x1,y1=box; L=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(L)
    for k in range(-(y1-y0),x1-x0,34):
        d.line([(x0+k,y1),(x0+k+(y1-y0),y0)],fill=(255,255,255,150),width=3)
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).rectangle(box,fill=255)
    L.putalpha(Image.fromarray(np.minimum(np.asarray(L.split()[3]),np.asarray(m))))
    d2=ImageDraw.Draw(L); d2.rectangle(box,outline=(255,255,255,235),width=3)
    return Image.alpha_composite(im,L)
def tight(c):
    a=np.asarray(c)[:,:,3]>20; ys=np.where(a.any(1))[0]; xs=np.where(a.any(0))[0]
    return c.crop((xs[0],ys[0],xs[-1]+1,ys[-1]+1))

def extend(c,extra):
    # continue the real shaft below the cut-out along its own line (last rows repeated, following the measured slope)
    a=np.asarray(c).copy(); al=a[:,:,3]>40; H0=a.shape[0]
    def mid(r):
        xs=np.where(al[r])[0]; return (xs[0]+xs[-1])/2 if len(xs) else None
    r1,r2=H0-2,H0-60
    m1,m2=mid(r1),mid(r2); slope=(m1-m2)/(r1-r2) if (m1 is not None and m2 is not None) else 0
    # sample 4 rows of plain shaft: the lowest rows whose shaft colour matches the shaft higher up (skips ferrules/bands)
    def col(r):
        xs=np.where(al[r])[0]
        return a[r,xs,:3].mean(0) if len(xs) else None
    ref=col(int(H0*REF.get(CUR,0.80))); best=H0-6
    if ref is not None:
        for r in range(H0-6,int(H0*0.6),-1):
            cc=col(r)
            if cc is not None and np.abs(cc-ref).mean()<18: best=r-3; break
    strip=np.repeat(a[best-6:best+4].astype(np.float32).mean(0,keepdims=True),4,axis=0).astype(np.uint8)
    mb=mid(best+2); 
    out=np.zeros((H0+extra,a.shape[1],4),np.uint8); out[:H0]=a
    for k in range(extra):
        row=strip[k%4]; target=m1+slope*(k+2); sh=int(round(target-mb))
        r=np.zeros_like(row)
        if sh>=0: r[sh:]=row[:row.shape[0]-sh]
        else: r[:sh]=row[-sh:]
        out[H0+k]=r
    # bridge: also restyle the bottom rows between the sampled strip and the cut-out end
    for k in range(best+4,H0):
        row=strip[(k-best)%4]; target=mid(k) if mid(k) is not None else mb; sh=int(round(target-mb))
        r=np.zeros_like(row)
        if sh>=0: r[sh:]=row[:row.shape[0]-sh]
        else: r[:sh]=row[-sh:]
        out[k]=r
    return Image.fromarray(out)
# name: file, club width as share of card width, centre x, top y
SPEC={'gold':('lg-card-up-carver-gold.webp',.42,.56,.20),
      'black':('cut-carver-black.png',.42,.56,.20),
      'blade':('lg-card-up-blade.webp',.50,.52,.28),
      'mallet':('lg-card-up-mallet.webp',.44,.56,.20),
      'stryker':('cut-stryker.png',.30,.58,.18)}
REF={'stryker':0.985,'black':0.97}
for n,(f,wf,cx,ty) in SPEC.items():
    CUR=n
    im=hatch(bg(),(int(W*.20),int(H*.24),int(W*.76),int(H*.52)))
    c=tight(Image.open(f).convert('RGBA'))
    w=int(W*wf); h=int(c.height*w/c.width); c=c.resize((w,h),Image.LANCZOS)
    x=int(W*cx-w/2); y=int(H*ty)
    if y+h<H+10: c=extend(c,H+10-(y+h))
    im.alpha_composite(c,(x,y))
    im.convert('RGB').save(f'lg-cw-card-{n}.jpg',quality=88,optimize=True,progressive=True)
s=Image.new('RGB',(5*270,300)); 
for i,n in enumerate(SPEC): s.paste(Image.open(f'lg-cw-card-{n}.jpg').resize((270,300)),(i*270,0))
s.save(r'C:\Users\wetzl\AppData\Local\Temp\claude\4bf3f02c76d68a8f\4828c285-5f30-4d91-9ecd-962b7aba0a3b\scratchpad\cards5.jpg',quality=85)
