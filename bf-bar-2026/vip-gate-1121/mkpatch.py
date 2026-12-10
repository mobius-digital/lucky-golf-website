# Builds patch.js: per file, (old, new) chunks + an FNV hash of the expected result, applied in the admin page.
import io, os, json, difflib
H = os.path.dirname(os.path.abspath(__file__)); L = os.path.join(H, '..', 'live-2026-11-21-audit')
FILES = ['assets/lg-bfcm.js', 'snippets/lg-dealbar.liquid', 'sections/lg-early-access.liquid',
         'templates/page.black-friday.json', 'templates/page.early-access.json', 'sections/lg-bfcm.liquid']
def fnv(s):
    h = 0x811c9dc5
    b = s.encode('utf-16-le')
    for i in range(0, len(b), 2):
        h ^= b[i] | (b[i+1] << 8); h = (h * 0x01000193) & 0xffffffff
    return h
out = []
for f in FILES:
    a = io.open(os.path.join(L, f), encoding='utf-8', newline='').read()
    b = io.open(os.path.join(H, f), encoding='utf-8', newline='').read()
    A = a.splitlines(True); B = b.splitlines(True)
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    pairs = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal': continue
        k = 1
        while True:
            c1, c2 = max(0, i1 - k), min(len(A), i2 + k)
            old = ''.join(A[c1:c2]); new = ''.join(A[c1:i1] + B[j1:j2] + A[i2:c2])
            if a.count(old) == 1: break
            k += 1
        pairs.append([old, new])
    out.append({'f': f, 'pairs': pairs, 'hash': fnv(b), 'len': len(b)})
js = 'window.PATCH = ' + json.dumps(out) + ';'
io.open(os.path.join(H, 'patch.js'), 'w', encoding='utf-8').write(js)
print(len(js), [(o['f'], len(o['pairs'])) for o in out])
