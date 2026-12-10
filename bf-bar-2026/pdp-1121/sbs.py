import sys
from PIL import Image
d, names, out, y0, y1 = sys.argv[1], sys.argv[2].split(','), sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
W = 260
ims = []
for n in names:
    try: im = Image.open(f'{d}/{n}.jpg')
    except Exception: im = Image.new('RGB', (390, 1000), 'red')
    s = W / im.width; im = im.resize((W, int(im.height * s)))
    ims.append(im.crop((0, int(y0), W, min(int(y1), im.height))))
H = max(i.height for i in ims); c = Image.new('RGB', (W * len(ims) + 10 * (len(ims) - 1), H), 'white')
for k, i in enumerate(ims): c.paste(i, (k * (W + 10), 0))
c.save(out, quality=70)
