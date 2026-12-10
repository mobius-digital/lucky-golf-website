"""Apply the PDP layout change onto a fresh pull (prev/) -> push/. Tiles off on product pages, one real photo in the copy block."""
import re, json, pathlib, shutil, filecmp
SRC, OUT = pathlib.Path('prev'), pathlib.Path('push')
shutil.rmtree(OUT, ignore_errors=True); (OUT/'templates').mkdir(parents=True); (OUT/'sections').mkdir()
assert filecmp.cmp(SRC/'sections/lg-club-copy.liquid', 'live/sections/lg-club-copy.liquid', shallow=False), 'copy section changed since my pull'
shutil.copy('build/sections/lg-club-copy.liquid', OUT/'sections/lg-club-copy.liquid')
PICK = {'blade': 2, 'mallet': 11, 'blade-black': 1, 'mallet-black': 1, 'carver-gold': 1, 'stryker': 1, 'havoc': None}
for n, mn in PICK.items():
    t = (SRC/f'templates/product.club-{n}.json').read_text(encoding='utf-8-sig')
    m = re.match(r'(\s*/\*.*?\*/\s*)+', t, flags=re.S); hdr = m.group(0) if m else ''
    d = json.loads(t[len(hdr):])
    if 'tiles' in d['sections']: d['sections']['tiles']['disabled'] = True
    if mn: d['sections']['copy']['settings']['media_n'] = mn
    (OUT/f'templates/product.club-{n}.json').write_text(hdr + json.dumps(d, indent=2, ensure_ascii=False), encoding='utf-8')
    print(n, 'ok')
