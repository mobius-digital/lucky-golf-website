# cutout.py SRC OUT [tol] : cut a club off a white studio background (flood fill from the border), PNG with alpha
import sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

src, out = sys.argv[1], sys.argv[2]
tol = float(sys.argv[3]) if len(sys.argv) > 3 else 22
im = Image.open(src).convert('RGB')
a = np.asarray(im).astype(float)
# distance from the local background colour (sampled at the corners)
bg = np.median(np.concatenate([a[:8, :8].reshape(-1, 3), a[:8, -8:].reshape(-1, 3), a[-8:, :8].reshape(-1, 3), a[-8:, -8:].reshape(-1, 3)]), axis=0)
d = np.sqrt(((a - bg) ** 2).sum(-1))
near = d < tol
lab, _ = ndimage.label(near)
edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
bgmask = np.isin(lab, list(edge))
fg = ~bgmask
fg = ndimage.binary_opening(fg, iterations=1)
fg = ndimage.binary_fill_holes(fg)
alpha = Image.fromarray((fg * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
rgba = im.convert('RGBA'); rgba.putalpha(alpha)
bbox = alpha.getbbox(); rgba = rgba.crop(bbox)
rgba.save(out); print(out, rgba.size)
