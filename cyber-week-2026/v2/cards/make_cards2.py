# v2 cards: the REAL relit photos (full natural shaft, nothing stretched), background flattened to white and
# multiplied onto Takomo's light gradient, so the photo melts into the card. The photo's bottom edge sits on the
# card's bottom edge, so every shaft runs off the card. A hatched box sits behind each head (found automatically).
import json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
SRC = r"C:\Users\wetzl\Lucky Golf\Raw\relit-light-cw-2026-11-30"
PEEK = r"C:\Users\wetzl\AppData\Local\Temp\claude\4bf3f02c76d68a8f\4828c285-5f30-4d91-9ecd-962b7aba0a3b\scratchpad\cards5.jpg"
W, H = 1080, 1500

def bg():
    y = np.linspace(0, 1, H)[:, None, None]
    return np.repeat(np.array([250, 250, 249.]) * (1 - y) + np.array([218, 217, 214.]) * y, W, axis=1)

def flatten(p):
    a = np.asarray(p, np.float32)
    med = np.median(a.reshape(-1, 3)[:20000], 0)
    club = (np.abs(a - med).max(2) > 28)
    m = Image.fromarray((club * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(25))
    fill = a.copy(); fill[np.asarray(m) > 0] = med
    b = np.asarray(Image.fromarray(fill.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(60)), np.float32)
    return np.clip(a / np.maximum(b, 1) * 255, 0, 255)

def hatch(arr, box):
    im = Image.fromarray(arr.clip(0, 255).astype(np.uint8)).convert('RGBA'); x0, y0, x1, y1 = box
    L = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for k in range(-(y1 - y0), x1 - x0, 34): d.line([(x0 + k, y1), (x0 + k + (y1 - y0), y0)], fill=(255, 255, 255, 200), width=3)
    msk = Image.new('L', im.size, 0); ImageDraw.Draw(msk).rectangle(box, fill=255)
    L.putalpha(Image.fromarray(np.minimum(np.asarray(L.split()[3]), np.asarray(msk))))
    ImageDraw.Draw(L).rectangle(box, outline=(255, 255, 255, 255), width=3)
    return np.asarray(Image.alpha_composite(im, L).convert('RGB'), np.float32)

# file, photo width (share of card width), photo left x (share), which side the card text sits on
# photo size (share of card HEIGHT), where the head centre should land (share of width), text side
SPEC = {'gold': ('in-gold2.jpg', .56, .54, 'l'), 'black': ('in-black.jpg', .56, .54, 'l'),
        'blade': ('in-blade.jpg', .60, .50, 'l'), 'mallet': ('in-mallet.jpg', .60, .50, 'l'),
        'stryker': ('in-stryker.jpg', .58, .54, 'l')}
side = {}
for n, (f, hf, hcx, ts) in SPEC.items():
    p = Image.open(os.path.join(SRC, f)).convert('RGB'); s = int(H * hf); p = p.resize((s, s), Image.LANCZOS)
    ph = flatten(p) / 255
    y = H - s
    club = ph.min(2) < 0.80
    if n == 'mallet':  # the source has a grey wall shadow above the head: keep only coloured or dark pixels
        chroma = ph.max(2) - ph.min(2)
        club = club & ((chroma > 0.07) | (ph.max(2) < 0.42))
        club = np.asarray(Image.fromarray((club*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5)))>127
    keep = np.asarray(Image.fromarray((club*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(3)),np.float32)/255
    ph = ph*keep[...,None] + (1-keep[...,None])
    rows = np.where(club.any(1))[0]; top = rows[0]
    hb = club[top:top + int(s * 0.36)]; cols = np.where(hb.any(0))[0]; hr = np.where(hb.any(1))[0]
    x = int(W * hcx - (cols[0] + cols[-1]) / 2)
    hx0, hx1 = x + cols[0], x + cols[-1]; hy0, hy1 = y + top, y + top + hr[-1]
    cx, cy = (hx0 + hx1) / 2, (hy0 + hy1) / 2; bw = (hx1 - hx0) * 0.95; bh = (hy1 - hy0) * 0.85
    box = (int(cx - bw / 2 - W * .04), int(cy - bh / 2), int(cx + bw / 2 - W * .04), int(cy + bh / 2 + H * .03))
    card = hatch(bg(), box)
    sx0, sx1 = max(0, -x), min(s, W - x)
    card[y:y + s, x + sx0:x + sx1] *= ph[:, sx0:sx1]
    Image.fromarray(card.clip(0, 255).astype(np.uint8)).save(f'lg-cw-card-{n}.jpg', quality=88, optimize=True, progressive=True)
    side[n] = ts
json.dump(side, open('sides.json', 'w'))
o = Image.new('RGB', (5 * 270, 375))
for i, n in enumerate(SPEC): o.paste(Image.open(f'lg-cw-card-{n}.jpg').resize((270, 375)), (i * 270, 0))
o.save(PEEK, quality=85)
