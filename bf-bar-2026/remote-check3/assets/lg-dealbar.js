/* Black Friday deal bar (Nov 18 2026, option A). Draws every [data-dealbar] mount from the real cart (LuckyBag) and the
   bag add-ons: a one-tap next loft at 1 club, the free wedge picker at 2, towel and divot tool once the wedge is in (round 5, Nov 19). Config: snippets/lg-dealbar.liquid.
   Display only: the money comes off through the existing Shopify discounts. Gear never counts toward the club tiers. */
(function () {
  'use strict';
  var D = window.LG_DEAL; if (!D) return;
  var $ = function (s, r) { return (r || document).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var money = function (c) { c = Math.max(0, Math.round(c)); return '$' + (c % 100 ? (c / 100).toFixed(2) : c / 100); };
  var CLUB_IDS = ((window.LG || {}).mail || {}).clubs || [];
  var LOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>';
  var TICK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12.5l5 5L20 6.5"/></svg>';
  var cart = { items: [], total_price: 0 };

  var isGift = function (l) { return !!(l.properties && l.properties._lucky_gift); };
  var isCover = function (l) { return l.handle === 'free-returns-package-protection'; };
  var isClub = function (pid, type) { return CLUB_IDS.indexOf(pid) > -1 || D.types.indexOf(type) > -1; };
  function clubs(c) { return (c.items || []).reduce(function (n, l) { return n + (!isGift(l) && isClub(l.product_id, l.product_type) ? l.quantity : 0); }, 0); }
  function total(c) { return (c.total_price || 0) - (c.items || []).filter(isCover).reduce(function (a, l) { return a + l.final_line_price; }, 0); }
  function off(n) { return n >= 3 ? D.t3 : n === 2 ? D.t2 : 0; }

  /* ---------- the 3rd wedge: same hand and finish as a wedge in the bag (gold if there's none), a loft they don't have yet */
  var carverP = null;
  function carver() {
    return carverP = carverP || fetch('/products/' + D.carver + '.js').then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; });
  }
  function opts(v) { var o = { hand: /left/i.test(v.title) ? 'L' : 'R', loft: '', grind: '', fin: '' }, m = v.title.match(/(\d{2})°\s*([A-Z])/); if (m) { o.loft = m[1]; o.grind = m[2]; } var f = v.title.match(/\b(Gold|Black)\b/i); if (f) o.fin = f[1]; return o; }

  /* ---------- the band (round 5, Nov 19, Cole): ONE sentence everywhere, the ads' line: "Buy 2 clubs, get a free wedge."
     At 2 clubs the shopper picks a free wedge (= the $100 off 3 clubs) or keeps $50 off. One bar, ONE goal: 2 clubs.
     Shipping is not a step on the bar; it is one quiet line in the bag, read from the store threshold (D.ship).
     Mounts: data-dealbar="top" (data-mode pdp | cart | page) and data-dealbar="mini" (the box under a club's price). */
  var INFO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.01"/></svg>';
  var how = function (cls) { return '<button type="button" class="dbx-how' + (cls ? ' ' + cls : '') + '" data-dbx-how>' + INFO + '<span>Learn more</span></button>'; };
  /* the wedge the shopper picked as their free one (line property), only while 3+ clubs are in the bag */
  function freeLine(c) { if (clubs(c) < 3) return null; return (c.items || []).filter(function (l) { return l.properties && l.properties._free_wedge && l.quantity === 1; })[0] || null; }
  D.freeKey = function (c) { var l = D.stage(c) ? freeLine(c) : null; return l ? l.key : ''; };
  D.freeShow = function (l) { return Math.max(0, l.original_line_price - 9900); };
  /* what the club deal takes off. On an unpublished preview the Black Friday discount isn't live yet, so show what it will be. */
  D.dealOff = function (c) {
    if (!D.stage(c)) return null;
    var n = clubs(c), real = (c.items || []).reduce(function (a, l) { return a + (!isGift(l) && isClub(l.product_id, l.product_type) ? l.original_line_price - l.final_line_price : 0); }, 0);
    var sim = !!D.preview && real !== off(n);
    return { off: sim ? off(n) : real, sim: sim, adj: sim ? real - off(n) : 0, total: sim ? total(c) + real - off(n) : total(c), n: n };
  };
  function headline(n, mode) {
    if (n >= 3) return '<b>Free wedge unlocked ✓</b> ' + money(D.t3) + ' off your clubs.';
    if (n === 2) return '<b>Free wedge unlocked.</b> ' + (mode === 'cart' ? 'Pick yours.' : 'Pick yours in your bag.');
    if (n === 1) return 'Add 1 more club. <b>Get a free wedge.</b>';
    return 'Buy 2 clubs. <b>Get a free wedge.</b>';
  }
  function fill(n) { return n >= 2 ? 100 : n === 1 ? 50 : 0; }
  function shipLine(t, has) {
    var free = has && t >= D.ship;
    return '<p class="dbx-del' + (free ? ' is-free' : '') + '">' + (free ? TICK + '<span><b>Ships free.</b> Out the door in 1 to 2 business days.</span>' : '<span>Ships in 1 to 2 business days. Free over ' + money(D.ship) + '.</span>') + '</p>';
  }
  /* add = { price, club } on a club page (striped = where this club takes them), else null */
  function band(c, add, mode) {
    var n = clubs(c), N = add && add.club ? n + 1 : n, d = D.dealOff(c) || { total: total(c) }, t = d.total, has = (c.items || []).length > 0;
    if (mode === 'cart' && n >= 3) {
      var fl = freeLine(c);
      return '<div class="dbx is-fold"><p class="dbx-t">' + TICK + '<span><b>' + (fl ? 'Free wedge added.' : 'Free wedge unlocked.') + '</b> ' + money(D.t3) + ' off your clubs.</span></p></div>' + shipLine(t, has);
    }
    var f = fill(n), pv = Math.max(f, fill(N));
    var h = '<div class="dbx dbx--' + mode + (mode !== 'cart' ? ' is-wide' : '') + '"><div class="dbx-tx"><p class="dbx-k">Black Friday deal</p>'
      + '<p class="dbx-t">' + headline(n, mode) + '</p>'
      + '<p class="dbx-or">' + (n >= 3 ? 'Ends Monday night.' : 'Or take ' + money(D.t2) + ' off instead.') + ' ' + how() + '</p></div>'
      + '<div class="dbx-bar"><div class="dbx-trk" aria-hidden="true"><em style="width:' + pv + '%"></em><i style="width:' + f + '%"></i><u style="--at:50%"></u>'
      + (n ? '<b class="dbx-pill" style="--at:' + f + '%">' + n + (n === 1 ? ' club' : ' clubs') + '</b>' : '') + '</div>'
      + '<div class="dbx-cps" aria-hidden="true"><span class="dbx-cp' + (n >= 2 ? ' is-on' : N >= 2 ? ' is-pv' : '') + '" style="--at:100%">' + (n >= 2 ? TICK : LOCK) + '<b>Free wedge</b><small>2 clubs</small></span></div></div>';
    if (mode === 'cart' && n === 2 && carverJ) h += wedgeRow(c, t);
    if (mode !== 'cart' && n === 2) h += '<button type="button" class="dbx-open" data-dbx-bag>Pick your free wedge</button>';
    return h + '</div>' + (mode === 'cart' ? shipLine(t, has) : '');
  }
  /* ---------- the free wedge at 2 clubs: Takomo's SELECT cards, then a pick sheet (hand, loft) like theirs */
  var carverJ = null, pickS = null;
  function vOpts(v) { return opts({ title: v.title }); }
  function wedgeRow(c, t) {
    var card = function (fin, tag) {
      return '<button type="button" class="dbx-sel" data-dbx-pick="' + fin + '"><span class="dbx-sel-ph"><img src="' + esc(D.shots[fin.toLowerCase()]) + '" alt="" loading="lazy"></span>'
        + '<span class="dbx-sel-tx"><b>Carver 02 ' + fin + '</b><small>' + tag + '</small></span><span class="dbx-sel-go">Select</span></button>';
    };
    var with3 = t + 9900 - (D.t3 - D.t2);
    return '<div class="dbx-pickrow"><div class="dbx-sels">' + card('Gold', 'Free') + card('Black', '+$20') + '</div>'
      + '<p class="dbx-keep">With your free wedge: <b>3 clubs for ' + money(with3) + '</b>' + (t < D.ship && with3 >= D.ship ? ', shipped free' : '') + '.<br>No wedge? You keep <b>' + money(D.t2) + ' off</b>: 2 clubs for ' + money(t) + '.</p></div>';
  }
  function sheetHTML() {
    var S = pickS, vs = carverJ.variants.map(function (v) { return { v: v, o: vOpts(v) }; }).filter(function (x) { return x.o.fin.toLowerCase() === S.fin.toLowerCase(); });
    var hands = ['R', 'L'], lofts = vs.filter(function (x) { return x.o.hand === S.hand; });
    var chosen = lofts.filter(function (x) { return x.o.loft + x.o.grind === S.loft && x.v.available; })[0];
    var price = (vs[0] && vs[0].v.price) || 9900, extra = price - 9900;
    return '<div class="dbx-sheet-in" role="dialog" aria-modal="true" aria-labelledby="dbx-sheet-h"><div class="dbx-sheet-hd"><b id="dbx-sheet-h">' + (S.swap ? 'Change your free wedge' : 'Pick your free wedge') + '</b><button type="button" class="dbx-x" data-dbx-close aria-label="Close">&times;</button></div>'
      + '<div class="dbx-sheet-ph"><img src="' + esc(D.shots[S.fin.toLowerCase()]) + '" alt="Carver 02 ' + esc(S.fin) + '"><i>Free with 2 clubs</i></div>'
      + '<div class="dbx-sheet-bd"><p class="dbx-sheet-t">Carver 02 ' + esc(S.fin) + '</p>'
      + '<p class="dbx-sheet-pr">' + (extra > 0 ? '<b>+' + money(extra) + '</b> <s>' + money(price) + '</s> with any 2 clubs' : '<b>Free</b> <s>' + money(price) + '</s> with any 2 clubs') + '</p>'
      + '<p class="dbx-lab">Finish</p><div class="dbx-chips">' + ['Gold', 'Black'].map(function (f) { return '<button type="button" data-dbx-fin="' + f + '" aria-pressed="' + (f === S.fin) + '">' + f + (f === 'Black' ? ' +$20' : '') + '</button>'; }).join('') + '</div>'
      + '<p class="dbx-lab">Hand</p><div class="dbx-chips">' + hands.map(function (h) { return '<button type="button" data-dbx-hand="' + h + '" aria-pressed="' + (h === S.hand) + '">' + (h === 'R' ? 'Right' : 'Left') + '</button>'; }).join('') + '</div>'
      + '<p class="dbx-lab">Loft &amp; grind</p><div class="dbx-chips is-lofts">' + lofts.map(function (x) { var k = x.o.loft + x.o.grind; return '<button type="button" data-dbx-loft="' + k + '" aria-pressed="' + (k === S.loft) + '"' + (x.v.available ? '' : ' disabled') + '>' + x.o.loft + '° ' + x.o.grind + '</button>'; }).join('') + '</div>'
      + '<button type="button" class="dbx-add" ' + (chosen ? 'data-dbx-add="' + chosen.v.id + '"' : 'disabled') + '>' + (chosen ? (S.swap ? 'Swap my free wedge' : 'Add free wedge') : 'Pick a loft') + '</button>'
      + '<p class="dbx-note">K grind: all-rounder. S grind: opens the face. One free wedge per order.</p></div></div>';
  }
  function openSheet(fin, swap) {
    var host = $('#cd .cd-panel'); if (!host || !carverJ) return;
    var hand = 'R'; try { if (localStorage.getItem('lg_hand') === 'L') hand = 'L'; } catch (e) {}
    (cart.items || []).some(function (l) { if (l.product_id === carverJ.id) { hand = /left/i.test(l.variant_title || '') ? 'L' : 'R'; return true; } return false; });
    pickS = { fin: fin, hand: hand, loft: '', swap: swap || '' };
    var sh = $('.dbx-sheet', host); if (!sh) { sh = document.createElement('div'); sh.className = 'dbx-sheet'; host.appendChild(sh); }
    sh.innerHTML = sheetHTML(); sh.hidden = false; var x = $('.dbx-x', sh); if (x) x.focus({ preventScroll: true });
  }
  function closeSheet() { var sh = $('.dbx-sheet'); if (sh) sh.hidden = true; pickS = null; }
  function redrawSheet() { var sh = $('.dbx-sheet'); if (sh && pickS) sh.innerHTML = sheetHTML(); }
  document.addEventListener('click', function (e) {
    var b;
    if ((b = e.target.closest('[data-dbx-pick]'))) { openSheet(b.getAttribute('data-dbx-pick')); return; }
    if ((b = e.target.closest('[data-dbx-swap]'))) { var k = b.getAttribute('data-dbx-swap'), fin = /black/i.test(b.getAttribute('data-fin') || '') ? 'Black' : 'Gold'; (carverJ ? Promise.resolve(carverJ) : carver()).then(function (p) { if (p) { carverJ = p; openSheet(fin, k); } }); return; }
    if ((b = e.target.closest('[data-dbx-bag]'))) { if (window.LuckyBag) LuckyBag.open(); return; }
    if ((b = e.target.closest('[data-dbx-how]'))) { e.preventDefault(); openHow(); return; }
    if (e.target.closest('[data-dbx-howx]') || (e.target.classList && e.target.classList.contains('dbx-howp'))) { closeHow(); return; }
    if (!pickS) return;
    if (e.target.closest('[data-dbx-close]') || e.target.classList.contains('dbx-sheet')) { closeSheet(); return; }
    if ((b = e.target.closest('[data-dbx-fin]'))) { pickS.fin = b.getAttribute('data-dbx-fin'); pickS.loft = ''; redrawSheet(); return; }
    if ((b = e.target.closest('[data-dbx-hand]'))) { pickS.hand = b.getAttribute('data-dbx-hand'); pickS.loft = ''; try { localStorage.setItem('lg_hand', pickS.hand); } catch (x) {} redrawSheet(); return; }
    if ((b = e.target.closest('[data-dbx-loft]'))) { pickS.loft = b.getAttribute('data-dbx-loft'); redrawSheet(); return; }
    if ((b = e.target.closest('[data-dbx-add]'))) {
      b.setAttribute('aria-busy', 'true'); b.textContent = 'Adding';
      var item = [{ id: +b.getAttribute('data-dbx-add'), quantity: 1, properties: { _free_wedge: '1' } }], swap = pickS.swap;
      (swap ? LuckyBag.change(swap, 0) : Promise.resolve()).then(function () { return LuckyBag.add(item, { open: true }); }).then(closeSheet, function () { b.removeAttribute('aria-busy'); b.textContent = 'Try again'; });
    }
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { if (pickS) closeSheet(); closeHow(); } });
  /* ---------- "Learn more": a short How it works panel, so nobody leaves the club page to understand the deal */
  var howBack = null;
  function openHow() {
    var p = $('.dbx-howp'); howBack = document.activeElement;
    if (!p) {
      p = document.createElement('div'); p.className = 'dbx-howp';
      p.innerHTML = '<div class="dbx-howp-in" role="dialog" aria-modal="true" aria-labelledby="dbx-how-h"><button type="button" class="dbx-x" data-dbx-howx aria-label="Close">&times;</button>'
        + '<p class="dbx-k">Black Friday deal</p><h2 id="dbx-how-h">Buy 2 clubs.<br><b>Get a free wedge.</b></h2>'
        + '<ol><li><b>1</b><span><strong>Add any 2 clubs</strong>Wedges, putters, the Stryker. Any mix.</span></li>'
        + '<li><b>2</b><span><strong>Pick your free wedge</strong>It shows up in your bag. Gold Carver 02, any loft. Black is +$20.</span></li>'
        + '<li><b>3</b><span><strong>Or keep ' + money(D.t2) + ' off</strong>Don\'t need a third club? Skip the wedge and take ' + money(D.t2) + ' off your 2.</span></li></ol>'
        + '<div class="dbx-howp-eg"><span><small>3 gold Carvers</small><b>' + money(3 * 9900 - D.t3) + '</b><s>' + money(3 * 9900) + '</s></span><span><small>2 gold Carvers</small><b>' + money(2 * 9900 - D.t2) + '</b><s>' + money(2 * 9900) + '</s></span></div>'
        + '<p class="dbx-howp-fine">It comes off in your bag. No code. The free wedge is ' + money(D.t3) + ' off any 3 clubs. Free shipping over ' + money(D.ship) + '. Ends Monday, Nov 30.</p>'
        + (/\/pages\/black-friday/.test(location.pathname) ? '<button type="button" class="dbx-add" data-dbx-howx>Shop the clubs</button>' : '<a class="dbx-add" href="/pages/black-friday">See the Black Friday page</a>') + '</div>';
      document.body.appendChild(p);
    }
    p.hidden = false; var x = $('.dbx-x', p); if (x) x.focus({ preventScroll: true });
  }
  function closeHow() { var p = $('.dbx-howp'); if (p && !p.hidden) { p.hidden = true; if (howBack && howBack.focus) howBack.focus({ preventScroll: true }); } }
  function mini(c, add) {
    var n = clubs(c), wedge = add && add.wedge;
    var t = n >= 3 ? 'Free wedge unlocked ✓'
      : n === 2 ? (wedge ? 'Add this as your free wedge' : 'Add this club: ' + money(D.t3) + ' off your 3')
      : n === 1 ? 'Add this club to unlock your free wedge'
      : 'Buy 2 clubs, get a free wedge';
    return '<div class="dbx-mini"><b>' + t + '</b><small>Black Friday. Or take ' + money(D.t2) + ' off 2 clubs instead. ' + how('is-inline') + '</small></div>';
  }
  function pdpAdd(el) {
    var form = $('[data-club-form]'), vid = form && +($('[data-vid]', form) || {}).value, prices = {};
    try { prices = JSON.parse(el.getAttribute('data-prices') || '{}'); } catch (e) {}
    var price = prices[vid] || +el.getAttribute('data-price') || 0;
    return { price: price, type: el.getAttribute('data-type'), club: isClub(+el.getAttribute('data-pid'), el.getAttribute('data-type')), wedge: /wedge/i.test(el.getAttribute('data-type') || '') };
  }
  function paintBars() {
    var on = D.mark(cart);
    if (!on) return;
    var pd = $('[data-dealbar][data-pid]'), add = pd ? pdpAdd(pd) : null;
    $$('[data-dealbar]').forEach(function (el) {
      var kind = el.getAttribute('data-dealbar'), mode = el.getAttribute('data-mode') || 'page';
      if ((mode === 'pdp' || kind === 'mini') && !(add && add.club)) { el.hidden = true; return; }
      var html = kind === 'mini' ? mini(cart, add) : band(cart, mode === 'pdp' ? add : null, mode);
      if (el._h !== html) { el.innerHTML = html; el._h = html; }
      el.hidden = false;
    });
  }

  /* ---------- bag add-ons */
  var pick = {};
  function gearPrice(g) { return D.gearSale() ? Math.round(g.price * (100 - D.gearOff) / 100) : g.price; }
  function nextLofts(c, p) {
    if (!p) return [];
    var wl = (c.items || []).filter(function (l) { return !isGift(l) && l.product_id === p.id; }), have = {}, hand = 'R', fin = 'gold';
    try { if (localStorage.getItem('lg_hand') === 'L') hand = 'L'; } catch (e) {}
    wl.forEach(function (l, i) { var o = opts({ title: l.variant_title || '' }); have[o.loft] = 1; if (i === 0) { hand = o.hand; if (o.fin) fin = o.fin.toLowerCase(); } });
    var pref = have['56'] ? ['52', '60', '50', '58', '54'] : have['52'] ? ['56', '60', '58', '50', '54'] : have['60'] ? ['56', '52', '54', '50', '58'] : ['56', '52', '60', '50', '58', '54'];
    var vs = p.variants.filter(function (v) { var o = opts(v); return v.available && o.hand === hand && o.grind === 'K' && o.fin.toLowerCase() === fin && !have[o.loft] && pref.indexOf(o.loft) > -1; });
    vs.sort(function (a, b) { return pref.indexOf(opts(a).loft) - pref.indexOf(opts(b).loft); });
    return vs.slice(0, 2).map(function (v) { var o = opts(v); return { id: v.id, price: v.price, loft: o.loft + '° ' + o.grind, spec: o.fin + ' · ' + (o.hand === 'L' ? 'Left' : 'Right') + ' hand', img: D.shots[fin] || D.shots.gold }; });
  }
  function ups() {
    var host = $('#cd-deal-ups'); if (!host) return;
    if (!D.mark(cart) || !(cart.items || []).length) { host.innerHTML = ''; return; }
    var n = clubs(cart), rows = [], hd = '';
    if (n === 1) {
      nextLofts(cart, carverJ).forEach(function (w, i) {
        rows.push('<div class="dbu is-3rd"><img class="is-club" src="' + esc(w.img) + '" alt="" loading="lazy"><span class="dbu-bd"><b>Add the ' + esc(w.loft) + '</b><span>Carver 02 · ' + esc(w.spec) + '</span>'
          + (i === 0 ? '<span class="dbu-tag">Unlocks your free wedge</span>' : '') + '</span><button type="button" class="dbu-add" data-dbu="' + w.id + '" aria-label="Add the ' + esc(w.loft) + ' Carver">Add ' + money(w.price) + '</button></div>');
      });
      hd = '1 club from a free wedge';
    } else if (n !== 2) {
      var inBag = {}; (cart.items || []).forEach(function (l) { inBag[l.product_id] = 1; });
      ['towel', 'divot'].forEach(function (kind) {
        var all = D.gear.filter(function (g) { return g.kind === kind && g.ok; });
        if (!all.length || all.some(function (g) { return inBag[g.pid]; })) return;
        var g = all.filter(function (x) { return x.id === pick[kind]; })[0] || all[0], pr = gearPrice(g);
        rows.push('<div class="dbu"><img src="' + esc(g.img) + '" alt="" loading="lazy"><span class="dbu-bd"><b>' + esc(g.name) + '</b>'
          + '<span class="dbu-pr">' + money(pr) + (pr < g.price ? '<s>' + money(g.price) + '</s>' : '') + '</span>'
          + (all.length > 1 ? '<span class="dbu-sw">' + all.map(function (x) { return '<button type="button" data-dbu-sw="' + kind + '" data-id="' + x.id + '" aria-pressed="' + (x.id === g.id) + '" aria-label="' + esc(x.colour) + '" style="background-image:url(' + esc(x.img) + ')"></button>'; }).join('') + '</span>' : '')
          + '</span><button type="button" class="dbu-add" data-dbu="' + g.id + '" aria-label="Add ' + esc(g.name) + '">Add</button></div>');
      });
      hd = D.gearSale() ? 'Finish the bag · ' + D.gearOff + '% off this weekend' : 'Finish the bag';
    }
    host.innerHTML = rows.length ? '<p class="dbu-hd">' + hd + '</p>' + rows.join('') : '';
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-dbu-sw]');
    if (b) { pick[b.getAttribute('data-dbu-sw')] = +b.getAttribute('data-id'); ups(); return; }
    b = e.target.closest('[data-dbu]'); if (!b || !window.LuckyBag) return;
    var was = b.textContent; b.setAttribute('aria-busy', 'true'); b.textContent = 'Adding';
    LuckyBag.add([{ id: +b.getAttribute('data-dbu'), quantity: 1 }], { open: true }).catch(function () {}).then(function () { b.removeAttribute('aria-busy'); b.textContent = was; });
  });

  /* ---------- wiring: repaint on every cart change; product pages also on option taps */
  function all() {
    paintBars(); ups();
    if ((clubs(cart) === 2 || clubs(cart) === 1) && D.stage(cart) && !carverJ) carver().then(function (p) { if (p) { carverJ = p; paintBars(); ups(); } });
    if (clubs(cart) !== 2 && !(pickS && pickS.swap)) closeSheet();
  }
  function start() {
    if (!window.LuckyBag) return setTimeout(start, 80);
    LuckyBag.onChange(function (c) { cart = c || cart; all(); });
    var buy = $('[data-club-form]');
    if (buy) { var box = buy.parentNode; box.addEventListener('click', function () { setTimeout(paintBars, 30); }); box.addEventListener('change', function () { setTimeout(paintBars, 30); }); }
    setInterval(function () { var was = document.documentElement.getAttribute('data-deal'); D.mark(cart); if (was !== document.documentElement.getAttribute('data-deal')) all(); }, 30000);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
