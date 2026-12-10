# swap-heads.py SRC OUT : put the REAL club heads (product photo cutouts) over the AI-drawn heads in a scene.
# AI draws the scene, shafts and grips (it gets those right); the heads, where it goes wrong, come from our photos.
# Each cutout is colour-matched to the AI head it replaces (mean/std per channel), then gets a wet-floor reflection.
import sys, os
import numpy as np
import cv2
from PIL import Image, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(H, '..', 'assets')
src, out = sys.argv[1], sys.argv[2]
im = Image.open(os.path.join(H, src)).convert('RGB')


def cut(f, crop_top=0, flip_v=False, flip_h=False):
    c = Image.open(os.path.join(A, f)).convert('RGBA'); c = c.crop(c.getchannel('A').getbbox())
    g = np.asarray(c).copy(); rgb = g[:, :, :3].astype(int)
    g[(g[:, :, 3] < 235) & (rgb.max(-1) - rgb.min(-1) < 30) & (rgb.min(-1) > 90), 3] = 0  # studio floor shadow
    c = Image.fromarray(g)
    if flip_v: c = c.transpose(Image.FLIP_TOP_BOTTOM)
    if flip_h: c = c.transpose(Image.FLIP_LEFT_RIGHT)
    if crop_top: c = c.crop((0, crop_top, c.width, c.height))
    return c.crop(c.getchannel('A').getbbox())


def match(c, box):
    """grade the cutout so its colours sit like the AI head did under this scene's light"""
    ref = np.asarray(im.crop(box)).reshape(-1, 3).astype(float)
    a = np.asarray(c).astype(float); m = a[:, :, 3] > 200
    for k in range(3):
        s = a[:, :, k][m]; a[:, :, k] = (a[:, :, k] - s.mean()) / (s.std() + 1e-6) * ref[:, k].std() + ref[:, k].mean()
    a[:, :, :3] = a[:, :, :3].clip(0, 255)
    return Image.fromarray(a.astype('uint8'))


def erase(boxes):
    """paint the AI head (and its reflection) out of the scene before the real one goes on"""
    global im
    a = np.asarray(im).copy(); m = np.zeros(a.shape[:2], 'uint8')
    for x0, y0, x1, y1 in boxes: m[y0:y1, x0:x1] = 255
    im = Image.fromarray(cv2.inpaint(a, m, 9, cv2.INPAINT_TELEA))


def place(c, x, y, w, box, floor):
    c = c.resize((w, round(c.height * w / c.width)), Image.LANCZOS)
    c = match(c, box)
    base = im.convert('RGBA')
    # reflection on the wet floor: flipped, squashed a little, blurred, fading out
    r = c.transpose(Image.FLIP_TOP_BOTTOM); r = r.resize((r.width, int(r.height * .8)))
    ra = np.asarray(r).astype(float); fade = np.linspace(.42, 0, r.height)[:, None]; ra[:, :, 3] *= fade
    r = Image.fromarray(ra.astype('uint8')).filter(ImageFilter.GaussianBlur(2))
    base.alpha_composite(r, (x, floor))
    base.alpha_composite(c, (x, y))
    return base.convert('RGB')


SW = [  # (file, crop_top px of the cutout to drop the shaft stub, flip, x, y, width, AI head box for colour, floor y)
]
if __name__ == '__main__':
    import json
    for f, ct, fl, fh, x, y, w, box, floor, er in json.loads(sys.argv[3]):
        ref = im.copy(); erase(er); im2 = im; im = ref
        c = cut(f, ct, fl, fh); c = c.resize((w, round(c.height * w / c.width)), Image.LANCZOS); c = match(c, tuple(box))
        im = im2
        base = im.convert('RGBA')
        r = c.transpose(Image.FLIP_TOP_BOTTOM); r = r.resize((r.width, int(r.height * .8)))
        ra = np.asarray(r).astype(float); ra[:, :, 3] *= np.linspace(.42, 0, r.height)[:, None]
        base.alpha_composite(Image.fromarray(ra.astype('uint8')).filter(ImageFilter.GaussianBlur(2)), (x, floor))
        base.alpha_composite(c, (x, y)); im = base.convert('RGB')
    im.save(os.path.join(H, out), quality=95); print('saved', out)
