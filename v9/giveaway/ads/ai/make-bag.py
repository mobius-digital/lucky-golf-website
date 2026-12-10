# make-bag.py : load the AI stand bag (a prop, not a prize) with the REAL club cutouts, heads up, shafts behind the rim.
# writes assets/bag-loaded.png (RGBA). The clubs are the real product photos, only rotated and scaled.
import os
import numpy as np
from PIL import Image, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(H, '..', 'assets')
bag = Image.open(os.path.join(H, 'cut', 'bag.png')).convert('RGBA')
# the cutout fills enclosed gaps (inside the carry handle, between straps); the bag is black, so near-white is background
a = np.asarray(bag).copy()
wh = a[:, :, :3].min(-1) > 175; a[wh, 3] = 0
bag = Image.fromarray(a)
bw, bh = bag.size


def club(f, flip, w):
    im = Image.open(os.path.join(A, f)).convert('RGBA'); im = im.crop(im.getchannel('A').getbbox())
    if flip: im = im.crop((0, 26, im.width, im.height)).rotate(180, expand=True)  # the top rows of the stub are cast shadow
    g = np.asarray(im).copy(); c = g[:, :, :3].astype(int)
    g[(g[:, :, 3] < 235) & (c.max(-1) - c.min(-1) < 30) & (c.min(-1) > 90), 3] = 0  # the studio floor shadow under the sole
    im = Image.fromarray(g)
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    # lengthen the shaft by repeating its own last pixel rows (the real shaft, carried straight down into the bag)
    ext = Image.new('RGBA', (im.width, im.height + 420)); ext.paste(im, (0, 0))
    al = np.asarray(im)[:, :, 3] > 128
    xs = [(y, np.where(al[y])[0].mean()) for y in range(im.height - 60, im.height) if al[y].any()]
    slope = np.polyfit([y for y, _ in xs], [x for _, x in xs], 1)[0]  # keep the shaft's own lean
    band = im.crop((0, im.height - 2, im.width, im.height))
    for y in range(im.height, im.height + 420, 2): ext.paste(band, (int(round(slope * (y - im.height + 2))), y), band)
    return ext


W = club('lg-gold-full-cut.webp', True, 190)
P = club('lg-mallet-full-cut.webp', True, 180)
Y = club('stryker-card.webp', False, 150)
pad = 360
can = Image.new('RGBA', (bw + 160, bh + pad), (0, 0, 0, 0))
ox = 80
rim = pad + 72          # back rim of the opening, canvas y
# inner edge of the front rim padding (bag px): clubs are only seen above this curve, inside the opening
CX, CY, RX, RY = 240, 92, 168, 52
can.alpha_composite(bag, (ox, pad))
clubs = Image.new('RGBA', can.size)
# (image, x of its centre as a share of the bag width, how far the head top rises above the back rim, tilt)
for im, cx, rise, tilt in [(Y, 0.36, 330, 16), (P, 0.66, 330, 4), (W, 0.30, 190, -7), (W, 0.50, 250, 0), (W, 0.72, 205, 9)]:
    r = im.rotate(tilt, expand=True, resample=Image.BICUBIC)
    clubs.alpha_composite(r, (int(ox + bw * cx - r.width / 2), rim - rise))
m = np.asarray(clubs).copy()
yy, xx = np.mgrid[:m.shape[0], :m.shape[1]]; bx, by = xx - ox, yy - pad
inside = np.clip(1 - ((bx - CX) / RX) ** 2, 0, None)
hide = (by > 60) & ((np.abs(bx - CX) > RX) | (by > CY + RY * np.sqrt(inside)))
m[hide, 3] = 0
can.alpha_composite(Image.fromarray(m))
can = can.crop(can.getchannel('A').getbbox())
can.save(os.path.join(A, 'bag-loaded.png')); print(can.size)
