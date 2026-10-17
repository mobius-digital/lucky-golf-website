/* ==========================================================================
   Pick Your Lucky 3 · the polo bundle builder (sections/lg-lucky3.liquid)
   Size first, three hangers, one /cart/add.js with every pick, then the bag
   drawer. Every price comes from #l3-data.tiers (set in the theme editor).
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
  var toast = function(m){ if (window.Lucky && Lucky.toast) Lucky.toast(m); };

  /* the site-wide 15% off pop-up (Alia) covers the builder and its code doesn't stack on the bundle: not on this page */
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
  var SAY = D.say || {};
  function fill(str, x){
    x = x || {};
    var save2 = T[1] * 2 - T[2], save3 = T[1] * 3 - T[3];
    return String(str || '')
      .replace(/\[p1\]/g, money(T[1])).replace(/\[p2\]/g, money(T[2])).replace(/\[p3\]/g, money(T[3]))
      .replace(/\[save2\]/g, money(save2)).replace(/\[save3\]/g, money(save3))
      .replace(/\[each3\]/g, money(Math.floor(T[3] / 3))).replace(/\[more3\]/g, money(T[3] - T[2]))
      .replace(/\[size\]/g, x.size ? label(x.size) : '').replace(/\[n\]/g, x.n == null ? '' : x.n)
      .replace(/\[a\]/g, x.a || '').replace(/\[b\]/g, x.b || '');
  }
  /* what n polos cost on this page; must equal what checkout shows */
  function total(picks){
    var n = picks.length; if (!n) return 0;
    if (T[n] && n > 1) return T[n];
    return picks.reduce(function(a, s){ var v = variant(s.h, s.z); return a + (v ? v.p : T[1]); }, 0);
  }

  /* ------------------------------------------------------------ products */
  var P = D.products || [], BY = {};
  P.forEach(function(p){ BY[p.h] = p; });
  var BEST = String(D.best || '').split(',').map(function(s){ return s.trim(); }).filter(function(h){ return BY[h]; });
  var NEAR = {};
  String(D.near || '').split(/\n/).forEach(function(line){
    var m = line.split(':'); if (m.length < 2) return;
    NEAR[m[0].trim()] = m[1].split(',').map(function(s){ return s.trim(); }).filter(function(h){ return BY[h]; });
  });
  function variant(h, z){ var p = BY[h]; if (!p) return null; for (var i = 0; i < p.v.length; i++) if (p.v[i].z === z) return p.v[i]; return null; }

  /* ------------------------------------------------------------ state */
  var S = { size: null, buddy: false, slots: [null, null, null], started: false };
  var saved = store.get('lg-l3') || {};
  S.buddy = !!saved.buddy;
  var qp = new URLSearchParams(location.search);
  S.size = normSize(qp.get('size')) || normSize(saved.size);
  if (Array.isArray(saved.slots)) S.slots = saved.slots.slice(0, 3).map(function(s){ return s && BY[s.h] && variant(s.h, s.z) ? s : null; });
  while (S.slots.length < 3) S.slots.push(null);
  function save(){ store.set('lg-l3', { size: S.size, buddy: S.buddy, slots: S.slots }); }
  var picks = function(){ return S.slots.filter(Boolean); };
  function taken(id, except){ return S.slots.filter(function(s, i){ return s && s.id === id && i !== except; }).length; }
  /* how many more of this one we can hang: null qty = Shopify doesn't track it */
  function left(h, z, except){
    var v = variant(h, z); if (!v || !v.a) return 0;
    if (v.q == null) return 9;
    return Math.max(0, v.q - taken(v.id, except));
  }

  /* ------------------------------------------------------------ tracking
     Shopify's own pixels already see the /cart/add.js call; these add the
     bundle-level events the brief asked for. */
  function track(name, data, std){
    data = data || {};
    try { if (window.Shopify && Shopify.analytics && Shopify.analytics.publish) Shopify.analytics.publish(name, data); } catch (e) {}
    try { if (window.fbq) { if (std) fbq('track', std, data.fb || {}); else fbq('trackCustom', name, data.fb || data); } } catch (e) {}
    try { if (window.gtag) gtag('event', data.ga_name || name, data.ga || data); } catch (e) {}
  }
  var CUR = D.currency || 'USD';

  /* ------------------------------------------------------------ rendering */
  var cardsEl = $('[data-l3-cards]'), waitEl = $('[data-l3-wait]'), goneEl = $('[data-l3-gone]');
  var spinBtn = $('[data-l3-spin]'), addBtn = $('[data-l3-add]');
  function paintSizes(){
    $$('[data-size]').forEach(function(b){
      var z = b.getAttribute('data-size'), any = P.some(function(p){ return left(p.h, z) > 0 || taken((variant(p.h, z) || {}).id) > 0; });
      b.setAttribute('aria-pressed', String(z === S.size));
      if (any) b.removeAttribute('data-dead'); else b.setAttribute('data-dead', '');
    });
    var bd = $('[data-l3-buddy]'); if (bd) bd.checked = S.buddy;
    $$('.l3-tbl [data-c]').forEach(function(c){ c.classList.toggle('on', c.getAttribute('data-c') === S.size); });
  }
  function paintCards(){
    if (!S.size){ cardsEl.hidden = true; waitEl.hidden = false; goneEl.hidden = true; spinBtn.disabled = true; return; }
    waitEl.hidden = true; cardsEl.hidden = false; spinBtn.disabled = false;
    var on = P.filter(function(p){ var v = variant(p.h, S.size); return v && v.a; });
    var off = P.length - on.length;
    cardsEl.innerHTML = on.map(function(p){
      var v = variant(p.h, S.size), n = taken(v.id), rest = left(p.h, S.size);
      var low = v.q != null && v.q <= (+D.lowAt || 5) ? fill(SAY.low, { n: v.q, size: S.size }) : '';
      return '<button type="button" class="l3-card' + (n ? ' is-on' : '') + (rest ? '' : ' is-max') + '" data-pick="' + esc(p.h) + '" aria-label="Hang ' + esc(p.t) + ', ' + label(S.size) + (n ? ', on ' + n + ' hanger' + (n > 1 ? 's' : '') : '') + '">'
        + '<span class="l3-card-ph"><img src="' + esc(p.img) + '" alt="" loading="lazy" width="600" height="600">'
        + (n ? '<span class="l3-card-n" aria-hidden="true">' + (n > 1 ? '&times;' + n : '<svg viewBox="0 0 24 24"><path d="M5 12l5 5 9-10"/></svg>') + '</span>' : '') + '</span>'
        + '<span class="l3-card-bd"><b class="l3-card-nm">' + esc(p.nm) + '</b><span class="lg-tag">' + esc(p.k) + '</span>'
        + (low ? '<span class="l3-low">' + esc(low) + '</span>' : '') + '</span></button>';
    }).join('');
    goneEl.hidden = !off; goneEl.textContent = off ? fill(SAY.gone, { n: off, size: S.size }) : '';
  }
  var clover = $('[data-l3-clover]');
  function paintTray(){
    var pk = picks(), n = pk.length;
    $$('[data-slot]').forEach(function(b, i){
      var s = S.slots[i], ph = $('.l3-slot-ph', b), nm = $('.l3-slot-l', b).textContent;
      b.classList.toggle('is-on', !!s);
      if (s){ var p = BY[s.h];
        ph.innerHTML = '<img src="' + esc(p.img) + '" alt="">' + (S.buddy || s.z !== S.size ? '<span class="l3-slot-z">' + label(s.z) + '</span>' : '');
        b.setAttribute('aria-label', nm + ': ' + p.t + ', ' + label(s.z) + '. Tap to take it off.');
      } else if (!b._spin){
        ph.innerHTML = '<svg viewBox="0 0 120 50" aria-hidden="true"><path d="M60 22 V14 a7 7 0 1 1 7 -7" fill="none"/><path d="M60 22 L6 44 H114 Z" fill="none"/></svg>';
        b.setAttribute('aria-label', nm + ': empty');
      }
    });
    if (clover){ clover.setAttribute('data-n', n); }
    $('[data-l3-say]').textContent = fill(SAY['s' + n]);
    $('[data-l3-nudge]').textContent = fill(SAY['n' + n]);
    addBtn.disabled = !n;
    if (!addBtn.hasAttribute('data-done')) addBtn.textContent = fill(SAY['c' + n]);
    root.classList.toggle('has-picks', !!n);
  }
  /* Mags: one next step, tap does it (size, then the rack, then the bag) */
  var MAGS = D.mags || {};
  function guide(){
    if (!window.Lucky || !Lucky.guide || over()) return;
    var n = picks().length, rack = function(){ var c = $('#build .l3-pick'); if (c) c.scrollIntoView({ behavior: calm() ? 'auto' : 'smooth', block: 'start' }); };
    if (S.bagged && !n) Lucky.guide.say(fill(MAGS.bagged), '/checkout');
    else if (!S.size) Lucky.guide.say(fill(MAGS.size), function(){ needSize(); });
    else if (n < 3) Lucky.guide.say(fill(MAGS['m' + n]), rack);
    else Lucky.guide.say(fill(MAGS.m3), add);
  }
  function paint(){ paintSizes(); paintCards(); paintTray(); save(); guide(); }

  /* ------------------------------------------------------------ actions */
  function setSize(z, quiet){
    z = normSize(z); if (!z) return;
    var was = S.size; S.size = z;
    if (!S.buddy && was && was !== z){
      S.slots = S.slots.map(function(s, i){
        if (!s) return s;
        var v = variant(s.h, z);
        if (v && left(s.h, z, i) > 0) return { h: s.h, z: z, id: v.id };
        toast(fill(SAY.moved, { a: BY[s.h].nm, size: z })); return null;
      });
    }
    paint();
    if (!quiet && pending){ var c = pending; pending = null; combo(c); }
  }
  function pick(h){
    if (!S.size) { needSize(); return; }
    var i = S.slots.indexOf(null);
    if (i < 0) { toast(fill(SAY.full)); bump(); return; }
    var v = variant(h, S.size);
    if (!v || left(h, S.size) < 1) { toast(fill(SAY.short, { size: S.size })); return; }
    S.slots[i] = { h: h, z: S.size, id: v.id }; S.bagged = false;
    if (!S.started){ S.started = true; track('bundle_builder_start', { size: S.size, first: h }); }
    paint(); bump(i);
  }
  function drop(i){ if (!S.slots[i]) return; S.slots[i] = null; paint(); }
  function bump(i){
    var el = i == null ? $('[data-l3-slots]') : $$('[data-slot]')[i]; if (!el || calm()) return;
    el.classList.remove('is-bump'); void el.offsetWidth; el.classList.add('is-bump');
  }
  function needSize(){
    toast(fill(SAY.pickSize));
    var z = $('#size'); if (z) z.scrollIntoView({ behavior: calm() ? 'auto' : 'smooth', block: 'center' });
    var c = $('[data-l3-sizes]'); if (c && !calm()){ c.classList.remove('is-nag'); void c.offsetWidth; c.classList.add('is-nag'); }
  }

  /* Feeling Lucky: three different prints in stock in their size, leaning on the bestsellers */
  var spinning = false;
  function spin(){
    if (!S.size){ needSize(); return; }
    if (spinning) return;
    var pool = P.filter(function(p){ var v = variant(p.h, S.size); return v && v.a && (v.q == null || v.q > 0); }).map(function(p){ return p.h; });
    if (!pool.length) return;
    var out = [], best = BEST.filter(function(h){ return pool.indexOf(h) > -1; });
    while (out.length < Math.min(3, pool.length)){
      var from = best.filter(function(h){ return out.indexOf(h) < 0; });
      if (!from.length || Math.random() > 0.65) from = pool.filter(function(h){ return out.indexOf(h) < 0; });
      out.push(from[Math.floor(Math.random() * from.length)]);
    }
    track('feeling_lucky_spin', { size: S.size, picks: out.join(',') });
    var done = function(){
      S.slots = [0, 1, 2].map(function(i){ var h = out[i]; return h ? { h: h, z: S.size, id: variant(h, S.size).id } : null; });
      if (!S.started){ S.started = true; track('bundle_builder_start', { size: S.size, first: 'spin' }); }
      spinning = false; root.classList.remove('is-spinning');
      $$('[data-slot]').forEach(function(b){ b._spin = false; });
      paint(); bump();
    };
    if (calm()) { done(); return; }
    spinning = true; root.classList.add('is-spinning');
    var slots = $$('[data-slot]'), t0 = Date.now(), stops = [700, 950, 1200];
    slots.forEach(function(b){ b._spin = true; });
    (function tick(){
      var t = Date.now() - t0;
      slots.forEach(function(b, i){
        if (t > stops[i]) { if (b._spin && out[i]) { b._spin = false; $('.l3-slot-ph', b).innerHTML = '<img src="' + esc(BY[out[i]].img) + '" alt="">'; b.classList.add('is-on'); } return; }
        var h = pool[Math.floor(Math.random() * pool.length)];
        $('.l3-slot-ph', b).innerHTML = '<img src="' + esc(BY[h].img) + '" alt="">';
      });
      if (t < stops[2] + 80) setTimeout(tick, 85); else done();
    })();
  }

  /* a ready-made locker, in the chosen size, swapping anything that's out */
  var pending = null;
  function combo(slug){
    var el = $('[data-combo="' + slug + '"]') || $('[data-combo="the-' + slug + '"]');
    if (!el) return;
    if (!S.size){ pending = slug; needSize(); return; }
    var want = el.getAttribute('data-handles').split(',').map(function(s){ return s.trim(); }).filter(function(h){ return BY[h]; });
    var got = [], notes = [];
    S.slots = [null, null, null];
    want.forEach(function(h){
      var ok = function(x){ return x !== h && got.indexOf(x) < 0 && want.indexOf(x) < 0 && left(x, S.size) > 0; };
      var use = left(h, S.size) > 0 && got.indexOf(h) < 0 ? h : null;
      if (!use){
        var alts = (NEAR[h] || []).concat(P.filter(function(p){ return p.k === BY[h].k; }).map(function(p){ return p.h; }), P.map(function(p){ return p.h; }));
        for (var i = 0; i < alts.length; i++) if (alts[i] !== h && ok(alts[i])) { use = alts[i]; break; }
        if (use) notes.push(fill(SAY.swap, { a: BY[h].nm, b: BY[use].nm, size: S.size }));
      }
      if (use) got.push(use);
    });
    got.slice(0, 3).forEach(function(h, i){ S.slots[i] = { h: h, z: S.size, id: variant(h, S.size).id }; });
    if (!S.started && got.length){ S.started = true; track('bundle_builder_start', { size: S.size, first: 'combo:' + slug }); }
    paint(); bump();
    if (notes.length) toast(notes.join(' '));
    var tr = matchMedia('(min-width:990px)').matches ? $('[data-l3-tray]') : $('#build');
    if (tr) tr.scrollIntoView({ behavior: calm() ? 'auto' : 'smooth', block: 'start' });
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
        ga: { currency: CUR, value: value, items: pk.map(function(s){ var v = variant(s.h, s.z); return { item_id: String(s.id), item_name: BY[s.h].t, item_variant: label(s.z), price: value / pk.length, quantity: 1 }; }) },
        count: pk.length, value: value
      }, 'AddToCart');
      S.slots = [null, null, null]; S.started = false; S.bagged = true;
      if (window.Lucky && Lucky.toast) Lucky.toast(fill(MAGS.added), { mags: true });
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
    if (t = e.target.closest('[data-size]')) { setSize(t.getAttribute('data-size')); return; }
    if (t = e.target.closest('[data-pick]')) { pick(t.getAttribute('data-pick')); return; }
    if (t = e.target.closest('[data-slot]')) { if (!spinning) drop(+t.getAttribute('data-slot')); return; }
    if (t = e.target.closest('[data-l3-spin]')) { spin(); return; }
    if (t = e.target.closest('[data-l3-combo]')) { combo(t.getAttribute('data-l3-combo')); return; }
    if (t = e.target.closest('[data-l3-add]')) { add(); return; }
    if (t = e.target.closest('[data-l3-go]')) {
      e.preventDefault();
      var dest = S.size ? $('#build .l3-pick') : $('#size');
      if (dest) dest.scrollIntoView({ behavior: calm() ? 'auto' : 'smooth', block: 'start' });
    }
  });
  var bd = $('[data-l3-buddy]');
  if (bd) bd.addEventListener('change', function(){ S.buddy = bd.checked; paint(); });

  /* ------------------------------------------------------------ the tray on phones
     fixed to the bottom only while the builder or the lockers are on screen */
  var tray = $('[data-l3-tray]');
  if (tray && 'IntersectionObserver' in window){
    var seen = {};
    var io = new IntersectionObserver(function(es){
      es.forEach(function(x){ seen[x.target.id] = x.isIntersecting; });
      root.classList.toggle('tray-on', Object.keys(seen).some(function(k){ return seen[k]; }));
    }, { rootMargin: '0px 0px -30% 0px' });
    ['build', 'lockers'].forEach(function(id){ var el = document.getElementById(id); if (el) io.observe(el); });
  } else root.classList.add('tray-on');

  /* ------------------------------------------------------------ the clock */
  function over(){ return END && Date.now() >= END; }
  function clock(){
    if (over()){ root.classList.add('is-over'); $$('[data-l3-live]').forEach(function(el){ el.hidden = true; }); $('[data-l3-over]').hidden = false; $$('[data-l3-clock]').forEach(function(el){ el.hidden = true; }); return false; }
    var ms = END - Date.now(), d = Math.floor(ms / 864e5), h = Math.floor(ms / 36e5) % 24, m = Math.floor(ms / 6e4) % 60, sec = Math.floor(ms / 1e3) % 60;
    var txt = d ? d + 'd ' + h + 'h ' + m + 'm' : h ? h + 'h ' + m + 'm' : m + 'm ' + (sec < 10 ? '0' : '') + sec + 's';
    $$('[data-l3-clock]').forEach(function(el){ el.hidden = !END; $('[data-l3-left]', el).textContent = txt; });
    return true;
  }
  if (END && clock()) (function loop(){ setTimeout(function(){ if (clock()) loop(); }, END - Date.now() < 36e5 ? 1000 : 15000); })();

  /* ------------------------------------------------------------ live stock
     the page was rendered with stock baked in; re-read availability from the
     storefront so a sell-out since then never gets picked */
  function refreshStock(){
    return Promise.all(P.map(function(p){
      return fetch('/products/' + p.h + '.js', { headers: { 'Accept': 'application/json' } }).then(function(r){ return r.ok ? r.json() : null; }).then(function(j){
        if (!j) return;
        (j.variants || []).forEach(function(jv){ p.v.forEach(function(v){ if (v.id === jv.id){ v.a = !!jv.available; v.p = jv.price; if (!v.a) v.q = 0; } }); });
      }).catch(function(){});
    })).then(function(){
      S.slots = S.slots.map(function(s, i){ return s && left(s.h, s.z, i) > 0 ? s : (s ? (toast(fill(SAY.moved, { a: BY[s.h].nm, size: s.z })), null) : null); });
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

  /* ------------------------------------------------------------ go */
  if (window.Lucky && Lucky.guide) Lucky.guide.init({ host: root, avoid: [tray] });
  track('ViewContent', { fb: { content_name: 'Lucky 3', content_type: 'product_group', value: T[3] / 100, currency: CUR }, ga_name: 'view_promotion', ga: { promotion_name: 'Lucky 3', creative_name: 'lucky-3' } }, 'ViewContent');
  paint();
  /* email deep links: ?combo= fills a locker, ?size= jumps to the rack (after load, or the browser's own scroll restore wins) */
  var cq = qp.get('combo');
  var deep = function(){
    if (over()) return;
    if (cq) combo(cq.toLowerCase());
    else if (qp.get('size')){ var b = $('#build .l3-pick'); if (b) b.scrollIntoView({ block: 'start' }); }
  };
  if (cq || qp.get('size')){ if (document.readyState === 'complete') setTimeout(deep, 50); else window.addEventListener('load', function(){ setTimeout(deep, 50); }); }
})();
