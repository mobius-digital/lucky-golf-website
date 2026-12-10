/* Lucky Black Friday page, Nov 15 rebuild. Club cards with hand, grind and loft inside each card; one clear Add button;
   adds stay on the page, retry once, and the toast says exactly what went in and what the bag has unlocked. */
(function () {
  var root = document.querySelector('[data-b3]'); if (!root || !window.LG_BF) return;
  var $ = function (s, r) { return (r || document).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var money = function (c) { return '$' + (Math.round(c) / 100).toFixed(c % 100 ? 2 : 0); };
  var D = root.dataset, phase = (document.querySelector('[data-phase]') || document.documentElement).getAttribute('data-phase') || '';
  var bfp = /^(mail|list|live|cm)$/.test(phase), deal = bfp || phase === 'early';
  var T2 = (phase === 'early' ? +D.e2 : +D.t2) * 100, T3 = (phase === 'early' ? +D.e3 : +D.t3) * 100;
  var IMG = { gold: D.imgGold, black: D.imgBlack, mallet: D.imgMallet, blade: D.imgBlade, stryker: D.imgStryker };
  var SALE = { mallet: [+D.putBf * 100, +D.putWas * 100], blade: [+D.putBf * 100, +D.putWas * 100], stryker: [+D.hybBf * 100, +D.hybWas * 100] };
  var GIFTLINE = deal ? '2+ clubs ship free' : '';
  var HAND = 'R'; try { if (localStorage.getItem('lg_hand') === 'L') HAND = 'L'; } catch (e) {}

  /* ---------- club data: hand / loft / grind / finish from each variant's option values */
  function parse(c) {
    return c.variants.map(function (v) {
      var o = { id: v.id, a: v.a, p: v.p, hand: 'R', loft: '', grind: '', fin: '' };
      v.o.forEach(function (val) {
        var t = String(val);
        if (/left/i.test(t)) o.hand = 'L'; else if (/right/i.test(t)) o.hand = 'R';
        var m = t.match(/(\d{2})\s*°\s*([A-Z])?/); if (m) { o.loft = m[1]; o.grind = m[2] || ''; }
        if (/^(gold|black)$/i.test(t.trim())) o.fin = t.trim();
      });
      return o;
    }).filter(function (o) { return !c.finish || !o.fin || o.fin.toLowerCase() === c.finish.toLowerCase(); });
  }
  var CLUBS = (LG_BF.clubs || []).filter(function (c) { return !c.drop; }).map(function (c) {
    var vs = parse(c), fin = (c.finish || '').toLowerCase();
    var key = c.key === 'carver' ? (fin === 'black' ? 'black' : 'gold') : c.key;
    return { c: c, key: key, vs: vs, wedge: vs.some(function (v) { return v.loft; }), state: { hand: HAND, grind: 'K', loft: '' } };
  }).filter(function (k) { return k.vs.some(function (v) { return v.a; }) && IMG[k.key]; });

  var PUTS = ['blade', 'mallet'].filter(function (pk) { return CLUBS.some(function (k) { return k.key === pk; }); });
  function priceOf(k) {
    var p = Math.min.apply(null, k.vs.map(function (v) { return v.p; }));
    var s = SALE[k.key]; return bfp && s && s[0] < p ? { now: s[0], was: s[1] } : { now: p, was: s && s[1] > p ? s[1] : 0 };
  }
  function pick(k) {
    var st = k.state;
    return k.vs.filter(function (v) { return v.hand === st.hand && (!k.wedge || (v.grind === st.grind && v.loft === st.loft)); })[0];
  }
  function seg(name, opts, cur, ki) {
    return '<div class="b3-seg" role="group" aria-label="' + name + '">' + opts.map(function (o) {
      return '<button type="button" data-k="' + ki + '" data-set="' + name.toLowerCase() + '" data-val="' + o[0] + '" aria-pressed="' + (o[0] === cur) + '"' + (o[2] ? ' disabled' : '') + '>' + o[1] + '</button>'; }).join('') + '</div>';
  }
  function card(k, ki, big) {
    var st = k.state, c = k.c, pr = priceOf(k);
    var hands = ['R', 'L'].map(function (h) { return [h, h === 'R' ? 'Right hand' : 'Left hand', !k.vs.some(function (v) { return v.hand === h && v.a; })]; });
    var url = c.url + (c.url.indexOf('?') > -1 ? '&' : '?') + 'from=bf';
    var pics = [IMG[k.key]].concat((c.imgs || []).slice(0, 5));
    var html = '<article class="b3-card" data-k="' + ki + '"><div class="b3-card-ph"><div class="b3-gal" data-b3-gal>' + pics.map(function (src, i) {
        return '<a class="b3-slide' + (i ? ' is-photo' : '') + '" href="' + esc(url) + '" data-b3-open="' + ki + '"><img src="' + esc(src) + '" alt="' + (i ? '' : esc(c.name)) + '" loading="lazy"></a>'; }).join('') + '</div>'
      + (pics.length > 1 ? '<button type="button" class="b3-arw is-l" data-b3-arw="-1" aria-label="Previous photo">&#8249;</button><button type="button" class="b3-arw is-r" data-b3-arw="1" aria-label="Next photo">&#8250;</button>' : '')
      + (pics.length > 1 ? '<span class="b3-dots">' + pics.map(function (x, i) { return '<i' + (i ? '' : ' class="is-on"') + '></i>'; }).join('') + '</span>' : '')
      + (pr.was ? '<i class="b3-save">Save ' + money(pr.was - pr.now) + '</i>' : '') + (k.key === 'mallet' || k.key === 'blade' || k.key === 'stryker' ? '<i class="b3-fast">Selling fast</i>' : '') + (big ? '' : '<button type="button" class="b3-plus is-dark" data-b3-open="' + ki + '" aria-label="Choose ' + esc(c.name) + '"><span aria-hidden="true">+</span></button>') + '</div><div class="b3-card-bd">'
      + '<div class="b3-card-top"><h3><a href="' + esc(url) + '"' + (big ? '' : ' data-b3-open="' + ki + '"') + '>' + esc(c.name) + '</a></h3>' + (c.stars ? '<span class="b3-stars">&#9733; ' + c.stars + '</span>' : '') + '</div>'
      + '<p class="b3-price"><b>' + money(pr.now) + '</b>' + (pr.was ? ' <s>' + money(pr.was) + '</s>' : '') + (big ? '' : '<a class="b3-more" href="' + esc(url) + '" data-b3-open="' + ki + '">See details</a>') + '</p>'
      + (k.key === 'mallet' || k.key === 'blade' ? '<p class="b3-incl" style="margin:4px 0 0;font-size:13px;font-weight:600;opacity:.8">Comes with a Signature head cover</p>' : '')
      + (big && c.desc ? '<p class="b3-desc">' + esc(c.desc.replace(/\.\.\.$/, '').split(/(?<=[.!?])\s+/).slice(0, 2).join(' ')) + '</p>' : '')
      + (GIFTLINE ? '<p class="b3-giftline">' + GIFTLINE + '</p>' : '')
      + (big && PUTS.length > 1 && (k.key === 'mallet' || k.key === 'blade') ? '<p class="b3-lab">Putter</p><div class="b3-seg" role="group" aria-label="Putter">' + PUTS.map(function (pk) { return '<button type="button" data-b3-swap="' + pk + '" aria-pressed="' + (pk === k.key) + '">' + (pk === 'blade' ? 'Blade' : 'Mallet') + '</button>'; }).join('') + '</div>' : '')
      + '<p class="b3-lab">Hand</p>' + seg('Hand', hands, st.hand, ki);
    if (k.wedge) {
      var mine = k.vs.filter(function (v) { return v.hand === st.hand; });
      var grinds = ['K', 'S'].filter(function (g) { return mine.some(function (v) { return v.grind === g; }); });
      if (grinds.length > 1) html += '<p class="b3-lab">Grind <small>K: all-rounder. S: opens the face.</small></p>' + seg('Grind', grinds.map(function (g) { return [g, g + ' grind', !mine.some(function (v) { return v.grind === g && v.a; })]; }), st.grind, ki);
      var lofts = mine.filter(function (v) { return v.grind === st.grind; });
      html += '<p class="b3-lab">Loft</p><div class="b3-lofts" role="group" aria-label="Loft">' + lofts.map(function (v) {
        return '<button type="button" data-k="' + ki + '" data-set="loft" data-val="' + v.loft + '" aria-pressed="' + (v.loft === st.loft) + '"' + (v.a ? '' : ' disabled title="Sold out"') + '>' + v.loft + '&deg;</button>'; }).join('') + '</div>';
    }
    var v = pick(k), ready = v && v.a, label;
    if (k.wedge && !st.loft) label = 'Pick a loft';
    else if (!ready) label = 'Sold out in that hand';
    else label = 'Add to bag' + (k.wedge ? ' · ' + st.loft + '° ' + st.grind : '');
    html += '<button type="button" class="b3-btn b3-add" data-b3-club="' + ki + '"' + (ready ? '' : ' disabled') + '>' + label + '</button>'
      + (big ? '<p class="b3-sheet-links"><a href="' + esc(url) + '">Full details &rarr;</a><button type="button" data-b3-close>Keep shopping</button></p>' : '') + '</div></article>';
    return html;
  }
  var grid = $('[data-b3-clubs]');
  function dots(gal) { var n = Math.round(gal.scrollLeft / Math.max(1, gal.clientWidth)); var d = gal.parentNode.querySelectorAll('.b3-dots i'); for (var i = 0; i < d.length; i++) d[i].classList.toggle('is-on', i === n); }
  function wire() { $$('[data-b3-gal]', grid).forEach(function (g) { if (g._w) return; g._w = 1; g.addEventListener('scroll', function () { dots(g); }, { passive: true }); }); }
  function draw() { if (grid) { grid.innerHTML = CLUBS.map(function (k, i) { return card(k, i); }).join(''); wire(); } }
  draw();
  if (Date.now() >= Date.parse('2026-12-01T05:59:00Z')) $$('[data-b3-pre]').forEach(function (el) { el.remove(); });

  /* ---------- details sheet: photos, description and the same pickers, without leaving the deal page */
  var sheet = document.createElement('div'); sheet.className = 'b3-sheet'; sheet.hidden = true;
  sheet.innerHTML = '<div class="b3-sheet-bg" data-b3-close></div><div class="b3-sheet-pn" role="dialog" aria-modal="true" aria-label="Club details"><button type="button" class="b3-sheet-x" data-b3-close aria-label="Close">&times;</button><div data-b3-sheet-body></div></div>';
  root.appendChild(sheet);
  var sheetK = -1, lastFocus = null;
  function drawSheet(keepX) {
    var body = sheet.querySelector('[data-b3-sheet-body]'); body.innerHTML = card(CLUBS[sheetK], sheetK, true);
    var g = body.querySelector('[data-b3-gal]'); if (g) { g.scrollLeft = keepX || 0; g.addEventListener('scroll', function () { dots(g); }, { passive: true }); }
  }
  function openSheet(ki) {
    sheetK = ki; lastFocus = document.activeElement; drawSheet(0); sheet.hidden = false;
    document.documentElement.classList.add('b3-locked'); sheet.querySelector('.b3-sheet-x').focus();
  }
  function closeSheet() {
    if (sheet.hidden) return; sheet.hidden = true; sheetK = -1; PICK = null; sheet.classList.remove('is-pick'); document.documentElement.classList.remove('b3-locked');
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeSheet(); });

  /* ---------- bag: quiet add, one retry, then a normal form post so nothing is lost */
  var CLUB_TYPES = /wedge|putter|hybrid/i;
  /* Nov 17 (Cole): every add opens the bag so they see it go in. The bag script loads late, so wait for it (4s), then open. */
  function bagReady() { return new Promise(function (res) { var n = 0; (function w() { if (window.LuckyBag && LuckyBag.add) return res(true); if (++n > 40) return res(false); setTimeout(w, 100); })(); }); }
  function add(items) {
    var go = function () {
      return bagReady().then(function (has) {
        if (has) return LuckyBag.add(items, { open: true });
        return fetch('/cart/add.js', { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify({ items: items }) })
          .then(function (r) { if (!r.ok) throw r; document.dispatchEvent(new CustomEvent('cart:refresh')); if (window.LuckyBag && LuckyBag.open) LuckyBag.open(); });
      });
    };
    return go().catch(function () { return new Promise(function (res) { setTimeout(res, 1200); }).then(go); }).catch(function (e) {
      var f = document.createElement('form'); f.method = 'POST'; f.action = '/cart/add';
      items.forEach(function (it, i) { f.insertAdjacentHTML('beforeend', '<input type="hidden" name="items[' + i + '][id]" value="' + it.id + '"><input type="hidden" name="items[' + i + '][quantity]" value="' + (it.quantity || 1) + '">'); });
      document.body.appendChild(f); f.submit(); throw e;
    });
  }
  function clubsInBag() {
    return fetch('/cart.js', { headers: { Accept: 'application/json' } }).then(function (r) { return r.json(); }).then(function (c) {
      return c.items.reduce(function (n, l) { return n + (CLUB_TYPES.test(l.product_type || '') ? l.quantity : 0); }, 0); }).catch(function () { return -1; });
  }
  function toast(what) {
    var t = $('[data-b3-toast]'); if (!t) return;
    if (window.LuckyBag && LuckyBag.add) return;
    clubsInBag().then(function (n) {
      var next = !deal || n < 0 ? '' : n >= 3 ? (bfp ? 'Free wedge unlocked.' : money(T3) + ' off unlocked.') : n === 2 ? money(T2) + ' off unlocked' + (bfp ? '. Add 1 more club for a free wedge.' : '. Add 1 more club for ' + money(T3) + ' off.') : n === 1 ? 'Add 1 more club for ' + money(T2) + ' off.' : '';
      t.innerHTML = '<span><b>Added: ' + esc(what) + '</b>' + (next ? '<br>' + next : '') + '</span><button type="button" data-b3-bag>View bag</button>';
      t.hidden = false; clearTimeout(t._h); t._h = setTimeout(function () { t.hidden = true; }, 6000);
    });
  }

  var PICK = null;
  function visiblePrice(btn) {
    var card = btn.closest('.b3-ac, .bf-gc'); if (!card) return '';
    var els = card.querySelectorAll('.b3-ac-pr > span, .bf-gp');
    for (var i = 0; i < els.length; i++) if (!els[i].hidden && els[i].offsetParent !== null) return els[i].innerHTML;
    return '';
  }
  function drawPick() {
    var body = sheet.querySelector('[data-b3-sheet-body]'), P = PICK;
    body.innerHTML = '<div class="b3-pick"><div class="b3-pick-ph"><img src="' + esc(P.img) + '" alt=""></div><div class="b3-pick-bd"><h3>' + esc(P.name) + '</h3>'
      + (P.price ? '<p class="b3-pick-pr">' + P.price + '</p>' : '')
      + '<p class="b3-lab">' + (P.vs.some(function (v) { return /left|right/i.test(v.t); }) ? 'Hand' : 'Size') + '</p><div class="b3-pick-opts">'
      + P.vs.map(function (v, i) { return '<button type="button" data-b3-pv="' + i + '" aria-pressed="' + (P.sel === i) + '"' + (v.a ? '' : ' disabled title="Sold out"') + '>' + esc(v.t) + (v.a && v.q > 0 && v.q <= 5 ? '<small class="b3-pv-q">Almost gone</small>' : '') + '</button>'; }).join('')
      + '</div><button type="button" class="b3-btn b3-add" data-b3-padd' + (P.sel < 0 ? ' disabled' : '') + '>' + (P.sel < 0 ? 'Pick a ' + (P.vs.some(function (v) { return /left|right/i.test(v.t); }) ? 'hand' : 'size') : 'Add to bag') + '</button>'
      + '<p class="b3-sheet-links"><button type="button" data-b3-close>Keep shopping</button></p></div></div>';
  }
  function plus(btn) {
    var vs = []; try { vs = JSON.parse(btn.getAttribute('data-b3-plus')); } catch (x) {}
    var ok = vs.filter(function (v) { return v.a; }), name = btn.getAttribute('data-b3-name') || '';
    if (!ok.length) { btn.disabled = true; return; }
    if (vs.length === 1) {
      btn.classList.add('is-busy');
      add([{ id: ok[0].id, quantity: 1 }]).then(function () { btn.classList.remove('is-busy'); btn.classList.add('is-in'); setTimeout(function () { btn.classList.remove('is-in'); }, 1600); }, function () { btn.classList.remove('is-busy'); });
      return;
    }
    PICK = { vs: vs, name: name, img: btn.getAttribute('data-b3-img') || '', price: visiblePrice(btn), sel: -1 };
    sheetK = -1; lastFocus = btn; drawPick(); sheet.hidden = false; sheet.classList.add('is-pick');
    document.documentElement.classList.add('b3-locked'); sheet.querySelector('.b3-sheet-x').focus();
  }

  document.addEventListener('click', function (e) {
    var el;
    if ((el = e.target.closest('[data-b3-arw]'))) { e.preventDefault(); var ga = el.parentNode.querySelector('[data-b3-gal]'); if (ga) { var n = Math.round(ga.scrollLeft / Math.max(1, ga.clientWidth)) + (+el.getAttribute('data-b3-arw')), mx = ga.children.length - 1; if (n < 0) n = mx; if (n > mx) n = 0; ga.scrollTo({ left: n * ga.clientWidth, behavior: 'smooth' }); } return; }
    /* Nov 24 (Cole, like Takomo): each combo row has a + on the right that opens that club's pop-up to pick hand, grind and loft right there */
    if ((el = e.target.closest('[data-b3-row]')) && !sheet.contains(el)) { var rk = el.getAttribute('data-b3-row'), ri = -1; if (rk === 'putter') rk = PUTS.indexOf('mallet') > -1 ? 'mallet' : PUTS[0]; CLUBS.forEach(function (k, i) { if (ri < 0 && k.key === rk) ri = i; }); if (ri > -1) { e.preventDefault(); openSheet(ri); return; } }
    if ((el = e.target.closest('[data-b3-swap]')) && sheet.contains(el)) { var sk = el.getAttribute('data-b3-swap'), si = -1; CLUBS.forEach(function (k, i) { if (si < 0 && k.key === sk) si = i; }); if (si > -1) { CLUBS[si].state.hand = CLUBS[sheetK].state.hand; sheetK = si; drawSheet(0); } return; }
    if ((el = e.target.closest('[data-b3-close]')) && sheet.contains(el)) { closeSheet(); return; }
    if ((el = e.target.closest('[data-b3-plus]'))) { e.preventDefault(); plus(el); return; }
    if ((el = e.target.closest('[data-b3-pv]')) && sheet.contains(el) && PICK) { PICK.sel = +el.getAttribute('data-b3-pv'); drawPick(); return; }
    if ((el = e.target.closest('[data-b3-padd]')) && sheet.contains(el) && PICK && PICK.sel > -1) {
      var pv = PICK.vs[PICK.sel]; el.disabled = true; el.textContent = 'Adding...';
      add([{ id: pv.id, quantity: 1 }]).then(function () { closeSheet(); }, function () { el.disabled = false; el.textContent = 'Try again'; });
      return;
    }
    /* Nov 17 (Cole): a tap anywhere on a club card (not on its buttons) opens the pop-up */
    if (grid && (el = e.target.closest('.b3-card')) && grid.contains(el) && !e.target.closest('button, a.b3-more, [data-b3-gal] a') && !e.metaKey && !e.ctrlKey) {
      e.preventDefault(); openSheet(+el.getAttribute('data-k')); return;
    }
    if ((el = e.target.closest('[data-b3-open]')) && !sheet.contains(el) && !e.metaKey && !e.ctrlKey) { e.preventDefault(); openSheet(+el.getAttribute('data-b3-open')); return; }
    if ((el = e.target.closest('[data-b3-bag]'))) { if (window.LuckyBag && LuckyBag.open) LuckyBag.open(); else location.href = '/cart'; return; }
    if ((el = e.target.closest('[data-set][data-k]')) && root.contains(el)) {
      var k = CLUBS[+el.getAttribute('data-k')], key = el.getAttribute('data-set'), val = el.getAttribute('data-val');
      if (key === 'hand') { k.state.hand = val; k.state.loft = ''; HAND = val; try { localStorage.setItem('lg_hand', val); } catch (x) {} }
      else if (key === 'grind') { k.state.grind = val; k.state.loft = ''; }
      else k.state.loft = val;
      var ki2 = el.getAttribute('data-k'), old = grid.querySelector('.b3-card[data-k="' + ki2 + '"]'); if (old) { var keepX = (old.querySelector('[data-b3-gal]') || {}).scrollLeft || 0; old.outerHTML = card(k, +ki2); var nw = grid.querySelector('.b3-card[data-k="' + ki2 + '"] [data-b3-gal]'); if (nw) nw.scrollLeft = keepX; wire(); }
      if (+ki2 === sheetK) { var sg = sheet.querySelector('[data-b3-gal]'); drawSheet(sg ? sg.scrollLeft : 0); }
      return;
    }
    if ((el = e.target.closest('[data-b3-club]'))) {
      var kk = CLUBS[+el.getAttribute('data-b3-club')], v = pick(kk); if (!v || !v.a) return;
      el.disabled = true; el.textContent = 'Adding...';
      var what = kk.c.name + (kk.wedge ? ', ' + kk.state.loft + '° ' + kk.state.grind + ' grind' : '') + ', ' + (kk.state.hand === 'L' ? 'left' : 'right') + ' hand';
      add([{ id: v.id, quantity: 1 }]).then(function () { el.textContent = 'In your bag'; toast(what); if (sheet.contains(el)) setTimeout(closeSheet, 700); setTimeout(function () { el.disabled = false; el.textContent = 'Add another'; }, 1600); })
        .catch(function () { el.disabled = false; el.textContent = 'Taking you to your bag...'; });
      return;
    }
    if ((el = e.target.closest('[data-b3-add]'))) {
      var art = el.closest('.b3-ac'), sel = art && art.querySelector('[data-b3-v]'), id = +(sel ? sel.value : el.getAttribute('data-b3-add'));
      el.disabled = true; el.textContent = 'Adding...';
      add([{ id: id, quantity: 1 }]).then(function () { el.textContent = 'In your bag'; toast(el.getAttribute('data-b3-name') + (sel ? ', ' + sel.options[sel.selectedIndex].text : '')); setTimeout(function () { el.disabled = false; el.textContent = 'Add to bag'; }, 1600); })
        .catch(function () { el.disabled = false; el.textContent = 'Add to bag'; });
      return;
    }
    if ((el = e.target.closest('[data-b3-tab]'))) {
      var t = el.getAttribute('data-b3-tab');
      $$('[data-b3-tab]').forEach(function (b) { b.setAttribute('aria-selected', String(b === el)); });
      $$('[data-b3-pane]').forEach(function (p) { p.hidden = p.getAttribute('data-b3-pane') !== t; });
      var sub = $('[data-b3-sub]'); if (sub) sub.hidden = t !== 'acc_1';
      return;
    }
    if ((el = e.target.closest('[data-b3-kind]'))) {
      var kind = el.getAttribute('data-b3-kind');
      $$('[data-b3-kind]').forEach(function (b) { b.setAttribute('aria-pressed', String(b === el)); });
      $$('[data-b3-pane="acc_1"] .b3-ac').forEach(function (a) { a.hidden = !!kind && a.getAttribute('data-kind') !== kind; });
    }
  });

  /* Nov 24 (Cole): the deal bar follows you down the page; once it sticks it drops to one tight row */
  (function () {
    var bar = document.querySelector('.dbx-top'); if (!bar) return;
    var hdr = document.querySelector('.lg-hdr'), tick = 0, mark = document.createElement('i'); mark.setAttribute('aria-hidden', 'true'); mark.style.cssText = 'display:block;height:0'; bar.parentNode.insertBefore(mark, bar);
    function set() { tick = 0; var h = hdr ? hdr.getBoundingClientRect().height : 64; bar.style.setProperty('--lg-hdr-h', Math.max(0, Math.floor(h) - 1) + 'px'); bar.classList.toggle('is-stuck', mark.getBoundingClientRect().top < h - 40); }
    window.addEventListener('scroll', function () { if (!tick) tick = requestAnimationFrame(set); }, { passive: true });
    window.addEventListener('resize', set); set();
  })();

  /* ---------- email sign-up for the days between Early Black Friday and Black Friday */
  document.addEventListener('submit', function (e) {
    var f = e.target.closest && e.target.closest('[data-b3-signup]'); if (!f) return; e.preventDefault();
    var em = f.querySelector('input[type=email]').value.trim(), b = f.querySelector('button'); if (!em) return;
    b.disabled = true; b.textContent = 'Adding you...';
    fetch('https://a.klaviyo.com/client/subscriptions/?company_id=SquHGF', { method: 'POST', headers: { 'Content-Type': 'application/vnd.api+json', revision: '2025-07-15' },
      body: JSON.stringify({ data: { type: 'subscription', attributes: { custom_source: f.getAttribute('data-src'), profile: { data: { type: 'profile', attributes: { email: em, subscriptions: { email: { marketing: { consent: 'SUBSCRIBED' } } } } } } },
        relationships: { list: { data: { type: 'list', id: f.getAttribute('data-list') } } } } }) })
      .then(function (r) { if (!r.ok) throw r; f.querySelector('input').hidden = true; b.hidden = true; f.querySelector('.b3-ok').hidden = false; })
      .catch(function () { b.disabled = false; b.textContent = 'Try that again'; });
  });
})();
