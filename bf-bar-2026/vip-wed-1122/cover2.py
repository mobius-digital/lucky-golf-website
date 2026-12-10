# Nov 23 (Cole): the putter cover should read like part of the putter, not a gaudy extra row.
# Bag + cart page: the $0 cover line (_lucky_gift "cover") is hidden; the putter shows "Comes with a Signature head cover".
# The cover stays its own $0 line on the order for the warehouse (Ceries). Bag count and savings ignore it.
import io, os
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-1122')
def rd(p): return io.open(os.path.join(H, p), encoding='utf-8').read()
def wr(p, s): io.open(os.path.join(H, p), 'w', encoding='utf-8', newline='').write(s)
def sub(s, a, b, n=1):
    c = s.count(a)
    assert c == n, (a[:90], c)
    return s.replace(a, b)

p = 'assets/lucky-site.js'; s = rd(p)
# helpers next to isGift
s = sub(s, "  var isGift = function(l){ return !!(l.properties && l.properties[GIFT]); };\n",
    "  var isGift = function(l){ return !!(l.properties && l.properties[GIFT]); };\n"
    "  /* Nov 23: the free putter cover rides as its own $0 line for the warehouse but is shown as part of the putter */\n"
    "  var PCV = LG.putterCover || null;\n"
    "  var isPutterCover = function(l){ return isGift(l) && l.properties[GIFT] === 'cover'; };\n"
    "  var isPutter = function(l){ return !!(PCV && !isGift(l) && (PCV.blade.indexOf(l.product_id) > -1 || PCV.mallet.indexOf(l.product_id) > -1)); };\n"
    "  var COVER_LINE = LG.putterCoverLine || 'Comes with a Signature head cover';\n")
s = sub(s, "  function goods(){ return cart.items.filter(function(l){ return !isCover(l); }); }",
           "  function goods(){ return cart.items.filter(function(l){ return !isCover(l) && !isPutterCover(l); }); }")
s = sub(s, "    var s = (c.items || []).reduce(function(a, l){ return a + Math.max(0, was(l) - l.final_line_price); }, 0);",
           "    var s = (c.items || []).filter(function(l){ return !isPutterCover(l); }).reduce(function(a, l){ return a + Math.max(0, was(l) - l.final_line_price); }, 0);")
s = sub(s, "return (l.line_level_discount_allocations || []).map(function(a){ var t = a.discount_application && a.discount_application.title; return nm[t] || t; }).filter(Boolean); }",
           "return (l.line_level_discount_allocations || []).filter(function(a){ return a.amount > 0; }).map(function(a){ var t = a.discount_application && a.discount_application.title; return nm[t] || t; }).filter(function(t){ return t && t !== 'Free head cover with every putter'; }); }")
# drawer lines
s = sub(s, "        if (isCover(l)) return '<div class=\"cd-line cd-cover\">",
           "        if (isPutterCover(l)) return '';\n        if (isCover(l)) return '<div class=\"cd-line cd-cover\">")
s = sub(s, "        var hud = opts.concat(props); if (window.LG_PRE && LG_PRE.handles.indexOf(l.handle) > -1 && hud.indexOf(LG_PRE.line) < 0) hud.push(LG_PRE.line);\n        if (isGift(l)) return '<div class=\"cd-line is-gift\">",
           "        var hud = opts.concat(props); if (window.LG_PRE && LG_PRE.handles.indexOf(l.handle) > -1 && hud.indexOf(LG_PRE.line) < 0) hud.push(LG_PRE.line);\n        if (isPutter(l)) hud.push(COVER_LINE);\n        if (isGift(l)) return '<div class=\"cd-line is-gift\">")
# export for the cart page
s = sub(s, "  var Bag = window.LuckyBag = {\n", "  var Bag = window.LuckyBag = {\n    isPutterCover: isPutterCover, isPutter: isPutter, coverLine: COVER_LINE,\n")
wr(p, s)

p = 'sections/lg-cart.liquid'; s = rd(p)
s = sub(s, "    var lines = c.items || [], goods = lines.filter(function(l){ return l.handle !== COVER; });",
           "    var pcv = function(l){ return !!(B && B.isPutterCover && B.isPutterCover(l)); };\n"
           "    var lines = (c.items || []).filter(function(l){ return !pcv(l); }), goods = lines.filter(function(l){ return l.handle !== COVER; });")
s = sub(s, "      var hud = opts.concat(props); if (window.LG_PRE && LG_PRE.handles.indexOf(l.handle) > -1 && hud.indexOf(LG_PRE.line) < 0) hud.push(LG_PRE.line);\n      if (l.properties && l.properties._lucky_gift)",
           "      var hud = opts.concat(props); if (window.LG_PRE && LG_PRE.handles.indexOf(l.handle) > -1 && hud.indexOf(LG_PRE.line) < 0) hud.push(LG_PRE.line);\n      if (B && B.isPutter && B.isPutter(l)) hud.push(B.coverLine);\n      if (l.properties && l.properties._lucky_gift)")
wr(p, s)
print('ok')
