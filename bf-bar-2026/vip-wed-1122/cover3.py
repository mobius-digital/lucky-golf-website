# Nov 23: say it on the pages. Putter pages: a small "Comes with a ... head cover" line under the add button and
# "What's in the box" in the details. Black putters keep the black and gold cover their launch copy promised.
import io, os, re
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-1122')
def rd(p): return io.open(os.path.join(H, p), encoding='utf-8').read()
def wr(p, s): io.open(os.path.join(H, p), 'w', encoding='utf-8', newline='').write(s)
def sub(s, a, b, n=1):
    c = s.count(a)
    assert c == n, (a[:90], c)
    return s.replace(a, b)

# club page: the note under the add button (putters only)
p = 'sections/lg-club-main.liquid'; s = rd(p)
s = sub(s, "      <button class=\"lg-btn\" type=\"submit\" data-atc>{{ atc }} · {{ price }}</button>\n    </form>\n",
    "      <button class=\"lg-btn\" type=\"submit\" data-atc>{{ atc }} · {{ price }}</button>\n    </form>\n"
    "    {%- if product.type == 'Putter' -%}<p class=\"lg-cover-note\"><svg width=\"14\" height=\"14\" viewBox=\"0 0 16 16\" aria-hidden=\"true\"><path d=\"M3 8.5l3 3 7-7\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\"/></svg>"
    "{%- if product.tags contains 'black' -%}Comes with a black and gold head cover{%- else -%}Comes with a Signature head cover{%- endif -%}</p>"
    "<style>.lg-cover-note{display:flex;align-items:center;gap:6px;margin:10px 0 0;font-size:14px;font-weight:600;opacity:.85}</style>{%- endif -%}\n")
wr(p, s)

# what's in the box (gold putters said "No headcover")
for f, kind in (('templates/product.club-blade.json', 'blade'), ('templates/product.club-mallet.json', 'mallet')):
    s = rd(f)
    s = sub(s, '"p_d2_t": "-",', '"p_d2_t": "What\'s in the box",')
    s = sub(s, '"p_d2_b": "One putter on our stock shaft and stock grip. No headcover, so the %s Cover is the one to grab.",' % kind.capitalize(),
               '"p_d2_b": "One putter on our stock shaft and stock grip, plus a Signature %s head cover.",' % kind)
    wr(f, s)

# bag: black putters get the black and gold cover (as promised), gold putters the old Signature White
p = 'layout/theme.liquid'; s = rd(p)
s = sub(s, "putterCover: { blade: [8882491162901, 9670780780821], mallet: [8973333496085, 9670780911893], bladeCover: 39278277066823, malletRH: 50019147546901, malletLH: 50019147579669 },",
           "putterCover: { blade: [8882491162901, 9670780780821], mallet: [8973333496085, 9670780911893], bladeCover: 39278277066823, malletRH: 50019147546901, malletLH: 50019147579669,\n"
           "        black: { '9670780780821': 50402391228693, '9670780911893': 50402390966549 } },")
wr(p, s)
p = 'assets/lucky-site.js'; s = rd(p)
s = sub(s, "      var id = PC.blade.indexOf(l.product_id) > -1 ? PC.bladeCover",
           "      var id = (PC.black && PC.black[l.product_id]) ? PC.black[l.product_id]\n        : PC.blade.indexOf(l.product_id) > -1 ? PC.bladeCover")
s = sub(s, "    [PC.bladeCover, PC.malletRH, PC.malletLH].forEach(function(id){",
           "    [PC.bladeCover, PC.malletRH, PC.malletLH].concat(PC.black ? Object.keys(PC.black).map(function(k){ return PC.black[k]; }) : []).forEach(function(id){")
s = sub(s, "  var isPutter = function(l){ return !!(PCV && !isGift(l) && (PCV.blade.indexOf(l.product_id) > -1 || PCV.mallet.indexOf(l.product_id) > -1)); };\n  var COVER_LINE = LG.putterCoverLine || 'Comes with a Signature head cover';\n",
           "  var isPutter = function(l){ return !!(PCV && !isGift(l) && (PCV.blade.indexOf(l.product_id) > -1 || PCV.mallet.indexOf(l.product_id) > -1)); };\n"
           "  var COVER_LINE = LG.putterCoverLine || 'Comes with a Signature head cover';\n"
           "  var coverLineFor = function(l){ return PCV && PCV.black && PCV.black[l.product_id] ? 'Comes with a black and gold head cover' : COVER_LINE; };\n")
s = sub(s, "        if (isPutter(l)) hud.push(COVER_LINE);", "        if (isPutter(l)) hud.push(coverLineFor(l));")
s = sub(s, "    isPutterCover: isPutterCover, isPutter: isPutter, coverLine: COVER_LINE,", "    isPutterCover: isPutterCover, isPutter: isPutter, coverLine: COVER_LINE, coverLineFor: coverLineFor,")
wr(p, s)
p = 'sections/lg-cart.liquid'; s = rd(p)
s = sub(s, "if (B && B.isPutter && B.isPutter(l)) hud.push(B.coverLine);", "if (B && B.isPutter && B.isPutter(l)) hud.push(B.coverLineFor ? B.coverLineFor(l) : B.coverLine);")
wr(p, s)
print('ok')
