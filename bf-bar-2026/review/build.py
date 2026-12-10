"""Builds the review page: Takomo vs Lucky side by side, then the rebuilt screens.
Sources: ../shots-takomo (Nov 18), Nov 17 Takomo shots from the plan page (tk17/), ../shots-v1 (first build), ../shots (rebuild).
Run: python -I build.py  -> index.html + img/*.webp"""
import pathlib, html
from PIL import Image
HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent
IMG = HERE / 'img'; IMG.mkdir(exist_ok=True)
SRC = {'tk': ROOT / 'shots-takomo', 'tk17': HERE / 'tk17', 'v1': ROOT / 'shots-v1', 'new': ROOT / 'shots'}
for pre, d in SRC.items():
    for p in sorted(list(d.glob('*.png')) + list(d.glob('*.jpg'))):
        if 'full' in p.stem: continue
        out = IMG / ('%s-%s.webp' % (pre, p.stem))
        im = Image.open(p).convert('RGB'); im.thumbnail((900, 1600)); im.save(out, 'WEBP', quality=78)

def img(name, cap, cls=''):
    f = IMG / (name + '.webp')
    if not f.exists():
        return '<figure class="miss %s"><figcaption>%s<br><i>not captured</i></figcaption></figure>' % (cls, html.escape(cap))
    return '<figure class="%s"><a href="img/%s.webp"><img src="img/%s.webp" alt="%s" loading="lazy"></a><figcaption>%s</figcaption></figure>' % (cls, name, name, html.escape(cap), html.escape(cap))

def pair(tk, tkcap, us, uscap):
    return '<div class="pair">' + img(tk, 'Takomo · ' + tkcap, 'is-tk') + img(us, 'Lucky (rebuilt) · ' + uscap, 'is-us') + '</div>'

W = {'375': 'Phone', '768': 'iPad', '1280': 'Desktop'}
# Takomo cart states by value vs ours by clubs
TK_STATES = [('0empty', 'empty'), ('1under', '$579, nothing unlocked'), ('2wedge', '$848, free wedge unlocked'), ('3putter', '$908, putter unlocked'), ('4all', '$1,177, all unlocked')]
US_STATES = [0, 1, 2, 3, 3]

sides = []
for w, lab in W.items():
    rows = [pair('tk-%s-bf-page-top' % w, lab + ' BF page', 'new-%s-bf-page-1clubs' % w, lab + ' BF page'),
            pair('tk-%s-pdp-1under' % w, lab + ' product page, top', 'new-%s-club-page-1clubs' % w, lab + ' club page, top'),
            pair('tk-%s-pdp-1under-scrolled' % w, lab + ' product page, under the price', 'new-%s-club-price-1clubs' % w, lab + ' club page, under the price')]
    for (k, kl), n in zip(TK_STATES, US_STATES):
        if k == '3putter': continue
        rows.append(pair('tk-%s-cart-%s' % (w, k), lab + ' cart, ' + kl, 'new-%s-bag-%dclubs' % (w, n), lab + ' bag, %d club%s' % (n, '' if n == 1 else 's')))
    sides.append('<section class="w" id="w%s"><h3>%s · %spx</h3>%s</section>' % (w, lab, w, ''.join(rows)))

old = ''.join(img('tk17-' + n, c) for n, c in [('cart-locked', 'Cart, locked'), ('cart-unlocked', 'Cart, unlocked: SELECT / LOCKED cards'), ('pick-sheet', 'Pick your free club'), ('cart-after', 'After the pick: band folds, FREE line'), ('pdp-preview', 'Product page: grey preview on the bar'), ('tablet-bf', 'iPad: one-row band under the header')])

STATES = [(0, 'Free wedge with 3 clubs ($100 off)'), (1, 'Add a 2nd club: $50 off.'),
          (2, '$50 off ✓ Add a 3rd club: free wedge.'), (3, 'Folds to: Your free wedge ✓ $100 off your 3 clubs. Ships free.')]
rebuilt = []
for n, line in STATES:
    cells = ''.join(img('new-%s-club-page-%dclubs' % (w, n), lab + ' · club page') + img('new-%s-bag-%dclubs' % (w, n), lab + ' · bag') for w, lab in W.items())
    rebuilt.append('<section class="st"><h3><span class="n">%d club%s</span> %s</h3><div class="grid">%s</div></section>' % (n, '' if n == 1 else 's', html.escape(line), cells))
price = '<div class="grid">' + ''.join(img('new-375-club-price-%dclubs' % n, 'Phone · under the price, %d club%s' % (n, '' if n == 1 else 's')) for n in range(4)) + ''.join(img('new-%s-early-access-1clubs' % w, lab + ' · early access') for w, lab in W.items() if w != '375') + '</div>'
v1 = '<div class="grid">' + ''.join(img('v1-%s-bag-2clubs' % w, 'First build · ' + lab + ' bag, 2 clubs') + img('v1-%s-club-page-2clubs' % w, 'First build · ' + lab + ' club page') for w, lab in W.items()) + '</div>'
math = '<div class="grid">' + img('new-375-bag-2clubs', 'Phone bag, 2 Carvers $148: Pick your free wedge') + img('new-375-sheet-2clubs', 'Phone: the pick sheet') + img('new-375-bag-3clubs', 'After: 3 Carvers $197 ($100 off), band folds') + img('new-1280-bag-2clubs', 'Desktop bag, 2 clubs') + img('new-1280-sheet-2clubs', 'Desktop: the pick sheet') + img('new-768-sheet-2clubs', 'iPad: the pick sheet') + '</div>'

t = open(HERE / 'template.html', encoding='utf-8').read()
for k, v in {'{{SIDES}}': '\n'.join(sides), '{{OLD}}': old, '{{REBUILT}}': '\n'.join(rebuilt), '{{PRICE}}': price, '{{V1}}': v1, '{{MATH}}': math}.items():
    t = t.replace(k, v)
open(HERE / 'index.html', 'w', encoding='utf-8').write(t)
print('ok', len(list(IMG.glob('*.webp'))), 'images')
