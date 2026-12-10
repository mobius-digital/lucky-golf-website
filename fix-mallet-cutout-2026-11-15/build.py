import numpy as np, cv2
from PIL import Image
S=__import__('sys').argv[1]
src=np.array(Image.open(f'{S}/1_b00c01f0-8116-464a-a39c-08a6ebf82b6f.webp').convert('RGB')).astype(np.float32)
mi=np.array(Image.open(f'{S}/mask_isnet-general-use.png').convert('L')).astype(np.float32)/255
# hand fix: gold rim lit near-white. Yellowness (R-B) marks gold even when blown out; white bg has R-B ~0.
yel=src[...,0]-src[...,2]
ay=np.clip((yel-8)/30,0,1)
near=cv2.dilate((mi>0.5).astype(np.uint8),np.ones((25,25),np.uint8)).astype(bool)
ay[~near]=0
ay=cv2.GaussianBlur(ay,(3,3),0)
a=np.maximum(mi,ay)
# fill pinholes inside the club
solid=(a>0.5).astype(np.uint8)
cl=cv2.morphologyEx(solid,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
a=np.where((cl==1)&(a<0.5),1.0,a)
# drop white bloom: soft edge pixels with no gold tint
soft=(a<0.95)&(yel<18)
a=np.where(soft,a*np.clip((yel-4)/14,0,1),a)
# shaft: solid between its two outer edges (the blown-white highlight stripe is metal, not background)
for y in range(0,815):
    xs=np.where(a[y]>0.5)[0]
    if len(xs)>1 and xs[-1]-xs[0]<160: a[y,xs[0]:xs[-1]+1]=1.0
# drop bright grey haze (camera bloom), not the dark chrome shaft
mx=src.max(-1);sat=mx-src.min(-1)
rows=np.arange(a.shape[0])[:,None]>=1550
haze=(a<0.98)&(mx>170)&(sat<28)&rows
a=np.where(haze,0,a)
a=cv2.GaussianBlur(a.astype(np.float32),(3,3),0)
# un-matte the white background out of edge pixels
W=255.0; aa=np.clip(a,1e-3,1)[...,None]
fg=np.clip((src-(1-aa)*W)/aa,0,255)
fg=np.where(a[...,None]>0.98,src,fg)
rgba=np.dstack([fg,a*255]).astype(np.uint8)
full=Image.fromarray(rgba,'RGBA'); full.save(f'{S}/mallet_full_2048.png')
# same framing as the old 1000px card cutout: club bbox x459..1691,y0..1727 -> x88..727,y70..966
k=896/1727; ox=88-459*k; oy=70
M=np.float32([[k,0,ox],[0,k,oy]])
# premultiply for clean resampling
pm=rgba.astype(np.float32); pm[...,:3]*=pm[...,3:]/255
out=cv2.warpAffine(pm,M,(1000,1000),flags=cv2.INTER_AREA,borderValue=0)
al=out[...,3:]; out[...,:3]=np.where(al>0,out[...,:3]/np.maximum(al,1e-3)*255,0)
img=Image.fromarray(np.clip(out,0,255).astype(np.uint8),'RGBA')
img.save(f'{S}/lg-card-mallet-fixed.webp','WEBP',quality=92,method=6)
img.save(f'{S}/lg-card-mallet-fixed.png')
