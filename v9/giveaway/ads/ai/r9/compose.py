# Real Shopify product photos into the empty Astra Lucky bag. All products get the same grade so they match.
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops
R='ai/r9/'
scene=Image.open(R+'mega01-empty.png').convert('RGBA'); W,H=scene.size

def load(n, shaft_rgb, ext=900, clean=True):
    c=Image.open(R+f'cut/{n}.png').convert('RGBA'); c=c.crop(c.getchannel('A').getbbox())
    # drop the grey floor-shadow left under the sole (bottom 60px of the photo)
    arr=np.array(c); hsv=cv2.cvtColor(arr[...,:3],cv2.COLOR_RGB2HSV); hh=arr.shape[0]
    grey=(hsv[...,1]<85)&(hsv[...,2]>70); grey[:hh-90]=False
    if not clean: grey[:hh-28]=False
    arr[...,3][grey]=0; c=Image.fromarray(arr).rotate(180)
    a=np.array(c)[...,3]; ys=np.where(a.max(1)>200)[0]; yb=ys.max()
    row=np.where(a[yb-3]>200)[0]; x0,x1=row.min(),row.max()
    big=Image.new('RGBA',(c.width,c.height+ext),(0,0,0,0)); big.paste(c,(0,0))
    d=ImageDraw.Draw(big); w=x1-x0
    for i in range(w+1):  # cylinder shading across the shaft
        t=i/max(w,1); k=0.55+0.6*np.sin(np.pi*t)**0.6
        col=tuple(int(min(255,v*k)) for v in shaft_rgb)+(255,)
        d.line((x0+i,yb-4,x0+i,yb+ext),fill=col)
    return big

def grade(c):
    rgb=c.convert('RGB'); a=c.getchannel('A')
    rgb=ImageEnhance.Brightness(rgb).enhance(0.86); rgb=ImageEnhance.Contrast(rgb).enhance(1.12)
    r,g,b=rgb.split(); b=b.point(lambda v:int(v*0.82)); g=g.point(lambda v:int(v*0.95)); rgb=Image.merge('RGB',(r,g,b))
    # warm backlight rim on the edges
    an=np.array(a).astype(np.float32)/255; er=cv2.erode(an,np.ones((5,5),np.uint8)); edge=np.clip(an-er,0,1)
    edge=cv2.GaussianBlur(edge,(0,0),1.2)
    arr=np.array(rgb).astype(np.float32); rim=np.array([255,196,120],np.float32)
    arr=arr+edge[...,None]*rim*0.35; arr=np.clip(arr,0,255).astype(np.uint8)
    out=Image.fromarray(arr).convert('RGBA'); out.putalpha(a); return out

def glow(c, rad=10, s=0.25):
    a=c.getchannel('A').filter(ImageFilter.GaussianBlur(rad)).point(lambda v:int(v*s))
    g=Image.new('RGBA',c.size,(255,180,90,0)); g.putalpha(a); return g

GOLD=(205,160,60); BLACK=(28,26,24)
items=[ # name, shaft colour, scale, tilt deg (+ = counter-clockwise), top-centre x,y of the head
 ('carver-back',GOLD,0.25,-30,445,385),
 ('carver-back',GOLD,0.25,-14,575,420),
 ('carver-back',GOLD,0.25,-22,340,455),
 ('stryker-crown',BLACK,0.30,-10,690,470),
 ('mallet-top',GOLD,0.25,6,485,520),
]
layer=Image.new('RGBA',scene.size,(0,0,0,0))
for n,sh,s,tilt,cx,cy in items:
    c=Image.open(R+f'cut/{n}.png'); bb=c.getchannel('A').getbbox(); ext=int(700/s)
    c=load(n,sh,ext,clean=n!='stryker-crown')
    c=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS)
    c=grade(c).rotate(tilt,resample=Image.BICUBIC,expand=True)
    a=np.array(c)[...,3]; ys=np.where(a.max(1)>200)[0]; hy=ys.min()
    xs=np.where(a[hy:hy+40].max(0)>200)[0]; hx=(xs.min()+xs.max())//2
    pos=(int(cx-hx),int(cy-hy))
    g=glow(c); layer.alpha_composite(g,pos); layer.alpha_composite(c,pos)
# clubs exist only above the bag's top edge (shafts go into the bag)
top=[(0,0),(W,0),(W,760),(645,760),(632,730),(618,706),(603,690),(585,678),(555,667),(520,660),(480,656),(430,655),(380,658),(345,664),(326,676),(318,692),(300,760),(0,760)]
keep=Image.new('L',(W,H),0); ImageDraw.Draw(keep).polygon(top,fill=255); keep=keep.filter(ImageFilter.GaussianBlur(1.2))
la=ImageChops.multiply(layer.getchannel('A'),keep); layer.putalpha(la)
out=scene.copy(); out.alpha_composite(layer)
# bag in front of the shafts
bag=Image.new('L',(W,H),0)
ImageDraw.Draw(bag).polygon([(318,692),(326,676),(345,664),(380,658),(430,655),(480,656),(520,660),(555,667),(585,678),(603,690),(618,706),(632,730),(645,760),(660,820),(680,900),(700,1000),(720,1300),(220,1300),(250,900),(300,760)],fill=255)
bag=bag.filter(ImageFilter.GaussianBlur(1.2))
out=Image.composite(scene,out,bag)
out.convert('RGB').save(R+'mega02-real.png')
out.convert('RGB').crop((260,400,760,800)).resize((1000,800)).save(R+'qa/real-heads.jpg',quality=92)
