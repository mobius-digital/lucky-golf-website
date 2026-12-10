# Ad 2 (Takomo "Back to Golf" staging): Astra empty locker room (scene02.png) + the REAL Shopify product photos, one shared grade.
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
R='ai/r9/'; A='assets/'
SCENE=Image.open(R+'scene02.png').convert('RGB')

def grade(c, bright=0.9, rim=0.22):
    a=c.getchannel('A'); rgb=c.convert('RGB')
    rgb=ImageEnhance.Brightness(rgb).enhance(bright); rgb=ImageEnhance.Contrast(rgb).enhance(1.05)
    r,g,b=rgb.split(); b=b.point(lambda v:int(v*0.86)); g=g.point(lambda v:int(v*0.96)); rgb=Image.merge('RGB',(r,g,b))
    an=np.array(a).astype(np.float32)/255; er=cv2.erode(an,np.ones((5,5),np.uint8)); edge=cv2.GaussianBlur(np.clip(an-er,0,1),(0,0),1.2)
    # window light from the left: rim only on the left half of each edge
    xs=np.linspace(1,0,an.shape[1])[None,:]; edge=edge*xs
    arr=np.clip(np.array(rgb).astype(np.float32)+edge[...,None]*np.array([255,200,130])*rim,0,255).astype(np.uint8)
    o=Image.fromarray(arr).convert('RGBA'); o.putalpha(a); return o

def shadow(img, box, op=150, blur=14):
    s=Image.new('RGBA',img.size,(0,0,0,0)); ImageDraw.Draw(s).ellipse(box,fill=(10,6,2,op)); img.alpha_composite(s.filter(ImageFilter.GaussianBlur(blur)))

def put(img, c, x, y): img.alpha_composite(c,(int(x),int(y)))

def fit(path, w, crop=True):
    c=Image.open(path).convert('RGBA')
    if crop: c=c.crop(c.getchannel('A').getbbox())
    return c.resize((int(w),int(c.height*w/c.width)),Image.LANCZOS)

def club(cut, s, shaft_rgb, grip_rgb, length, grip_w, tilt):
    c=Image.open(R+f'cut/{cut}.png').convert('RGBA'); c=c.crop(c.getchannel('A').getbbox())
    arr=np.array(c); hsv=cv2.cvtColor(arr[...,:3],cv2.COLOR_RGB2HSV); hh=arr.shape[0]
    grey=(hsv[...,1]<85)&(hsv[...,2]>70); grey[:hh-60]=False; arr[...,3][grey]=0; c=Image.fromarray(arr)
    c=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS)
    a=np.array(c)[...,3]; row=np.where(a[2]>200)[0]; x0,x1=row.min(),row.max(); sw=x1-x0+1
    ext=int(length); big=Image.new('RGBA',(c.width+40,c.height+ext),(0,0,0,0)); big.paste(c,(20,ext)); d=ImageDraw.Draw(big)
    cx=20+(x0+x1)/2
    for yy in range(ext+3):  # shaft then grip, cylinder shaded, grip tapers
        t=yy/ext; ingrip=yy<ext*0.3; col=grip_rgb if ingrip else shaft_rgb
        w=(grip_w*(0.8+0.2*(yy/(ext*0.3))) if ingrip else sw)
        for i in range(int(w)+1):
            u=i/max(w,1); k=0.45+0.5*np.sin(np.pi*u)**0.8+0.55*np.exp(-((u-0.32)/0.09)**2)
            px=cx-w/2+i; d.point((px,yy),fill=tuple(int(min(255,v*k)) for v in col)+(255,))
    d.ellipse((cx-grip_w/2,-3,cx+grip_w/2,5),fill=tuple(int(v*0.8) for v in grip_rgb)+(255,))
    return grade(big).rotate(tilt,resample=Image.BICUBIC,expand=True)

def render(box, out_w, name):
    sc=SCENE.crop(box); K=out_w/sc.width; out=sc.resize((out_w,int(sc.height*K)),Image.LANCZOS).convert('RGBA')
    X=lambda x:(x-box[0])*K; Y=lambda y:(y-box[1])*K
    pb=grade(fit(A+'lg-polo-signature-black-cut.webp',185*K),0.95); pw=grade(fit(R+'cut/polo-white.png',205*K),0.93)
    shadow(out,(X(345),Y(688),X(600),Y(913)),110,int(30*K/1.7))
    put(out,pb,X(420)-pb.width/2,Y(665)); put(out,pw,X(540)-pw.width/2,Y(669))
    hb=grade(fit(A+'lg-hat-black-gold-classic-cut.webp',148*K),0.95); hw=grade(fit(R+'../../assets/lg-hat-white-gold-classic-cut.webp',137*K),0.85)
    shadow(out,(X(227),Y(1121),X(387),Y(1150)),170,6); shadow(out,(X(399),Y(1122),X(553),Y(1152)),170,6)
    put(out,hb,X(307)-hb.width/2,Y(1142)-hb.height); put(out,hw,X(476)-hw.width/2,Y(1143)-hw.height)
    GOLD=(205,160,60); WHITE=(236,232,224); BLACK=(26,24,22)
    k=K/1.6875
    specs=[('carver-back',0.22,GOLD,WHITE,820,26,-9,505),('carver-back',0.22,GOLD,WHITE,820,26,-7,553),('carver-back',0.22,GOLD,WHITE,820,26,-5,601),
           ('mallet-top',0.24,GOLD,WHITE,780,38,-3,660),('stryker-crown',0.38,BLACK,BLACK,800,28,-1,722)]
    for cut,s,sh,gr,L,gw,tilt,x in specs:
        c=club(cut,s*k,sh,gr,L*k,gw*k,tilt)
        shadow(out,(X(x)-70*k,Y(1340)-20*k,X(x)+70*k,Y(1340)+5*k),140,8)
        put(out,c,X(x)-c.width/2,Y(1340)-c.height)
    out.convert('RGB').save(R+name)

render((150,290,790,1430),1080,'guide03.png')
