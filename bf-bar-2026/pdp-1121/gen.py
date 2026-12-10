"""Build the side-by-side comparison page: cmp/index.html + cmp/img/*.webp from shots3/."""
import pathlib, json, html
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
ROOT = pathlib.Path(__file__).parent; SH = ROOT/'shots3'; OUT = ROOT/'cmp'; IM = OUT/'img'
COLW = {1440: 520, 390: 300}
def conv(key, w):
    src = SH/f'{key}-{w}.jpg'
    if not src.exists(): return None
    dst = IM/f'{key}-{w}.webp'
    if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime:
        im = Image.open(src).convert('RGB'); s = COLW[w]/im.width
        im = im.resize((COLW[w], int(im.height*s)), Image.LANCZOS)
        if im.height > 16000: im = im.crop((0, 0, COLW[w], 16000))
        im.save(dst, 'WEBP', quality=62, method=5)
    return dst.name
C = json.loads((ROOT/'cmp.json').read_text(encoding='utf-8'))
def block(c):
    cols = []
    for key, label in c['cols']:
        cols.append({'label': label, 'd': conv(key, 1440), 'p': conv(key, 390)})
    win = html.escape(c['win']); reasons = ''.join(f'<li>{html.escape(r)}</li>' for r in c['why'])
    fixes = ''.join(f'<li class="{f[0]}"><span>{ {"done":"Done on preview","todo":"Not done"}[f[0]] }</span>{html.escape(f[1])}</li>' for f in c['fix'])
    cj = html.escape(json.dumps(cols))
    return f'''<section class="cmp" id="{c['id']}" data-cols="{cj}">
  <h3>{html.escape(c['title'])}</h3>
  <div class="bar"><div class="tabs" role="group" aria-label="View"><button type="button" data-w="d" aria-pressed="true">Desktop</button><button type="button" data-w="p" aria-pressed="false">Phone</button></div><span class="hint">Scroll inside the box. All columns move together.</span></div>
  <div class="scroll"><div class="cols"></div></div>
  <div class="verdict"><p class="win">{win}</p><ul class="why">{reasons}</ul><ul class="fix">{fixes}</ul></div>
</section>'''
top = C['top']
body = ''.join(f'<h2 id="{g["id"]}">{html.escape(g["title"])}</h2>' + ''.join(block(c) for c in g['items']) for g in C['groups'])
fx = ''.join(f'<li class="{f[0]}"><b>{html.escape(f[1])}</b> <span>{ {"done":"Done on preview","todo":"Not done"}[f[0]] }</span><small>{html.escape(f[2])}</small></li>' for f in top['fixes'])
verdict = ''.join(f'<p>{html.escape(v)}</p>' for v in top['verdict'])
page = (ROOT/'cmp_template.html').read_text(encoding='utf-8').replace('{{VERDICT}}', verdict).replace('{{FIXES}}', fx).replace('{{BODY}}', body).replace('{{PREVIEW}}', top['preview'])
(OUT/'index.html').write_text(page, encoding='utf-8')
print('ok', len(list(IM.glob('*.webp'))), 'images')
