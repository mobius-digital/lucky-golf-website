/* ==========================================================================
   The polo bundle (sections/lg-lucky3.liquid)
   Every card has its own size buttons: one tap puts that polo in that size
   in the bundle, a second tap takes it out. One /cart/add.js with every pick,
   then the bag drawer. Every price comes from #l3-data.tiers.
   ========================================================================== */
(function(){
  'use strict';
  var root = document.getElementById('l3'), dataEl = document.getElementById('l3-data');
  if (!root || !dataEl) return;
  var D; try { D = JSON.parse(dataEl.textContent); } catch (e) { return; }

  var $ = function(s, r){ return (r || root).querySelector(s); };
  var $$ = function(s, r){ return [].slice.call((r || root).querySelectorAll(s)); };
  var esc = function(s){ return String(s == null ? '' : s).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); };
  var money = function(c){ var n = c / 100; return '$' + (c % 100 ? n.toFixed(2) : Math.round(n)); };
  var calm = function(){ return window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches; };
  var store = { get: function(k){ try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } },
                set: function(k, v){ try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} } };
  var toast = function(m, o){ if (window.Lucky && Lucky.toast) Lucky.toast(m, o); };

  /* the site-wide 15% off pop-up (Alia) covers the picker and its code doesn't stack on the bundle: not on this page */
  var popGone = 0;
  var killPop = function(){
    var p = document.querySelector('body > [id^="alia-root"]');
    if (p) { p.remove(); popGone = Date.now(); }
    if (popGone && Date.now() - popGone < 8000 && document.body.style.overflow === 'hidden') document.body.style.overflow = '';
  };
  killPop();
  new MutationObserver(killPop).observe(document.body, { childList: true, attributes: true, attributeFilter: ['style'] });

  /* ------------------------------------------------------------ the deal */
  var T = { 1: +D.tiers['1'], 2: +D.tiers['2'], 3: +D.tiers['3'] };
  var END = Date.parse(D.end);
  var SIZES = ['S', 'M', 'L', 'XL', 'XXL', '3XL'];
  var label = function(z){ return z === 'XXL' ? '2XL' : z; };
  var normSize = function(z){ z = String(z || '').toUpperCase().replace(/\s/g, ''); if (z === '2XL') z = 'XXL'; return SIZES.indexOf(z) > -1 ? z : null; };
  var SAY = D.say || {}, MAGS = D.mags || {};
  function fill(str, x){
    x = x || {};
    return String(str || '')
      .replace(/\[p1\]/g, money(T[1])).replace(/\[p2\]/g, money(T[2])).replace(/\[p3\]/g, money(T[3]))
      .replace(/\[save2\]/g, money(T[1] * 2 - T[2])).replace(/\[save3\]/g, money(T[1] * 3 - T[3]))
      .replace(/\[each3\]/g, money(Math.floor(T[3] / 3))).replace(/\[more3\]/g, money(T[3] - T[2]))
      .replace(/\[size\]/g, x.size ? label(x.size) : '').replace(/\[n\]/g, x.n == null ? '' : x.n)
      .replace(/\[a\]/g, x.a || '').replace(/\[b\]/g, x.b || '');
  }
  /* what n polos cost on this page; must equal what the bag shows once the discounts run */
  function total(pk){
    var n = pk.length; if (!n) return 0;
    if (n > 1 && T[n]) return T[n];
    return pk.reduce(function(a, s){ var v = variant(s.h, s.z); return a + (v ? v.p : T[1]); }, 0);
  }

  /* ------------------------------------------------------------ products */
  var P = D.products || [], BY = {};
  /* the card order from the editor (so neighbouring cards never share a photo); the rest follow */
  var ORD = String(D.order || '').split(',').map(function(s){ return s.trim(); });
  P.sort(function(a, b){ var i = ORD.indexOf(a.h), j = ORD.indexOf(b.h); return (i < 0 ? 99 : i) - (j < 0 ? 99 : j); });
  P.forEach(function(p){ BY[p.h] = p; });
  var BEST = String(D.best || '').split(',').map(function(s){ return s.trim(); }).filter(function(h){ return BY[h]; });
  var NEAR = {};
  String(D.near || '').split(/\n/).forEach(function(line){
    var m = line.split(':'); if (m.length < 2) return;
    NEAR[m[0].trim()] = m[1].split(',').map(function(s){ return s.trim(); }).filter(function(h){ return BY[h]; });
  });
  function variant(h, z){ var p = BY[h]; if (!p) return null; for (var i = 0; i < p.v.length; i++) if (p.v[i].z === z) return p.v[i]; return null; }

  /* ------------------------------------------------------------ state */
  var S = { size: null, slots: [null, null, null], started: false, bagged: false };
  var saved = store.get('lg-l3b') || {};
  var qp = new URLSearchParams(location.search);
  S.size = normSize(qp.get('size')) || normSize(saved.size);
  if (Array.isArray(saved.slots)) S.slots = saved.slots.slice(0, 3).map(function(s){ return s && BY[s.h] && variant(s.h, s.z) ? s : null; });
  while (S.slots.length < 3) S.slots.push(null);
  function save(){ store.set('lg-l3b', { size: S.size, slots: S.slots }); }
  var picks = function(){ return S.slots.filter(Boolean); };
  function taken(id, except){ return S.slots.filter(function(s, i){ return s && s.id === id && i !== except; }).length; }
  function left(h, z, except){
    var v = variant(h, z); if (!v || !v.a) return 0;
    if (v.q == null) return 9;
    return Math.max(0, v.q - taken(v.id, except));
  }

  /* ------------------------------------------------------------ tracking
     Shopify's own pixels already see the /cart/add.js call; these add the
     bundle-level events the brief asked for. */
  var CUR = D.currency || 'USD';
  function track(name, data, std){
    data = data || {};
    try { if (window.Shopify && Shopify.analytics && Shopify.analytics.publish) Shopify.analytics.publish(name, data); } catch (e) {}
    try { if (window.fbq) { if (std) fbq('track', std, data.fb || {}); else fbq('trackCustom', name, data.fb || data); } } catch (e) {}
    try { if (window.gtag) gtag('event', data.ga_name || name, data.ga || data); } catch (e) {}
  }
  function start(how){ if (S.started) return; S.started = true; track('bundle_builder_start', { first: how }); }

  /* ------------------------------------------------------------ rendering */
  var cardsEl = $('[data-l3-cards]'), addBtn = $('[data-l3-add]'), tray = $('[data-l3-tray]');
  function sizeButtons(p){
    return SIZES.map(function(z){
      var v = variant(p.h, z); if (!v) return '';
      var n = taken(v.id), ok = v.a && (left(p.h, z) > 0 || n > 0);
      return '<button type="button" class="l3-z' + (n ? ' is-on' : '') + '" data-pick="' + esc(p.h) + '" data-z="' + z + '"'
        + (ok ? '' : ' disabled') + ' aria-pressed="' + (n ? 'true' : 'false') + '" aria-label="' + esc(p.t) + ', ' + label(z) + (ok ? '' : ', sold out') + '">'
        + label(z) + (n > 1 ? '<sup>&times;' + n + '</sup>' : '') + '</button>';
    }).join('');
  }
  function paintCards(){
    cardsEl.innerHTML = P.map(function(p){
      var any = p.v.some(function(v){ return v.a; });
      var inB = S.slots.filter(function(s){ return s && s.h === p.h; });
      var low = '';
      if (S.size){ var v = variant(p.h, S.size); if (v && v.a && v.q != null && v.q <= (+D.lowAt || 5)) low = fill(SAY.low, { n: v.q }) + ' in ' + label(S.size); }
      var note = inB.length ? fill(SAY.in, { size: inB.map(function(s){ return label(s.z); }).join(', ') }) : (!any ? fill(SAY.out) : low);
      return '<article class="l3-card' + (inB.length ? ' is-on' : '') + (any ? '' : ' is-out') + '">'
        + '<div class="l3-card-ph' + (p.worn ? ' has-worn' : '') + '">'
        + (p.worn ? '<img class="l3-worn" src="' + esc(p.worn) + '" alt="' + esc(p.t) + ', worn" loading="lazy" width="800" height="1000">' : '')
        + '<img class="l3-flat" src="' + esc(p.img) + '" alt="' + (p.worn ? '' : esc(p.t)) + '" loading="lazy" width="600" height="600">'
        + (inB.length ? '<span class="l3-card-n" aria-hidden="true">' + (inB.length > 1 ? '&times;' + inB.length : '<svg viewBox="0 0 24 24"><path d="M5 12l5 5 9-10"/></svg>') + '</span>' : '') + '</div>'
        + '<div class="l3-card-bd"><p class="l3-card-row"><b class="l3-card-nm">' + esc(p.nm) + '</b><span class="l3-card-pr">' + esc(fill(SAY.price)) + '</span></p>'
        + '<p class="l3-card-k">' + esc(p.k) + ' polo</p>'
        + '<div class="l3-zs" role="group" aria-label="Sizes for ' + esc(p.t) + '">' + sizeButtons(p) + '</div>'
        + '<p class="l3-card-note' + (inB.length ? ' is-in' : '') + '">' + esc(note || ' ') + '</p></div></article>';
    }).join('');
  }
  var clover = $('[data-l3-clover]');
  function paintTray(){
    var pk = picks(), n = pk.length;
    $$('[data-slot]').forEach(function(b, i){
      var s = S.slots[i], ph = $('.l3-slot-ph', b), nm = fill(SAY.slot, { n: i + 1 });
      b.classList.toggle('is-on', !!s);
      if (b._spin) return;
      if (s){ var p = BY[s.h];
        ph.innerHTML = '<img src="' + esc(p.img) + '" alt=""><span class="l3-slot-z">' + label(s.z) + '</span>';
        b.setAttribute('aria-label', nm + ': ' + p.t + ', ' + label(s.z) + '. Tap to take it out.');
      } else {
        ph.innerHTML = '<span class="l3-slot-num">' + (i + 1) + '</span>';
        b.setAttribute('aria-label', nm + ': empty');
      }
    });
    if (clover) clover.setAttribute('data-n', n);
    $('[data-l3-say]').textContent = fill(SAY['s' + n]);
    $('[data-l3-nudge]').textContent = fill(SAY['n' + n]);
    addBtn.disabled = !n;
    if (!addBtn.hasAttribute('data-done')) addBtn.textContent = fill(SAY['c' + n]);
    root.classList.toggle('has-picks', !!n);
    $$('#l3-size [data-c]').forEach(function(c){ c.classList.toggle('on', c.getAttribute('data-c') === S.size); });
  }
  /* Mags: one next step, tap does it */
  /* Mags as a floating guide was cut (Cole, Oct 17): the bundle panel already says the next step.
     Mags stays for the add toast, the free-shipping moment in the bag and the sign-off. */
  function guide(){
    if (window.Lucky && Lucky.guide && Lucky.guide.hide) Lucky.guide.hide();
    return;
    if (!window.Lucky || !Lucky.guide || over()) return;
    /* not over the hero: Mags waits until the polos are on screen (or something's picked) */
    if (!root.classList.contains('tray-on') && !picks().length && !S.bagged) { Lucky.guide.hide(); return; }
    /* phones: the bundle bar already says the next step, and Mags would sit on its button */
    if (matchMedia('(max-width:989px)').matches) { Lucky.guide.hide(); return; }
    var n = picks().length, rack = function(){ var c = $('#build'); if (c) c.scrollIntoView({ behavior: calm() ? 'auto' : 'smooth', block: 'start' }); };
    if (S.bagged && !n) Lucky.guide.say(fill(MAGS.bagged), '/checkout');
    else if (n < 3) Lucky.guide.say(fill(MAGS['m' + n]), rack);
    else Lucky.guide.say(fill(MAGS.m3), add);
  }
  function paint(){ paintCards(); paintTray(); save(); guide(); }

  /* ------------------------------------------------------------ actions */
  function toggle(h, z){
    var v = variant(h, z); if (!v) return;
    S.size = z;
    /* tapping a size that's already in the bundle takes the last one of it out */
    for (var j = 2; j >= 0; j--) if (S.slots[j] && S.slots[j].id === v.id) { S.slots[j] = null; paint(); return; }
    var i = S.slots.indexOf(null);
    if (i < 0) { toast(fill(SAY.full)); bump(); paint(); return; }
    if (left(h, z) < 1) { toast(fill(SAY.short, { size: z })); return; }
    S.slots[i] = { h: h, z: z, id: v.id }; S.bagged = false;
    start(h);
    paint(); bump(i);
  }
  function drop(i){ if (!S.slots[i]) return; S.slots[i] = null; paint(); }
  function bump(i){
    var el = i == null ? $('[data-l3-slots]') : $$('[data-slot]')[i]; if (!el || calm()) return;
    el.classList.remove('is-bump'); void el.offsetWidth; el.classList.add('is-bump');
  }

  /* Feeling lucky: three different prints in stock in one size, leaning on the bestsellers */
  var spinning = false, ask = $('[data-l3-ask]');
  function spin(z){
    if (spinning) return;
    z = normSize(z) || S.size;
    if (!z){ ask.hidden = false; var f = $('button', ask); if (f) f.focus(); return; }
    ask.hidden = true; S.size = z;
    var pool = P.filter(function(p){ return left(p.h, z) > 0; }).map(function(p){ return p.h; });
    if (!pool.length) { toast(fill(SAY.short, { size: z })); return; }
    var out = [], best = BEST.filter(function(h){ return pool.indexOf(h) > -1; });
    while (out.length < Math.min(3, pool.length)){
      var from = best.filter(function(h){ return out.indexOf(h) < 0; });
      if (!from.length || Math.random() > 0.65) from = pool.filter(function(h){ return out.indexOf(h) < 0; });
      out.push(from[Math.floor(Math.random() * from.length)]);
    }
    track('feeling_lucky_spin', { size: z, picks: out.join(',') });
    var done = function(){
      S.slots = [0, 1, 2].map(function(i){ var h = out[i]; return h ? { h: h, z: z, id: variant(h, z).id } : null; });
      start('spin'); S.bagged = false;
      spinning = false; root.classList.remove('is-spinning');
      $$('[data-slot]').forEach(function(b){ b._spin = false; });
      paint(); bump(); showTray();
    };
    showTray();
    if (calm()) { done(); return; }
    spinning = true; root.classList.add('is-spinning');
    var slots = $$('[data-slot]'), t0 = Date.now(), stops = [700, 950, 1200];
    slots.forEach(function(b){ b._spin = true; });
    (function tick(){
      var t = Date.now() - t0;
      slots.forEach(function(b, i){
        if (t > stops[i]) { if (b._spin && out[i]) { b._spin = false; $('.l3-slot-ph', b).innerHTML = '<img src="' + esc(BY[out[i]].img) + '" alt="">'; b.classList.add('is-on'); } return; }
        $('.l3-slot-ph', b).innerHTML = '<img src="' + esc(BY[pool[Math.floor(Math.random() * pool.length)]].img) + '" alt="">';
      });
      if (t < stops[2] + 80) setTimeout(tick, 85); else done();
    })();
  }
  /* on phones the bundle bar is what changed: make sure it shows */
  function showTray(){
    if (matchMedia('(min-width:990px)').matches) { if (tray) tray.scrollIntoView({ behavior: calm() ? 'auto' : 'smooth', block: 'nearest' }); return; }
    root.classList.add('tray-on');
  }

  /* a ready-made set in one size, swapping anything that's sold out */
  function combo(slug, z){
    var el = $('[data-combo="' + slug + '"]') || $('[data-combo="the-' + slug + '"]');
    z = normSize(z); if (!el || !z) return;
    S.size = z;
    var want = el.getAttribute('data-handles').split(',').map(function(s){ return s.trim(); }).filter(function(h){ return BY[h]; });
    var got = [], notes = [];
    want.forEach(function(h){
      var use = left(h, z) > 0 && got.indexOf(h) < 0 ? h : null;
      if (!use){
        var ok = function(x){ return x !== h && got.indexOf(x) < 0 && want.indexOf(x) < 0 && left(x, z) > 0; };
        var alts = (NEAR[h] || []).concat(P.filter(function(p){ return p.k === BY[h].k; }).map(function(p){ return p.h; }), P.map(function(p){ return p.h; }));
        for (var i = 0; i < alts.length; i++) if (ok(alts[i])) { use = alts[i]; break; }
        if (use) notes.push(fill(SAY.swap, { a: BY[h].nm, b: BY[use].nm, size: z }));
      }
      if (use) got.push(use);
    });
    S.slots = [null, null, null];
    got.slice(0, 3).forEach(function(h, i){ S.slots[i] = { h: h, z: z, id: variant(h, z).id }; });
    if (got.length) start('combo:' + slug);
    S.bagged = false;
    paint(); bump(); showTray();
    if (notes.length) toast(notes.join(' '));
  }

  /* one add with every pick, then the bag drawer (the theme's own) */
  function add(){
    var pk = picks(); if (!pk.length) return;
    var props = { _bundle: D.tag || 'Lucky 3' }, merged = {};
    pk.forEach(function(s){ merged[s.id] = (merged[s.id] || 0) + 1; });
    var items = Object.keys(merged).map(function(id){ return { id: +id, quantity: merged[id], properties: props }; });
    var value = total(pk) / 100;
    addBtn.setAttribute('data-busy', ''); addBtn.disabled = true;
    var go = window.LuckyBag && LuckyBag.add ? LuckyBag.add(items) : fetch('/cart/add.js', { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify({ items: items }) })
      .then(function(r){ if (!r.ok) throw r; location.href = '/cart'; });
    go.then(function(){
      track('lucky3_add_to_cart', {
        fb: { value: value, currency: CUR, content_type: 'product', content_ids: pk.map(function(s){ return String(s.id); }), num_items: pk.length, content_name: 'Lucky 3' },
        ga_name: 'add_to_cart',
        ga: { currency: CUR, value: value, items: pk.map(function(s){ return { item_id: String(s.id), item_name: BY[s.h].t, item_variant: label(s.z), price: value / pk.length, quantity: 1 }; }) },
        count: pk.length, value: value
      }, 'AddToCart');
      S.slots = [null, null, null]; S.started = false; S.bagged = true;
      toast(fill(MAGS.added), { mags: true });
      addBtn.removeAttribute('data-busy'); addBtn.setAttribute('data-done', ''); addBtn.textContent = fill(SAY.added);
      paint();
      setTimeout(function(){ addBtn.removeAttribute('data-done'); paint(); }, 2000);
    }).catch(function(){
      addBtn.removeAttribute('data-busy'); paintTray();
      refreshStock();
    });
  }

  /* ------------------------------------------------------------ events */
  root.addEventListener('click', function(e){
    var t;
    if (t = e.target.closest('[data-pick]')) { toggle(t.getAttribute('data-pick'), t.getAttribute('data-z')); return; }
    if (t = e.target.closest('[data-l3-ask] [data-z]')) { spin(t.getAttribute('data-z')); return; }
    if (t = e.target.closest('[data-l3-combo] [data-z]')) { combo(t.closest('[data-l3-combo]').getAttribute('data-l3-combo'), t.getAttribute('data-z')); return; }
    if (t = e.target.closest('[data-slot]')) { if (!spinning) drop(+t.getAttribute('data-slot')); return; }
    if (t = e.target.closest('[data-l3-spin]')) { spin(); return; }
    if (t = e.target.closest('[data-l3-add]')) { add(); return; }
    if (t = e.target.closest('[data-l3-go]')) {
      e.preventDefault();
      var dest = $('#build'); if (dest) dest.scrollIntoView({ behavior: calm() ? 'auto' : 'smooth', block: 'start' });
    }
  });

  /* ------------------------------------------------------------ the size chart sheet */
  var sheet = $('#l3-size');
  function sheetOpen(o){ if (!sheet) return; sheet.hidden = !o; document.documentElement.classList.toggle('l3-lock', o); if (o){ var x = $('.l3-sheet-x', sheet); if (x) x.focus({ preventScroll: true }); } }
  document.addEventListener('click', function(e){
    if (e.target.closest('[data-l3-size-open]')) { e.preventDefault(); sheetOpen(true); return; }
    if (e.target.closest('[data-l3-size-close]')) { sheetOpen(false); return; }
    var u = e.target.closest('[data-l3-unit]'); if (!u) return;
    var unit = u.getAttribute('data-l3-unit');
    $$('[data-l3-unit]', sheet).forEach(function(b){ b.setAttribute('aria-pressed', String(b === u)); });
    $$('td[data-in]', sheet).forEach(function(td){ td.textContent = td.getAttribute('data-' + unit); });
  });
  document.addEventListener('keydown', function(e){ if (e.key === 'Escape' && sheet && !sheet.hidden) sheetOpen(false); });

  /* ------------------------------------------------------------ the bundle bar on phones
     fixed to the bottom while the picker or the sets are on screen */
  if (tray && 'IntersectionObserver' in window){
    var seen = {};
    var io = new IntersectionObserver(function(es){
      es.forEach(function(x){ seen[x.target.id] = x.isIntersecting; });
      root.classList.toggle('tray-on', Object.keys(seen).some(function(k){ return seen[k]; }));
      guide();
    }, { rootMargin: '0px 0px -30% 0px' });
    ['build', 'lockers'].forEach(function(id){ var el = document.getElementById(id); if (el) io.observe(el); });
  } else root.classList.add('tray-on');

  /* ------------------------------------------------------------ the clock */
  function over(){ return END && Date.now() >= END; }
  function clock(){
    if (over()){ root.classList.add('is-over'); $$('[data-l3-live]').forEach(function(el){ el.hidden = true; }); $('[data-l3-over]').hidden = false; $$('[data-l3-clock]').forEach(function(el){ el.hidden = true; }); return false; }
    var ms = END - Date.now(), two = function(n){ return (n < 10 ? '0' : '') + n; };
    var d = Math.floor(ms / 864e5), h = Math.floor(ms / 36e5) % 24, m = Math.floor(ms / 6e4) % 60, sec = Math.floor(ms / 1e3) % 60;
    $$('[data-l3-clock]').forEach(function(el){
      el.hidden = !END;
      $('[data-l3-d]', el).textContent = d; $('[data-l3-h]', el).textContent = two(h);
      $('[data-l3-m]', el).textContent = two(m); $('[data-l3-s]', el).textContent = two(sec);
      el.setAttribute('aria-label', 'Ends in ' + d + ' days ' + h + ' hours ' + m + ' minutes');
    });
    return true;
  }
  if (END && clock()) (function loop(){ setTimeout(function(){ if (clock()) loop(); }, 1000); })();

  /* ------------------------------------------------------------ live stock
     the page was rendered with stock baked in; re-read availability so a
     sell-out since then never gets picked */
  function refreshStock(){
    return Promise.all(P.map(function(p){
      return fetch('/products/' + p.h + '.js', { headers: { 'Accept': 'application/json' } }).then(function(r){ return r.ok ? r.json() : null; }).then(function(j){
        if (!j) return;
        (j.variants || []).forEach(function(jv){ p.v.forEach(function(v){ if (v.id === jv.id){ v.a = !!jv.available; v.p = jv.price; if (!v.a) v.q = 0; } }); });
      }).catch(function(){});
    })).then(function(){
      S.slots = S.slots.map(function(s, i){ return s && left(s.h, s.z, i) > 0 ? s : null; });
      paint();
    });
  }
  var idle = window.requestIdleCallback || function(fn){ setTimeout(fn, 1200); };
  idle(refreshStock);

  /* ------------------------------------------------------------ reviews: verbatim, polos only, live from Judge.me */
  var rv = $('[data-l3-reviews]');
  function reviews(){
    var shop = D.shop, star = function(n){ return '<span class="lg-stars" aria-label="' + n + ' out of 5">' + [1, 2, 3, 4, 5].map(function(i){ return '<svg viewBox="0 0 20 20" aria-hidden="true"' + (i > n ? ' style="opacity:.25"' : '') + '><path d="M10 1.5l2.6 5.6 6.1.7-4.5 4.2 1.2 6L10 15l-5.4 3 1.2-6L1.3 7.8l6.1-.7z"/></svg>'; }).join('') + '</span>'; };
    var strip = function(h){ var d = document.createElement('div'); d.innerHTML = h || ''; return (d.textContent || '').replace(/\s+/g, ' ').trim(); };
    /* a review on a polo that talks about clubs (or another brand) is about something else */
    var offTopic = /\b(club|clubs|wedge|putter|driver|iron|titleist|callaway|taylor ?made|ping|cobra|mizuno|cleveland|vokey)\b/i;
    Promise.all(P.map(function(p){
      var u = 'https://judge.me/reviews/reviews_for_widget?platform=shopify&per_page=10&url=' + shop + '&shop_domain=' + shop + '&product_id=' + p.id + '&page=1&sort_by=rating&sort_dir=desc';
      return fetch(u).then(function(r){ return r.ok ? r.json() : { reviews: [] }; }).then(function(d){ return (d.reviews || []).map(function(r){ return { r: r.rating, t: r.title, q: strip(r.body_html), n: r.reviewer_name || 'Anonymous', p: p.nm, v: r.verified_buyer }; }); }).catch(function(){ return []; });
    })).then(function(all){
      var list = [].concat.apply([], all).filter(function(r){ return r.r >= 4 && r.q.length >= 18 && !offTopic.test(r.q + ' ' + (r.t || '')); })
        .sort(function(a, b){ return (b.r - a.r) || (b.q.length - a.q.length); }).slice(0, 4);
      if (list.length < 3) return;
      $('[data-l3-rqs]').innerHTML = list.map(function(r){
        return '<figure class="rq">' + star(r.r) + '<blockquote>&ldquo;' + esc(r.q) + '&rdquo;</blockquote><figcaption><b>' + esc(r.n) + '</b> · ' + esc(r.p) + (r.v ? ' · Verified buyer' : '') + '</figcaption></figure>';
      }).join('');
      rv.hidden = false;
    });
  }
  if (rv){
    if ('IntersectionObserver' in window){ var ro = new IntersectionObserver(function(es){ if (es[0].isIntersecting){ ro.disconnect(); reviews(); } }, { rootMargin: '600px 0px' }); ro.observe($('#fit') || rv); }
    else reviews();
  }

  /* ------------------------------------------------------------ the bag: close the gap to free shipping
     A block at the top of the bag drawer, on this page only. It works out what
     gets them over the free-shipping line with the least overshoot: a hat, a
     hat and a clover grip, or a grip. One tap adds; the block updates; when
     they're over the line it says so and Mags pops up once. */
  var GW = D.gap || {}, FREE = Math.round((+(window.LG || {}).freeShipping || 195) * 100);
  var GD = { hats: null, grips: null }, cheered = false;
  var CLOVER = (root.querySelector('.l3-clover-svg') || {}).outerHTML || '';
  function gapLoad(){
    if (GD.hats) return Promise.resolve();
    var hats = fetch('/collections/' + (GW.hats_col || 'hats') + '/products.json?limit=30').then(function(r){ return r.json(); }).then(function(d){
      var CUT = (window.LG || {}).cutouts || {};
      GD.hats = (d.products || []).map(function(p){ var v = p.variants[0]; return { h: p.handle, t: p.title, id: v.id, a: v.available, p: Math.round(parseFloat(v.price) * 100), img: CUT[p.handle] || ((p.images[0] || {}).src || '') }; }).filter(function(x){ return x.a; });
    }).catch(function(){ GD.hats = []; });
    var grips = Promise.all(''.split(',').map(function(h){ h = h.trim(); if (!h) return null;
      return fetch('/products/' + h + '.js').then(function(r){ return r.ok ? r.json() : null; }).then(function(p){
        if (!p) return null; var v = (p.variants || []).filter(function(x){ return x.available; }).sort(function(a, b){ return a.price - b.price; })[0];
        return v ? { h: p.handle, t: p.title, id: v.id, p: v.price, img: p.featured_image || '' } : null; }).catch(function(){ return null; }); }))
      .then(function(r){ GD.grips = r.filter(Boolean); });
    return Promise.all([hats, grips]);
  }
  function gapRow(list, label){
    if (!list || !list.length) return '';
    return '<div class="l3-gap-row"><p class="l3-gap-l">' + esc(label) + '</p><div class="l3-gap-items">' + list.map(function(x){
      return '<button type="button" class="l3-gap-it" data-gap-add="' + x.id + '" aria-label="Add ' + esc(x.t) + ', ' + money(x.p) + '"><span class="l3-gap-ph">' + (x.img ? '<img src="' + esc(x.img + (x.img.indexOf('?') > -1 ? '&' : '?') + 'width=160') + '" alt="" loading="lazy">' : '') + '</span><span class="l3-gap-pr">+' + money(x.p) + '</span></button>';
    }).join('') + '</div></div>';
  }
  function gapPaint(c){
    var cd = document.getElementById('cd'); if (!cd || !c) return;
    var host = document.getElementById('l3-gap');
    if (!host){ var body = cd.querySelector('.cd-body'); if (!body) return; host = document.createElement('div'); host.id = 'l3-gap'; host.className = 'l3-gap'; body.insertBefore(host, body.firstChild); }
    var lines = (c.items || []).filter(function(l){ return l.handle !== 'free-returns-package-protection' && !(l.properties && l.properties._lucky_gift); });
    var paid = lines.reduce(function(a, l){ return a + l.final_line_price; }, 0);
    if (!lines.length){ host.hidden = true; return; }
    var gap = FREE - paid, HAT = GD.hats && GD.hats.length ? GD.hats[0].p : 2900;
    var polos = lines.filter(function(l){ return BY[l.handle]; }).reduce(function(a, l){ return a + l.quantity; }, 0);
    var g = function(t){ return fill(String(t || '').replace(/\[gap\]/g, money(Math.max(0, gap)))); };
    if (gap <= 0){
      host.className = 'l3-gap is-done';
      host.innerHTML = '<p class="l3-gap-hd"><span class="l3-gap-cl">' + CLOVER + '</span>' + esc(g(GW.done)) + '</p>';
      host.hidden = false;
      if (!cheered && host.getAttribute('data-was') === 'short'){ cheered = true; toast(g(GW.cheer), { mags: true }); }
      host.setAttribute('data-was', 'done'); return;
    }
    host.setAttribute('data-was', 'short'); host.className = 'l3-gap';
    var say, rows = '';
    /* hats only (Cole, Oct 17: nobody wants just a grip): one hat, two hats, or the third polo first */
    if (gap <= HAT){ say = GW.hat_line; rows = gapRow(GD.hats, GW.hat_label); }
    else if (gap <= HAT * 2){ say = GW.both_line; rows = gapRow(GD.hats, GW.hat_label); }
    else if (polos && polos < 3 && !over()){ say = GW.third_line; rows = '<button type="button" class="lg-btn-line lg-btn-sm l3-gap-third" data-gap-third>' + esc(g(GW.third_btn)) + '</button>' + gapRow(GD.hats, GW.hat_label); }
    else { say = GW.hats_line; rows = gapRow(GD.hats, GW.hat_label); }
    host.innerHTML = '<p class="l3-gap-hd"><b>' + esc(g(GW.head)) + '</b> ' + esc(g(say)) + '</p>' + rows;
    host.hidden = false;
  }
  document.addEventListener('click', function(e){
    var t = e.target.closest('[data-gap-add]');
    if (t){ t.setAttribute('aria-busy', 'true');
      track('lucky3_gap_add', { id: t.getAttribute('data-gap-add') });
      var go = window.LuckyBag && LuckyBag.add ? LuckyBag.add([{ id: +t.getAttribute('data-gap-add'), quantity: 1, properties: { _lucky3: 'free-ship add-on' } }], { open: true }) : Promise.resolve();
      go.catch(function(){}).then(function(){ t.removeAttribute('aria-busy'); }); return; }
    if (e.target.closest('[data-gap-third]')){ if (window.LuckyBag) LuckyBag.close(); var b = $('#build'); if (b) b.scrollIntoView({ behavior: calm() ? 'auto' : 'smooth', block: 'start' }); }
  });
  /* lucky-site.js (the bag) loads after this file, so hook it once the page is parsed */
  document.addEventListener('DOMContentLoaded', function(){
    if (!window.LuckyBag) return;
    gapLoad().then(function(){ gapPaint(LuckyBag.cart()); });
    LuckyBag.onChange(function(c){ if (GD.hats) gapPaint(c); });
  });

  /* ------------------------------------------------------------ go */
  track('ViewContent', { fb: { content_name: 'Lucky 3', content_type: 'product_group', value: T[3] / 100, currency: CUR }, ga_name: 'view_promotion', ga: { promotion_name: 'Lucky 3', creative_name: 'lucky-3' } }, 'ViewContent');
  paint();
  /* email deep links: ?combo=x&size=L fills that set, ?size=L remembers the size and jumps to the polos */
  var cq = qp.get('combo');
  var deep = function(){
    if (over()) return;
    if (cq && S.size) combo(cq.toLowerCase(), S.size);
    else if (cq) { var c = $('#lockers'); if (c) c.scrollIntoView({ block: 'start' }); }
    else if (qp.get('size')) { var b = $('#build'); if (b) b.scrollIntoView({ block: 'start' }); }
  };
  if (cq || qp.get('size')){ if (document.readyState === 'complete') setTimeout(deep, 50); else window.addEventListener('load', function(){ setTimeout(deep, 50); }); }
})();
