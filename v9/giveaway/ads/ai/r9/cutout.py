# White-background product photo -> RGBA cutout. Background = pixels connected to the border that are light and grey.
import sys, cv2, numpy as np
from scipy import ndimage
src, dst = sys.argv[1], sys.argv[2]
im = cv2.imread(src); h, w = im.shape[:2]
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
light = (hsv[..., 2] > 170) & (hsv[..., 1] < 40)
lab, n = ndimage.label(light)
edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
bg = np.isin(lab, list(edge))
# soft shadows under the club: grey-ish low saturation pixels touching bg
shadow = (hsv[..., 1] < 30) & (hsv[..., 2] > 120)
lab2, _ = ndimage.label(shadow | bg)
bg = np.isin(lab2, list(set(np.unique(lab2[bg])) - {0}))
fg = ~bg
fg = ndimage.binary_opening(fg, iterations=1)
lab3, n3 = ndimage.label(fg)
if n3:
    sizes = ndimage.sum(fg, lab3, range(1, n3 + 1)); fg = lab3 == (np.argmax(sizes) + 1)
fg = ndimage.binary_fill_holes(fg)
a = cv2.GaussianBlur((fg * 255).astype(np.uint8), (0, 0), 1.0)
a = cv2.erode(a, np.ones((2, 2), np.uint8))
out = np.dstack([im, a]); cv2.imwrite(dst, out)
