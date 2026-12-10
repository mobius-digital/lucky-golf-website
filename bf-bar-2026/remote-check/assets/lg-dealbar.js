/* Black Friday deal bar (Nov 18 2026, option A). Draws every [data-dealbar] mount from the real cart (LuckyBag) and the
   bag add-ons: a one-tap 3rd wedge at 2 clubs, towel and divot tool toward free shipping. Config: snippets/lg-dealbar.liquid.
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
  function thirdWedge(c, p) {
    if (!p) return null;
    var wl = (c.items || []).filter(function (l) { return !isGift(l) && l.product_id === p.id; });
    var have = {}, hand = 'R';
    try { if (localStorage.getItem('lg_hand') === 'L') hand = 'L'; } catch (e) {}
    wl.forEach(function (l, i) { var o = opts({ title: l.variant_title || '' }); have[o.loft] = 1; if (i === 0) hand = o.hand; });
    var pref = ['60', '56', '52', '58', '54', '50'];
    var vs = p.variants.filter(function (v) { var o = opts(v); return v.available && o.hand === hand && o.grind === 'K' && /gold/i.test(o.fin); });
    vs.sort(function (a, b) { var A = opts(a).loft, B = opts(b).loft; return (have[A] ? 9 : pref.indexOf(A)) - (have[B] ? 9 : pref.indexOf(B)); });
    var v = vs[0]; if (!v) return null;
    var o = opts(v);
    return { id: v.id, price: v.price, name: p.title.replace(/^Lucky Golf\s+/i, ''), spec: o.loft + '° ' + o.grind + ' · ' + o.fin + ' · ' + (o.hand === 'L' ? 'Left' : 'Right'),
      img: ((window.LG || {}).vcutouts || {})[v.id] || ((window.LG || {}).cutouts || {})[p.handle] || (v.featured_image && v.featured_image.src) || p.featured_image || '', url: '/products/' + p.handle + '?variant=' + v.id };
  }
  var third = null;

  /* ---------- the band (round 4, Nov 18 night, Cole): ONE deal language everywhere, "free wedge with 3 clubs ($100 off)".
     One bar, three checkpoints in order: ships free ($145), $50 off (2 clubs), free wedge (3 clubs). Gold glow behind.
     Mounts: data-dealbar="top" (data-mode pdp | cart | page) and data-dealbar="mini" (the box under a club's price). */
  function headline(n) {
    if (n >= 3) return '<b>Free wedge ✓</b> ' + money(D.t3) + ' off your 3 clubs.';
    if (n === 2) return '<b>' + money(D.t2) + ' off ✓</b> Add a 3rd club: free wedge.';
    if (n === 1) return 'Add a 2nd club: <b>' + money(D.t2) + ' off.</b>';
    return '<b>Free wedge</b> with 3 clubs <span class="dbx-paren">(' + money(D.t3) + ' off)</span>';
  }
  function cp(at, on, pv, big, small) {
    return '<span class="dbx-cp' + (on ? ' is-on' : pv ? ' is-pv' : '') + '" style="--at:' + at + '%">' + (on ? TICK : LOCK) + '<b>' + big + '</b><small>' + small + '</small></span>';
  }
  /* where the fill sits: free shipping is step 1 (by dollars), then clubs */
  function fill(n, t) { return n >= 3 ? 100 : n === 2 ? 66.667 : Math.min(1, t / D.ship) * 33.333 + (n === 1 && t >= D.ship ? 0 : 0); }
  /* add = { price, club } on a club page (striped = where this club takes them), else null */
  function band(c, add, mode) {
    var n = clubs(c), t = total(c), N = add && add.club ? n + 1 : n, T = add ? t + add.price - (off(N) - off(n)) : t;
    if (mode === 'cart' && n >= 3) {
      return '<div class="dbx is-fold"><p class="dbx-t">' + TICK + '<span><b>Your free wedge ✓</b> ' + money(D.t3) + ' off your 3 clubs. Ships free.</span></p></div>';
    }
    var f = fill(n, t), pv = Math.max(f, fill(N, T)), shipOn = n >= 2 || t >= D.ship;
    var shipSub = shipOn ? 'Unlocked' : (c.items || []).length ? money(D.ship - t) + ' to go' : 'Over ' + money(D.ship);
    var h = '<div class="dbx dbx--' + mode + (mode !== 'cart' ? ' is-wide' : '') + '"><div class="dbx-tx"><p class="dbx-k">Black Friday deal</p>'
      + '<p class="dbx-t">' + headline(n) + '</p></div>'
      + '<div class="dbx-bar" aria-hidden="true"><div class="dbx-trk"><em style="width:' + pv.toFixed(1) + '%"></em><i style="width:' + f.toFixed(1) + '%"></i><u style="--at:33.333%"></u><u style="--at:66.667%"></u>'
      + '<b class="dbx-pill' + (f < 18 ? ' is-start' : '') + '" style="--at:' + f.toFixed(1) + '%">' + (n ? n + (n === 1 ? ' club' : ' clubs') : money(t)) + '</b></div>'
      + '<div class="dbx-cps">' + cp(33.333, shipOn, fill(N, T) >= 33.3, 'Ships free', shipSub) + cp(66.667, n >= 2, N >= 2, money(D.t2) + ' off', '2 clubs') + cp(100, n >= 3, N >= 3, 'Free wedge', '3 clubs') + '</div></div>';
    if (mode === 'cart' && n === 2 && carverJ) h += wedgeRow();
    return h + '</div>';
  }
  /* ---------- the free wedge at 2 clubs: Takomo's SELECT cards, then a pick sheet (hand, loft) like theirs */
  var carverJ = null, pickS = null;
  function vOpts(v) { return opts({ title: v.title }); }
  function wedgeRow() {
    var card = function (fin, tag) {
      return '<button type="button" class="dbx-sel" data-dbx-pick="' + fin + '"><span class="dbx-sel-ph"><img src="' + esc(D.shots[fin.toLowerCase()]) + '" alt="" loading="lazy"></span>'
        + '<span class="dbx-sel-tx"><b>Carver 02 ' + fin + '</b><small>' + tag + '</small></span><span class="dbx-sel-go">Select</span></button>';
    };
    return '<div class="dbx-pickrow"><p class="dbx-pick-h">Pick your free wedge <span>(' + money(D.t3) + ' off at 3 clubs)</span></p>'
      + '<div class="dbx-sels">' + card('Gold', 'Free') + card('Black', '+$20') + '</div></div>';
  }
  function sheetHTML() {
    var S = pickS, vs = carverJ.variants.map(function (v) { return { v: v, o: vOpts(v) }; }).filter(function (x) { return x.o.fin.toLowerCase() === S.fin.toLowerCase(); });
    var hands = ['R', 'L'], lofts = vs.filter(function (x) { return x.o.hand === S.hand; });
    var chosen = lofts.filter(function (x) { return x.o.loft + x.o.grind === S.loft && x.v.available; })[0];
    var price = (vs[0] && vs[0].v.price) || 9900, extra = price - 9900;
    return '<div class="dbx-sheet-in" role="dialog" aria-modal="true" aria-labelledby="dbx-sheet-h"><div class="dbx-sheet-hd"><b id="dbx-sheet-h">Pick your free wedge</b><button type="button" class="dbx-x" data-dbx-close aria-label="Close">&times;</button></div>'
      + '<div class="dbx-sheet-ph"><img src="' + esc(D.shots[S.fin.toLowerCase()]) + '" alt="Carver 02 ' + esc(S.fin) + '"><i>Free with 3 clubs</i></div>'
      + '<div class="dbx-sheet-bd"><p class="dbx-sheet-t">Carver 02 ' + esc(S.fin) + '</p>'
      + '<p class="dbx-sheet-pr">' + (extra > 0 ? '<b>+' + money(extra) + '</b> <s>' + money(price) + '</s> with ' + money(D.t3) + ' off' : '<b>Free</b> <s>' + money(price) + '</s> ' + money(D.t3) + ' off at 3 clubs') + '</p>'
      + '<p class="dbx-lab">Finish</p><div class="dbx-chips">' + ['Gold', 'Black'].map(function (f) { return '<button type="button" data-dbx-fin="' + f + '" aria-pressed="' + (f === S.fin) + '">' + f + (f === 'Black' ? ' +$20' : '') + '</button>'; }).join('') + '</div>'
      + '<p class="dbx-lab">Hand</p><div class="dbx-chips">' + hands.map(function (h) { return '<button type="button" data-dbx-hand="' + h + '" aria-pressed="' + (h === S.hand) + '">' + (h === 'R' ? 'Right' : 'Left') + '</button>'; }).join('') + '</div>'
      + '<p class="dbx-lab">Loft &amp; grind</p><div class="dbx-chips is-lofts">' + lofts.map(function (x) { var k = x.o.loft + x.o.grind; return '<button type="button" data-dbx-loft="' + k + '" aria-pressed="' + (k === S.loft) + '"' + (x.v.available ? '' : ' disabled') + '>' + x.o.loft + '° ' + x.o.grind + '</button>'; }).join('') + '</div>'
      + '<button type="button" class="dbx-add" ' + (chosen ? 'data-dbx-add="' + chosen.v.id + '"' : 'disabled') + '>' + (chosen ? 'Add free wedge' : 'Pick a loft') + '</button>'
      + '<p class="dbx-note">K grind: all-rounder. S grind: opens the face. One free wedge per order.</p></div></div>';
  }
  function openSheet(fin) {
    var host = $('#cd .cd-panel'); if (!host || !carverJ) return;
    var hand = 'R'; try { if (localStorage.getItem('lg_hand') === 'L') hand = 'L'; } catch (e) {}
    (cart.items || []).some(function (l) { if (l.product_id === carverJ.id) { hand = /left/i.test(l.variant_title || '') ? 'L' : 'R'; return true; } return false; });
    pickS = { fin: fin, hand: hand, loft: '' };
    var sh = $('.dbx-sheet', host); if (!sh) { sh = document.createElement('div'); sh.className = 'dbx-sheet'; host.appendChild(sh); }
    sh.innerHTML = sheetHTML(); sh.hidden = false; var x = $('.dbx-x', sh); if (x) x.focus({ preventScroll: true });
  }
  function closeSheet() { var sh = $('.dbx-sheet'); if (sh) sh.hidden = true; pickS = null; }
  function redrawSheet() { var sh = $('.dbx-sheet'); if (sh && pickS) sh.innerHTML = sheetHTML(); }
  document.addEventListener('click', function (e) {
    var b;
    if ((b = e.target.closest('[data-dbx-pick]'))) { openSheet(b.getAttribute('data-dbx-pick')); return; }
    if (!pickS) return;
    if (e.target.closest('[data-dbx-close]') || e.target.classList.contains('dbx-sheet')) { closeSheet(); return; }
    if ((b = e.target.closest('[data-dbx-fin]'))) { pickS.fin = b.getAttribute('data-dbx-fin'); pickS.loft = ''; redrawSheet(); return; }
    if ((b = e.target.closest('[data-dbx-hand]'))) { pickS.hand = b.getAttribute('data-dbx-hand'); pickS.loft = ''; try { localStorage.setItem('lg_hand', pickS.hand); } catch (x) {} redrawSheet(); return; }
    if ((b = e.target.closest('[data-dbx-loft]'))) { pickS.loft = b.getAttribute('data-dbx-loft'); redrawSheet(); return; }
    if ((b = e.target.closest('[data-dbx-add]'))) {
      b.setAttribute('aria-busy', 'true'); b.textContent = 'Adding';
      LuckyBag.add([{ id: +b.getAttribute('data-dbx-add'), quantity: 1 }], { open: true }).then(closeSheet, function () { b.removeAttribute('aria-busy'); b.textContent = 'Try again'; });
    }
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && pickS) closeSheet(); });
  function mini(c, add) {
    var n = clubs(c);
    var t = n >= 3 ? 'Your free wedge is unlocked'
      : n === 2 ? 'Add this club to unlock your free wedge'
      : n === 1 ? 'Add this club to unlock ' + money(D.t2) + ' off'
      : 'Free wedge with 3 clubs (' + money(D.t3) + ' off)';
    return '<div class="dbx-mini"><b>' + t + '</b><small>Black Friday · ' + money(D.t2) + ' off 2 clubs · free wedge with 3 · ships free over ' + money(D.ship) + '</small></div>';
  }
  function pdpAdd(el) {
    var form = $('[data-club-form]'), vid = form && +($('[data-vid]', form) || {}).value, prices = {};
    try { prices = JSON.parse(el.getAttribute('data-prices') || '{}'); } catch (e) {}
    var price = prices[vid] || +el.getAttribute('data-price') || 0;
    return { price: price, type: el.getAttribute('data-type'), club: isClub(+el.getAttribute('data-pid'), el.getAttribute('data-type')) };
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
  function ups() {
    var host = $('#cd-deal-ups'); if (!host) return;
    if (!D.mark(cart) || !(cart.items || []).length) { host.innerHTML = ''; return; }
    var n = clubs(cart), t = total(cart), gap = D.ship - t, rows = [];
    var inBag = {}; (cart.items || []).forEach(function (l) { inBag[l.product_id] = 1; });
    ['towel', 'divot'].forEach(function (kind) {
      var all = D.gear.filter(function (g) { return g.kind === kind && g.ok; });
      if (!all.length || all.some(function (g) { return inBag[g.pid]; })) return;
      var g = all.filter(function (x) { return x.id === pick[kind]; })[0] || all[0], pr = gearPrice(g);
      var tag = gap > 0 && n < 2 && pr >= gap ? '<span class="dbu-tag">Ships your bag free</span>' : '';
      rows.push('<div class="dbu"><img src="' + esc(g.img) + '" alt="" loading="lazy"><span class="dbu-bd"><b>' + esc(g.name) + '</b>'
        + '<span class="dbu-pr">' + money(pr) + (pr < g.price ? '<s>' + money(g.price) + '</s>' : '') + '</span>' + tag
        + (all.length > 1 ? '<span class="dbu-sw">' + all.map(function (x) { return '<button type="button" data-dbu-sw="' + kind + '" data-id="' + x.id + '" aria-pressed="' + (x.id === g.id) + '" aria-label="' + esc(x.colour) + '" style="background-image:url(' + esc(x.img) + ')"></button>'; }).join('') + '</span>' : '')
        + '</span><button type="button" class="dbu-add" data-dbu="' + g.id + '" aria-label="Add ' + esc(g.name) + '">Add</button></div>');
    });
    var hd = gap > 0 && n < 2 ? money(gap) + ' to free shipping' : 'Finish the bag';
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
    if (clubs(cart) === 2 && D.stage(cart) && !carverJ) carver().then(function (p) { if (p) { carverJ = p; paintBars(); } });
    if (clubs(cart) !== 2) closeSheet();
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
