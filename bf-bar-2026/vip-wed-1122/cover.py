# Nov 22 2026 (Cole + Arin): every putter order carries the OLD Signature White head cover as its own $0 line.
# Theme side only: the bag adds one matching cover per putter (_lucky_gift "cover") and takes extras out.
# The $0 comes from the Shopify automatic discount "Free head cover with every putter" (buy a putter, get one of
# these 3 cover variants 100% off). DO NOT PUSH until that discount exists, or covers get charged $29.95.
import io, os
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-1122')
def rd(p): return io.open(os.path.join(H, p), encoding='utf-8').read()
def wr(p, s): io.open(os.path.join(H, p), 'w', encoding='utf-8', newline='').write(s)
def sub(s, a, b, n=1):
    c = s.count(a)
    assert c == n, (a[:90], c)
    return s.replace(a, b)

p = 'layout/theme.liquid'; s = rd(p)
s = sub(s, '      money: {{ shop.money_format | json }},\n',
    '      /* Nov 22: putters ship with the old Signature White cover as a $0 line (lucky-site.js coverJobs) */\n'
    '      putterCover: { blade: [8882491162901, 9670780780821], mallet: [8973333496085, 9670780911893], bladeCover: 39278277066823, malletRH: 50019147546901, malletLH: 50019147579669 },\n'
    '      money: {{ shop.money_format | json }},\n')
wr(p, s)

p = 'assets/lucky-site.js'; s = rd(p)
s = sub(s, "  var syncing = false;\n  function syncGifts(){",
r"""  /* Nov 22 (Cole + Arin at the warehouse): every putter ships with the old Signature White head cover, and the cover has
     to be its own line on the order. One matching cover per putter rides in the bag as _lucky_gift "cover" (blade cover
     for blades, mallet cover by hand for mallets); the "Free head cover with every putter" automatic discount makes it $0. */
  var PC = LG.putterCover || null;
  function coverJobs(jobs){
    if (!PC) return;
    var want = {};
    cart.items.forEach(function(l){
      if (isGift(l)) return;
      var id = PC.blade.indexOf(l.product_id) > -1 ? PC.bladeCover
        : PC.mallet.indexOf(l.product_id) > -1 ? (/left/i.test(l.variant_title || '') ? PC.malletLH : PC.malletRH) : 0;
      if (id) want[id] = (want[id] || 0) + l.quantity;
    });
    var have = {};
    cart.items.forEach(function(l){ if (isGift(l) && l.properties[GIFT] === 'cover') (have[l.variant_id] = have[l.variant_id] || []).push(l); });
    [PC.bladeCover, PC.malletRH, PC.malletLH].forEach(function(id){
      var n = want[id] || 0, lines = have[id] || [], line = lines[0], q = line ? line.quantity : 0;
      lines.slice(1).forEach(function(l){ jobs.push(function(){ return json(R.change + '.js', { id: l.key, quantity: 0 }); }); });
      if (n && !line) jobs.push(function(){ return json(R.add + '.js', { items: [{ id: id, quantity: n, properties: { _lucky_gift: 'cover' } }] }); });
      else if (line && q !== n) jobs.push(function(){ return json(R.change + '.js', { id: line.key, quantity: n }); });
    });
  }
  var syncing = false;
  function syncGifts(){""")
s = sub(s, "l.properties[GIFT] !== 'mail' && l.properties[GIFT] !== 'bf' && !live[",
           "l.properties[GIFT] !== 'mail' && l.properties[GIFT] !== 'bf' && l.properties[GIFT] !== 'cover' && !live[")
s = sub(s, "    mailJobs(jobs);\n    bfJobs(jobs);\n", "    mailJobs(jobs);\n    bfJobs(jobs);\n    coverJobs(jobs);\n")
wr(p, s)
print('ok')
