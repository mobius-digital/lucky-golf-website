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
  /* Nov 24 (Cole): pick your free wedge FIRST. The choice is saved on this device; the moment 2 clubs are in the bag it drops in free. */
  var FWK = 'lg_fw', fwBusy = false;
  function fwGet() { try { var o = JSON.parse(localStorage.getItem(FWK) || 'null'); return o && o.id ? o : null; } catch (e) { return null; } }
  function fwSet(o) { try { if (o) localStorage.setItem(FWK, JSON.stringify(o)); else localStorage.removeItem(FWK); } catch (e) {} }
  function fwDone(v) { try { if (v === undefined) return sessionStorage.getItem('lg_fw_done') === '1'; if (v) sessionStorage.setItem('lg_fw_done', '1'); else sessionStorage.removeItem('lg_fw_done'); } catch (e) {} return false; }
  function fwName(f) { return 'Carver 02 ' + f.fin + ', ' + String(f.loft).replace(/(\d+)([A-Z])/, '$1° $2') + ', ' + (f.hand === 'L' ? 'left' : 'right') + ' hand'; }
  function endsIn() { var ms = D.end - Date.now(); if (!(ms > 0)) return ''; var d = Math.floor(ms / 864e5), h = Math.floor(ms % 864e5 / 36e5), m = Math.floor(ms % 36e5 / 6e4); return 'Ends in ' + (d ? d + 'd ' + h + 'h' : h ? h + 'h ' + m + 'm' : m + 'm'); }
  setInterval(function () { var t = endsIn(); document.querySelectorAll('[data-dbx-cd]').forEach(function (e) { e.textContent = t; }); }, 30000);
  function apparel(c) { var q = 0; (c.items || []).forEach(function (l) { if (/apparel|hat|polo/i.test(l.product_type || '')) q += l.quantity; }); return q; }
  function fwLine(c) { return (c.items || []).some(function (l) { return l.properties && l.properties._free_wedge; }); }

  var isGift = function (l) { return !!(l.properties && l.properties._lucky_gift); };
  var isCover = function (l) { return l.handle === 'free-returns-package-protection'; };
  var isClub = function (pid, type) { return (D.noClub || []).indexOf(pid) < 0 && (CLUB_IDS.indexOf(pid) > -1 || D.types.indexOf(type) > -1); };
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
  var isBlk = function (l) { return carverJ && l.product_id === carverJ.id ? /black/i.test(l.variant_title || '') : l.handle === D.carver && /black/i.test(l.variant_title || ''); };
  function bfP(price, black) { return black && D.blackBF ? Math.min(price, D.blackBF) : price; }
  D.freeShow = function (l) { return Math.max(0, bfP(l.original_line_price, isBlk(l)) - 9900); };
  /* what the club deal takes off. On an unpublished preview the Black Friday discount isn't live yet, so show what it will be. */
  D.dealOff = function (c) {
    if (!D.stage(c)) return null;
    var n = clubs(c), real = (c.items || []).reduce(function (a, l) { return a + (!isGift(l) && isClub(l.product_id, l.product_type) ? l.original_line_price - l.final_line_price : 0); }, 0);
    var blk = (c.items || []).reduce(function (a, l) { return a + (!isGift(l) && isBlk(l) ? Math.max(0, l.original_price - bfP(l.original_price, true)) * l.quantity : 0); }, 0);
    var want = off(n) + blk, sim = !!D.preview && real !== want;
    return { off: sim ? want : real, sim: sim, adj: sim ? real - want : 0, total: sim ? total(c) + real - want : total(c), n: n };
  };
  function hasW(c) { return (c.items || []).some(function (l) { return !isGift(l) && l.handle === D.carver; }); }
  function headline(n, mode, c) {
    if (n >= 3) return hasW(c) ? '<b>Free wedge unlocked ✓</b> ' + money(D.t3) + ' off your clubs.' : '<b>' + money(D.t3) + ' off unlocked ✓</b> 3 clubs in your bag.';
    if (n === 2) return '<b>Free wedge unlocked.</b> ' + (mode === 'cart' ? 'Pick yours.' : 'Pick yours in your bag.');
    if (n === 1) return 'Add 1 more club. <b>Get a free wedge.</b>';
    return 'Buy 2 clubs. <b>Get a free wedge.</b>';
  }
  function fill(n) { return n >= 3 ? 100 : n === 2 ? 66.6 : n === 1 ? 33.3 : 0; }
  function shipLine(t, has, n) {
    var free = has && t >= D.ship;
    return '<p class="dbx-del' + (free ? ' is-free' : '') + '">' + (free ? TICK + '<span><b>Ships free.</b> Out the door in 1 to 2 business days.</span>' : '<span>' + (has && t > 0 ? '<b class="is-away">' + money(D.ship - t) + ' from free shipping.</b> ' + (n === 2 && t + 9900 - (D.t3 - D.t2) >= D.ship ? 'Your free wedge gets you there.' : 'Ships in 1 to 2 business days.') : 'Free shipping over ' + money(D.ship) + '. Ships in 1 to 2 business days.') + '</span>') + '</p>';
  }
  /* add = { price, club } on a club page (striped = where this club takes them), else null */
  function band(c, add, mode) {
    var n = clubs(c), N = add && add.club ? n + 1 : n, d = D.dealOff(c) || { total: total(c) }, t = d.total, has = (c.items || []).length > 0;
    if (mode === 'cart' && n >= 3) {
      var fl = freeLine(c);
      var flo = fl ? opts({ title: fl.variant_title || '' }) : null;
      if (fl) return '<div class="dbx-got">' + TICK + '<span>Your free wedge: <b>Carver 02 ' + esc(flo.fin) + ', ' + esc((String(fl.variant_title || '').split(' / ')[1]) || flo.loft) + '</b></span><button type="button" class="dbx-got-ch" data-dbx-swap="' + esc(fl.key) + '" data-fin="' + esc(flo.fin) + '">Change</button></div>' + shipLine(t, has, n);
      return '<div class="dbx-got">' + TICK + '<span><b>' + money(D.t3) + ' off</b> your clubs is in.</span></div>' + shipLine(t, has, n);
      var w = fl || hasW(c), shipOk = t >= D.ship, fin = fl && /black/i.test(fl.variant_title || '') ? 'black' : 'gold', sv = c.total_discount || 0;
      var tile = function (on, ph, b, sm) { return '<li class="' + (on ? 'is-on' : '') + '"><span class="dbx-win-ph">' + ph + '</span><b>' + b + '</b><small>' + sm + '</small></li>'; };
      return '<div class="dbx dbx-win"><p class="dbx-win-k">' + TICK + '<span>You did it</span></p>'
        + '<p class="dbx-win-t">' + (w ? 'Your free wedge is in.' : money(D.t3) + ' off unlocked.') + '</p>'
        + '<ul class="dbx-wins">'
        + tile(true, w ? '<img src="' + esc(D.shots[fin]) + '" alt="">' : '<em>' + money(D.t3) + '</em>', w ? 'Free wedge' : money(D.t3) + ' off', w ? 'Carver 02, on us' : 'off your clubs')
        + tile(shipOk, '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7h11v9H3zM14 10h4l3 3v3h-7"/><circle cx="7" cy="17.5" r="1.6"/><circle cx="17.5" cy="17.5" r="1.6"/></svg>', shipOk ? 'Free shipping' : money(D.ship - t) + ' away', shipOk ? 'Out in 1 to 2 days' : 'from free shipping')
        + tile(false, '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2M9 2h6"/></svg>', '<span data-dbx-cd>' + endsIn() + '</span>', 'Black Friday pricing')
        + '</ul>' + (sv > 0 ? '<p class="dbx-win-sv">You are saving <b>' + money(sv) + '</b> on this order.</p>' : '') + '</div>';
    }
    var f = fill(n), pv = n === 2 ? 100 : Math.max(f, fill(N));
    var h = '<div class="dbx dbx--' + mode + (mode !== 'cart' ? ' is-wide' : '') + '"><div class="dbx-tx"><p class="dbx-k">Black Friday deal' + (endsIn() ? ' <span class="dbx-cd" data-dbx-cd>' + endsIn() + '</span>' : '') + (mode !== 'cart' ? ' ' + how('is-k') : '') + '</p>'
      + '<p class="dbx-t">' + headline(n, mode, c) + '</p>'
      + (mode !== 'cart' ? '</div>' : '<p class="dbx-or">' + (n >= 3 ? 'Ends Monday night.' : n === 2 ? 'Or ' + money(D.t3) + ' off any other club. Just want 2? ' + money(D.t2) + ' off.' : 'Or ' + money(D.t3) + ' off any third club. Just want 2? ' + money(D.t2) + ' off.') + ' ' + how() + '</p></div>')
      + '<div class="dbx-bar"><div class="dbx-trk" aria-hidden="true"><em style="width:' + pv + '%"></em><i style="width:' + f + '%"></i><u style="--at:33.3%"></u><u style="--at:66.6%"></u>'
      + (n ? '<b class="dbx-pill" style="--at:' + f + '%">' + n + (n === 1 ? ' club' : ' clubs') + '</b>' : '') + '</div>'
      + '<div class="dbx-cps" aria-hidden="true"><span class="dbx-cp' + (n >= 2 ? ' is-on' : N >= 2 ? ' is-pv' : '') + '" style="--at:66.6%">' + (n >= 2 ? TICK : LOCK) + '<b>' + money(D.t2) + ' off</b><small>2 clubs</small></span>'
      + '<span class="dbx-cp' + (n >= 3 ? ' is-on' : n === 2 ? ' is-pv is-next' : '') + '" style="--at:100%">' + (n >= 3 ? TICK : n === 2 ? '' : LOCK) + '<b>' + (n >= 3 && !hasW(c) ? money(D.t3) + ' off' : 'Free wedge') + '</b><small>+ free shipping</small></span></div></div>';
    if (mode === 'cart' && n === 2 && carverJ) h += wedgeRow(c, t);
    if (mode !== 'cart' && n === 2) h += '<button type="button" class="dbx-open" data-dbx-bag>Pick your free wedge</button>';
    var fw = fwGet();
    if (mode !== 'cart' && n < 2) h += '<button type="button" class="dbx-open' + (fw ? ' is-saved' : '') + '" data-dbx-pre>' + (fw ? 'Free wedge saved ✓' : 'Pick your free wedge first') + '</button>';
    if (mode === 'cart' && n < 2) h += '<div class="dbx-pre">' + (fw ? '<p>' + TICK + '<span><b>Your free wedge is saved.</b> ' + esc(fwName(fw)) + '. Add ' + (2 - n) + ' more ' + (2 - n === 1 ? 'club' : 'clubs') + ' and it drops in free. <button type="button" class="dbx-lnk" data-dbx-pre>Change</button></span></p>' : '<button type="button" class="dbx-open" data-dbx-pre>Pick your free wedge first</button>') + '</div>';
    return h + '</div>' + (mode === 'cart' ? shipLine(t, has, n) : '');
  }
  /* ---------- the free wedge at 2 clubs: Takomo's SELECT cards, then a pick sheet (hand, loft) like theirs */
  var carverJ = null, pickS = null;
  function vOpts(v) { return opts({ title: v.title }); }
  function blkV() { return carverJ ? carverJ.variants.filter(function (v) { return /black/i.test(v.title); })[0] : null; }
  function blkX() { var v = blkV(); return v ? Math.max(0, bfP(v.price, true) - 9900) : 0; }
  function blkTag() { var x = blkX(); return x ? '+' + money(x) : 'Free'; }
  function wedgeRow(c, t) {
    var card = function (fin, tag) {
      return '<button type="button" class="dbx-sel" data-dbx-pick="' + fin + '"><span class="dbx-sel-ph"><img src="' + esc(D.cuts[fin.toLowerCase()]) + '" alt="" loading="lazy"></span>'
        + '<span class="dbx-sel-tx"><b>Carver 02 ' + fin + '</b><small>' + tag + '</small></span><span class="dbx-sel-go">Select</span></button>';
    };
    var with3 = t + 9900 - (D.t3 - D.t2);
    return '<div class="dbx-pickrow"><div class="dbx-sels">' + card('Gold', 'Free') + card('Black', blkTag()) + '</div>'
      + '<p class="dbx-alt">Or skip it and keep ' + money(D.t2) + ' off.</p></div>';
    return '<div class="dbx-pickrow"><div class="dbx-sels">' + card('Gold', 'Free') + card('Black', blkTag()) + '</div>'
      + '<p class="dbx-keep-h">Pick one</p><ul class="dbx-keep">'
      + '<li><span><b>Take the free wedge</b>' + (blkX() ? 'Gold Carver 02, any loft' : 'Carver 02, gold or black, any loft') + (t < D.ship && with3 >= D.ship ? '. Ships free' : '') + '</span><em>Your total<strong>' + money(with3) + '</strong></em></li>'
      + '<li><span><b>Or add any other club</b><a href="/pages/black-friday#shop">Putter or the Stryker</a></span><em>You get<strong>' + money(D.t3) + ' off</strong></em></li>'
      + '<li><span><b>Or stop at 2 clubs</b>Keep ' + money(D.t2) + ' off</span><em>Your total<strong>' + money(t) + '</strong></em></li></ul></div>';
  }
  function sheetHTML() {
    var S = pickS, vs = carverJ.variants.map(function (v) { return { v: v, o: vOpts(v) }; }).filter(function (x) { return x.o.fin.toLowerCase() === S.fin.toLowerCase(); });
    var hands = ['R', 'L'], lofts = vs.filter(function (x) { return x.o.hand === S.hand; });
    var chosen = lofts.filter(function (x) { return x.o.loft + x.o.grind === S.loft && x.v.available; })[0];
    var price = bfP((chosen ? chosen.v.price : vs[0] && vs[0].v.price) || 9900, /black/i.test(S.fin)), extra = price - 9900, P = !!S.paid;
    return '<div class="dbx-sheet-in" role="dialog" aria-modal="true" aria-labelledby="dbx-sheet-h"><div class="dbx-sheet-hd"><b id="dbx-sheet-h">' + (P ? 'Choose your loft' : S.swap ? 'Change your free wedge' : 'Pick your free wedge') + '</b><button type="button" class="dbx-x" data-dbx-close aria-label="Close">&times;</button></div>'
      + '<div class="dbx-sheet-ph"><img src="' + esc(D.shots[S.fin.toLowerCase()]) + '" alt="Carver 02 ' + esc(S.fin) + '"><i>' + (P ? 'Unlocks your free wedge' : 'Free with 2 clubs') + '</i></div>'
      + '<div class="dbx-sheet-bd"><p class="dbx-sheet-t">Carver 02 ' + esc(S.fin) + '</p>'
      + '<p class="dbx-sheet-pr">' + (P ? '<b>' + money(price) + '</b> Your 2nd club. The next wedge is free.' : extra > 0 ? '<b>+' + money(extra) + '</b> <s>' + money(price) + '</s> with any 2 clubs' : '<b>Free</b> <s>' + money(price) + '</s> with any 2 clubs') + '</p>'
      + '<p class="dbx-lab">Finish</p><div class="dbx-chips">' + ['Gold', 'Black'].map(function (f) { return '<button type="button" data-dbx-fin="' + f + '" aria-pressed="' + (f === S.fin) + '">' + f + (f === 'Black' && blkX() ? ' +' + money(blkX()) : '') + '</button>'; }).join('') + '</div>'
      + '<p class="dbx-lab">Hand</p><div class="dbx-chips">' + hands.map(function (h) { return '<button type="button" data-dbx-hand="' + h + '" aria-pressed="' + (h === S.hand) + '">' + (h === 'R' ? 'Right' : 'Left') + '</button>'; }).join('') + '</div>'
      + '<p class="dbx-lab">Loft &amp; grind</p><div class="dbx-chips is-lofts">' + lofts.map(function (x) { var k = x.o.loft + x.o.grind; return '<button type="button" data-dbx-loft="' + k + '" aria-pressed="' + (k === S.loft) + '"' + (x.v.available ? '' : ' disabled') + '>' + x.o.loft + '° ' + x.o.grind + '</button>'; }).join('') + '</div>'
      + '<button type="button" class="dbx-add" ' + (chosen ? (S.pre ? 'data-dbx-save="' : 'data-dbx-add="') + chosen.v.id + '"' : 'disabled') + '>' + (chosen ? (S.pre ? 'Save my free wedge' : P ? 'Add to bag · ' + money(price) : S.swap ? 'Swap my free wedge' : 'Add free wedge') : 'Choose a loft') + '</button>'
      + '<p class="dbx-note">K grind: all-rounder. S grind: opens the face.' + (P ? '' : ' One free wedge per order.') + (S.pre ? ' It drops into your bag free once you add 2 clubs.' : '') + '</p></div></div>';
  }
  function openSheet(fin, swap, paid, pre) {
    var host = $('#cd .cd-panel'); if (!host || !carverJ) return;
    var hand = 'R'; try { if (localStorage.getItem('lg_hand') === 'L') hand = 'L'; } catch (e) {}
    (cart.items || []).some(function (l) { if (l.product_id === carverJ.id) { hand = /left/i.test(l.variant_title || '') ? 'L' : 'R'; return true; } return false; });
    pickS = { fin: fin, hand: hand, loft: '', swap: swap || '', paid: !!paid, pre: !!pre };
    if (pre) { var sv = fwGet(); if (sv) { pickS.fin = sv.fin; pickS.hand = sv.hand; pickS.loft = sv.loft; } }
    var sh = $('.dbx-sheet', host); if (!sh) { sh = document.createElement('div'); sh.className = 'dbx-sheet'; host.appendChild(sh); }
    sh.innerHTML = sheetHTML(); sh.hidden = false; var x = $('.dbx-x', sh); if (x) x.focus({ preventScroll: true });
  }
  function closeSheet() { var sh = $('.dbx-sheet'); if (sh) sh.hidden = true; pickS = null; }
  function redrawSheet() { var sh = $('.dbx-sheet'); if (sh && pickS) sh.innerHTML = sheetHTML(); }
  document.addEventListener('click', function (e) {
    var b;
    if ((b = e.target.closest('[data-dbx-pick]'))) { openSheet(b.getAttribute('data-dbx-pick')); return; }
    if ((b = e.target.closest('[data-dbx-paid]'))) { openSheet(b.getAttribute('data-dbx-paid'), '', true); return; }
    if ((b = e.target.closest('[data-dbx-swap]'))) { var k = b.getAttribute('data-dbx-swap'), fin = /black/i.test(b.getAttribute('data-fin') || '') ? 'Black' : 'Gold'; (carverJ ? Promise.resolve(carverJ) : carver()).then(function (p) { if (p) { carverJ = p; openSheet(fin, k); } }); return; }
    if ((b = e.target.closest('[data-dbx-bag]'))) { if (window.LuckyBag) LuckyBag.open(); return; }
    if ((b = e.target.closest('[data-dbx-pre]'))) { e.preventDefault(); (carverJ ? Promise.resolve(carverJ) : carver()).then(function (p) { if (!p) return; carverJ = p; if (window.LuckyBag && LuckyBag.open) LuckyBag.open(); setTimeout(function () { openSheet('Gold', '', false, true); }, 60); }); return; }
    if ((b = e.target.closest('[data-dbx-how]'))) { e.preventDefault(); openHow(); return; }
    if (e.target.closest('[data-dbx-howx]') || (e.target.classList && e.target.classList.contains('dbx-howp'))) { closeHow(); return; }
    if (!pickS) return;
    if (e.target.closest('[data-dbx-close]') || e.target.classList.contains('dbx-sheet')) { closeSheet(); return; }
    if ((b = e.target.closest('[data-dbx-fin]'))) { pickS.fin = b.getAttribute('data-dbx-fin'); pickS.loft = ''; redrawSheet(); return; }
    if ((b = e.target.closest('[data-dbx-hand]'))) { pickS.hand = b.getAttribute('data-dbx-hand'); pickS.loft = ''; try { localStorage.setItem('lg_hand', pickS.hand); } catch (x) {} redrawSheet(); return; }
    if ((b = e.target.closest('[data-dbx-loft]'))) { pickS.loft = b.getAttribute('data-dbx-loft'); redrawSheet(); return; }
    if ((b = e.target.closest('[data-dbx-save]'))) {
      fwSet({ id: +b.getAttribute('data-dbx-save'), fin: pickS.fin, hand: pickS.hand, loft: pickS.loft }); fwDone(false); closeSheet(); all(); return;
    }
    if ((b = e.target.closest('[data-dbx-add]'))) {
      b.setAttribute('aria-busy', 'true'); b.textContent = 'Adding';
      var item = [pickS.paid ? { id: +b.getAttribute('data-dbx-add'), quantity: 1 } : { id: +b.getAttribute('data-dbx-add'), quantity: 1, properties: { _free_wedge: '1' } }], swap = pickS.swap;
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
        + '<div class="dbx-lad"><div class="dbx-lad-r"><b>2<small>clubs</small></b><span><strong>' + money(D.t2) + ' off</strong>Any 2 clubs. Mix wedges, putters and the Stryker.</span></div>'
        + '<div class="dbx-lad-r is-top"><b>3<small>clubs</small></b><span><strong>Your third club is free</strong>Pick a Carver 02 wedge' + (carverJ && !blkX() ? ', gold or black' : '') + ', and it is free. Want a putter or the Stryker instead? Take ' + money(D.t3) + ' off. Ships free.</span></div></div>'
        + '<p class="dbx-howp-fine">It comes off in your bag. No code. Hats, polos and gear have their own deals and do not count as clubs. Free shipping over ' + money(D.ship) + '. Ends Monday, Nov 30.</p>'
        + (/\/pages\/black-friday/.test(location.pathname) ? '<button type="button" class="dbx-add" data-dbx-howx>Shop the clubs</button>' : '<a class="dbx-add" href="/pages/black-friday">See the Black Friday page</a>') + '</div>';
      document.body.appendChild(p);
    }
    p.hidden = false; var x = $('.dbx-x', p); if (x) x.focus({ preventScroll: true });
  }
  function closeHow() { var p = $('.dbx-howp'); if (p && !p.hidden) { p.hidden = true; if (howBack && howBack.focus) howBack.focus({ preventScroll: true }); } }
  function mini(c, add) {
    var n = clubs(c), wedge = add && add.wedge;
    var it = wedge ? 'wedge' : 'club';
    var t = n >= 3 ? [money(D.t3) + ' off unlocked ✓', 'your clubs ship free']
      : n === 2 ? (wedge ? ['Add this wedge', 'it is free with your 2 clubs'] : ['Add this club for', money(D.t3) + ' off your 3 clubs'])
      : n === 1 ? ['Add this ' + it + ' to unlock', 'your free wedge']
      : ['Buy 2 clubs to unlock', 'your free wedge'];
    return '<div class="dbx-mini"><b>' + t[0] + '</b><i>' + t[1] + '</i><small>' + how('is-inline') + '</small></div>';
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
  var pick = {}, hatsJ = null, hatsBusy = false;
  function gearPrice(g) { return D.gearSale() ? Math.round(g.price * (100 - D.gearOff) / 100) : g.price; }
  function ups() {
    var host = $('#cd-deal-ups'); if (!host) return;
    if (!D.mark(cart) || !(cart.items || []).length) { host.innerHTML = ''; return; }
    var n = clubs(cart), rows = [], hd = '';
    if (n === 1) {
      if (carverJ) {
        var wl = (cart.items || []).filter(function (l) { return l.product_id === carverJ.id; })[0], fin = wl && /black/i.test(wl.variant_title || '') ? 'Black' : 'Gold';
        var pr = carverJ.variants.filter(function (v) { return opts(v).fin.toLowerCase() === fin.toLowerCase(); })[0];
        rows.push('<div class="dbu is-3rd"><img class="is-club" src="' + esc(D.cuts[fin.toLowerCase()]) + '" alt="" loading="lazy"><span class="dbu-bd"><b>Add a ' + (wl ? 'second ' : '') + 'wedge</b><span>Carver 02 ' + fin + ' · ' + money(bfP(pr ? pr.price : 9900, fin === 'Black')) + '</span>'
          + '<span class="dbu-tag">Unlocks your free wedge</span></span><button type="button" class="dbu-add" data-dbx-paid="' + fin + '">Choose loft</button></div>');
        rows.push('<a class="dbu-alt" href="/pages/black-friday#shop">Or add a putter or the Stryker</a>');
      }
      hd = '1 club from a free wedge';
    } else if (n !== 2) {
      var inBag = {}; (cart.items || []).forEach(function (l) { inBag[l.product_id] = 1; });
      ['towel', 'divot'].forEach(function (kind) {
        var all = D.gear.filter(function (g) { return g.kind === kind && g.ok; });
        if (!all.length || all.some(function (g) { return inBag[g.pid]; })) return;
        var g = all.filter(function (x) { return x.id === pick[kind]; })[0] || all[0], pr = gearPrice(g);
        rows.push('<div class="dbu"><img src="' + esc(g.img) + '" alt="" loading="lazy"><span class="dbu-bd"><b>' + esc(g.name) + '</b>'
          + '<span class="dbu-pr">' + money(pr) + (pr < g.price ? '<s>' + money(g.price) + '</s>' : '') + '</span>'
          + (all.length > 1 ? '<span class="dbu-sw">' + all.map(function (x) { return '<button type="button" data-dbu-sw="' + kind + '" data-id="' + x.id + '" aria-pressed="' + (x.id === g.id) + '" aria-label="' + esc(x.colour) + '" title="' + esc(x.colour) + '"><img src="' + esc(x.img) + '" alt=""></button>'; }).join('') + '</span>' + (g.colour && !/default/i.test(g.colour) ? '<span class="dbu-swn">' + esc(g.colour) + '</span>' : '') : '')
          + '</span><button type="button" class="dbu-add" data-dbu="' + g.id + '" aria-label="Add ' + esc(g.name) + '">Add</button></div>');
      });
      if (D.gearSale() && !apparel(cart)) rows.push('<a class="dbu dbu-go" href="/pages/black-friday#apparel"><span class="dbu-bd"><b>Polos and hats</b><span>Buy one, get one free</span></span><span class="dbu-add">Shop</span></a>');
      hd = D.gearSale() ? 'Finish the bag · ' + D.gearOff + '% off this weekend' : 'Finish the bag';
    }
    var aq = apparel(cart);
    if (D.gearSale() && aq % 2 === 1) {
      if (!hatsJ && !hatsBusy) { hatsBusy = true; fetch('/collections/hats/products.json?limit=12').then(function (r) { return r.json(); }).then(function (j) { hatsJ = (j.products || []).filter(function (p) { return p.variants.some(function (v) { return v.available; }); }); ups(); }).catch(function () {}); }
      var inB = {}; (cart.items || []).forEach(function (l) { inB[l.product_id] = 1; });
      var hs = (hatsJ || []).filter(function (p) { return !inB[p.id]; }).slice(0, 4);
      rows.unshift('<div class="dbu-bogo"><p class="dbu-bogo-t"><b>Your next one is free.</b> Add another polo or hat and it comes off in the bag.</p>'
        + (hs.length ? '<div class="dbu-hats">' + hs.map(function (p) { var v = p.variants.filter(function (x) { return x.available; })[0], im = p.images[0] ? p.images[0].src.replace(/(\.[a-z]+)(\?|$)/i, '_300x$1$2') : ''; return '<button type="button" class="dbu-hat" data-dbu="' + v.id + '" aria-label="Add ' + esc(p.title) + '"><img src="' + esc(im) + '" alt="" loading="lazy"><span>' + esc(p.title.replace(/ Hat$/, '')) + '</span><i>Add free</i></button>'; }).join('') + '</div>' : '')
        + '<a class="dbu-bogo-go" href="/pages/black-friday#apparel" data-dbu-close>Or pick a polo</a></div>');
    }
    host.innerHTML = rows.length ? (hd ? '<p class="dbu-hd">' + hd + '</p>' : '') + rows.join('') : '';
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-dbu-sw]');
    if (b) { pick[b.getAttribute('data-dbu-sw')] = +b.getAttribute('data-id'); ups(); return; }
    if ((b = e.target.closest('[data-dbu-close]'))) { if (window.LuckyBag && LuckyBag.close) LuckyBag.close(); if (/\/pages\/black-friday/.test(location.pathname)) { e.preventDefault(); var ap = document.getElementById('apparel'); if (ap) ap.scrollIntoView({ behavior: 'smooth' }); } return; }
    b = e.target.closest('[data-dbu]'); if (!b || !window.LuckyBag) return;
    var was = b.textContent; b.setAttribute('aria-busy', 'true'); b.textContent = 'Adding';
    LuckyBag.add([{ id: +b.getAttribute('data-dbu'), quantity: 1 }], { open: true }).catch(function () {}).then(function () { b.removeAttribute('aria-busy'); b.textContent = was; });
  });

  /* ---------- wiring: repaint on every cart change; product pages also on option taps */
  function all() {
    paintBars(); ups();
    if ((clubs(cart) === 2 || clubs(cart) === 1) && D.stage(cart) && !carverJ) carver().then(function (p) { if (p) { carverJ = p; paintBars(); ups(); } });
    if (clubs(cart) !== 2 && !(pickS && (pickS.swap || pickS.paid || pickS.pre))) closeSheet();
    var fw = fwGet();
    if (fw && window.LuckyBag && D.stage(cart) && clubs(cart) === 2 && !fwLine(cart) && !fwBusy && !fwDone()) {
      fwBusy = true; fwDone(true);
      LuckyBag.add([{ id: fw.id, quantity: 1, properties: { _free_wedge: '1' } }], { open: true }).then(function () { fwSet(null); }, function () { fwDone(false); fwSet(null); }).then(function () { fwBusy = false; });
    }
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

/* Nov 25 2026 BF audit: the Alia "VIP early access" popup (old offer: free towel + divot) still shows after VIP day. Hide only that popup; other Alia popups keep working. Remove once the Alia campaign is edited/turned off.
   Nov 26 2026 fix (mobile scroll froze): Alia locks the page (inline overflow:hidden on body, plus position/inset on iOS) even when its popup never shows or after we hide it, so the page could not scroll. Now: any inline lock is removed whenever no Alia popup is actually on screen. The check is batched to one per frame and reads textContent (no layout), so it no longer stutters scrolling while the countdown ticks. */
(function(){
  var LOCK = ['overflow','overflow-x','overflow-y','position','inset','top','left','right','bottom','height'];
  function shown(el){ return el.style.getPropertyPriority('display') !== 'important' && getComputedStyle(el).display !== 'none' && el.getClientRects().length > 0; }
  function unlock(){
    var roots = document.querySelectorAll('[id^="alia-root-"]');
    for (var i = 0; i < roots.length; i++) if (shown(roots[i])) return;
    [document.documentElement, document.body].forEach(function(n){
      if (!n || !n.getAttribute('style')) return;
      var y = 0;
      if (n.style.position === 'absolute' || n.style.position === 'fixed') y = -parseInt(n.style.top || '0', 10) || 0;
      LOCK.forEach(function(k){ n.style.removeProperty(k); });
      if (y > 0) window.scrollTo(0, y);
    });
  }
  function kill(){
    document.querySelectorAll('[id^="alia-root-"]').forEach(function(el){
      if (el.style.getPropertyPriority('display') === 'important') return;
      if (/VIP Early Access|towel and divot/i.test(el.textContent || '')) { el.style.setProperty('display','none','important'); el.setAttribute('aria-hidden','true'); }
    });
    unlock();
  }
  var queued = false, settle = 0;
  function soon(){ if (queued) return; queued = true; requestAnimationFrame(function(){ queued = false; kill(); }); }
  /* a lock written by Alia: wait a beat so a popup that is really opening gets to show first */
  function locked(){ clearTimeout(settle); settle = setTimeout(kill, 400); }
  try {
    new MutationObserver(soon).observe(document.documentElement, {childList:true, subtree:true});
    var mo = new MutationObserver(locked);
    mo.observe(document.documentElement, {attributes:true, attributeFilter:['style']});
    if (document.body) mo.observe(document.body, {attributes:true, attributeFilter:['style']});
    else document.addEventListener('DOMContentLoaded', function(){ mo.observe(document.body, {attributes:true, attributeFilter:['style']}); });
  } catch(e){}
  document.addEventListener('DOMContentLoaded', kill); kill();
})();
