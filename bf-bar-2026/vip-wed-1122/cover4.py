# Nov 23: Black Friday page says putters come with a head cover (club cards + the Putters tile),
# and the accessories card no longer jokes that your putter is naked.
import io, os
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-1122')
def rd(p): return io.open(os.path.join(H, p), encoding='utf-8').read()
def wr(p, s): io.open(os.path.join(H, p), 'w', encoding='utf-8', newline='').write(s)
def sub(s, a, b, n=1):
    c = s.count(a)
    assert c == n, (a[:90], c)
    return s.replace(a, b)

p = 'assets/lg-bf3.js'; s = rd(p)
s = sub(s, "      + (big && c.desc ? '<p class=\"b3-desc\">'",
           "      + (k.key === 'mallet' || k.key === 'blade' ? '<p class=\"b3-incl\" style=\"margin:4px 0 0;font-size:13px;font-weight:600;opacity:.8\">Comes with a Signature head cover</p>' : '')\n"
           "      + (big && c.desc ? '<p class=\"b3-desc\">'")
wr(p, s)

p = 'snippets/lg-bf3.liquid'; s = rd(p)
s = sub(s, "<span><b>Putters</b><i><em>", "<span><b>Putters</b><small style=\"display:block;font-size:12px;opacity:.8\">Head cover included</small><i><em>")
wr(p, s)

p = 'templates/page.black-friday.json'; s = rd(p)
s = sub(s, '"line": "Your putter\'s been naked long enough.",', '"line": "Fresh colours for your putter and driver.",')
wr(p, s)
print('ok')
