/* ==========================================================================
   The Carver 02 sets deal page (sections/lg-carver-sets.liquid).
   Data: window.LG_SETS (the product's live variants) and window.LG_CS (the
   offer: dates, $ off at 2 and at 3, snippets/lg-cs). A set is a list of
   variant ids, so Gold and Black mix. Tier cards set how many; tapping lofts
   adds or takes out one; a sold-out loft is never added, the swap row offers
   the same loft in the other finish or the nearest one in stock. One
   /cart/add.js with the whole set, so Shopify's own pixels (GA4, Meta, Triple
   Whale) see every line; add_to_cart / AddToCart and tier_card_select on top.
   ========================================================================== */
(function(){
  'use strict';
  var D = window.LG_SETS, CS = window.LG_CS;
  var root = document.querySelector('[data-cs-page]');
  if (!D || !root) return;
  var $ = function(s, r){ return (r || root).querySelector(s); };
  var $$ = function(s, r){ return [].slice.call((r || root).querySelectorAll(s)); };
  var esc = function(s){ return String(s == null ? '' : s).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); };
  var money = function(c){ return '$' + (c % 100 ? (c / 100).toFixed(2) : Math.round(c / 100)); };
  var MAX = 6;

  /* ------------------------------------------------------------ the variants */
  var finOf = function(v){ return D.fi > -1 ? v.o[D.fi] : ''; };
  var handOf = function(v){ return D.hi > -1 ? v.o[D.hi] : ''; };
  var loftKey = function(raw){ var m = String(raw).match(/(\d+)\s*°?\s*([A-Za-z])?/); return m ? m[1] + (m[2] ? m[2].toUpperCase() : D.grind) : raw; };
  var FINS = [], HANDS = [], LOFTS = [], seen = {}, BY = {};
  D.variants.forEach(function(v){
    BY[v.id] = v; v.k = loftKey(v.o[D.li]);
    var f = finOf(v); if (FINS.indexOf(f) < 0) FINS.push(f);
    var h = handOf(v); if (HANDS.indexOf(h) < 0) HANDS.push(h);
    if (!seen[v.k]){ seen[v.k] = 1; var m = v.k.match(/^(\d+)(\w)$/); LOFTS.push({ k: v.k, n: +m[1], g: m[2], label: m[1] + '° ' + m[2] }); }
  });
  LOFTS.sort(function(a, b){ return a.n - b.n || (a.g < b.g ? -1 : a.g > b.g ? 1 : 0); });
  HANDS.sort(function(a, b){ return (/left/i.test(a) ? 1 : 0) - (/left/i.test(b) ? 1 : 0); });
  var NAMES = {}; String(D.fins || '').split(',').forEach(function(x){ var kv = x.split('='); if (kv[1]) NAMES[kv[0].trim().toLowerCase()] = kv[1].trim(); });
  var fname = function(f){ return NAMES[String(f).toLowerCase()] || f; };
  var handLabel = function(h){ return /left/i.test(h) ? 'Left' : /right/i.test(h) ? 'Right' : h; };
  var nice = function(k){ var l = LOFTS.filter(function(x){ return x.k === k; })[0]; return l ? l.label : k; };
  var vfor = function(f, h, k){ return D.variants.filter(function(v){ return finOf(v) === f && handOf(v) === h && v.k === k; })[0]; };
  var minPrice = function(f){ var p = D.variants.filter(function(v){ return finOf(v) === f; }).map(function(v){ return v.p; }); return p.length ? Math.min.apply(null, p) : 0; };
  var bounce = function(k){ var m = k.match(/^(\d+)(\w)$/), r = m && ((D.sheet || {})[m[2]] || {})[m[1]]; return r ? r[0] : null; };

  /* ------------------------------------------------------------ state */
  var S = { fin: FINS[0], hand: HANDS[0], tier: 3, picks: [], swap: null };
  var q = function(n){ return (location.search.match(new RegExp('[?&]' + n + '=([^&]+)')) || [])[1]; };
  (function(){
    var f = q('finish'), h = q('hand'), t = +q('tier');
    if (f){ f = decodeURIComponent(f).toLowerCase(); FINS.forEach(function(x){ if (x.toLowerCase() === f) S.fin = x; }); }
    if (h){ h = decodeURIComponent(h).toLowerCase(); HANDS.forEach(function(x){ if (x.toLowerCase().indexOf(h) > -1) S.hand = x; }); }
    if (t >= 1 && t <= 3) S.tier = t;
  })();
  if (!D.variants.some(function(v){ return finOf(v) === S.fin && handOf(v) === S.hand; })) S.fin = FINS.filter(function(f){ return D.variants.some(function(v){ return finOf(v) === f && handOf(v) === S.hand; }); })[0] || S.fin;

  var live = function(v){ return !!(v && v.a); };
  var save = function(n){ return CS && CS.save ? CS.save(n) : 0; };
  var picked = function(id){ return S.picks.indexOf(id) > -1; };
  var total = function(){ return S.picks.reduce(function(a, id){ return a + BY[id].p; }, 0); };

  /* the lofts to suggest, gapped four degrees, current finish and hand, in stock only */
  var SETS = { 3: [[52, 56, 60], [50, 54, 58], [52, 54, 58], [54, 58, 60], [50, 54, 60], [50, 56, 60]],
               2: [[52, 56], [54, 58], [52, 58], [56, 60], [50, 54], [54, 60]],
               1: [[56], [54], [58], [52], [60], [50]] };
  function fill(n){
    var g = D.grind;
    if (!S.picks.length){
      var set = (SETS[n] || []).map(function(ls){ return ls.map(function(l){ return vfor(S.fin, S.hand, l + g); }); })
        .filter(function(vs){ return vs.every(live); })[0];
      if (set){ S.picks = set.map(function(v){ return v.id; }); return; }
    }
    var tries = [4, -4, 8, -8, 2, -2, 6, -6, 10, -10];
    while (S.picks.length < n){
      var nums = S.picks.map(function(id){ return LOFTS.filter(function(l){ return l.k === BY[id].k; })[0].n; });
      var hi = nums.length ? Math.max.apply(null, nums) : 52, lo = nums.length ? Math.min.apply(null, nums) : 56, add = null;
      for (var i = 0; i < tries.length && !add; i++){ var v = vfor(S.fin, S.hand, ((tries[i] > 0 ? hi : lo) + tries[i]) + g); if (live(v) && !picked(v.id)) add = v; }
      if (!add) add = D.variants.filter(function(v){ return finOf(v) === S.fin && handOf(v) === S.hand && live(v) && !picked(v.id); })[0];
      if (!add) break;
      S.picks.push(add.id);
    }
  }
  function setTier(n){
    S.tier = n;
    if (S.picks.length > n) S.picks = S.picks.slice(0, n);
    else fill(n);
    S.swap = null;
  }
  function nearest(k){
    var m = k.match(/^(\d+)(\w)$/), n = +m[1], g = m[2];
    var c = LOFTS.map(function(l){ return vfor(S.fin, S.hand, l.k); }).filter(function(v){ return live(v) && v.k !== k && !picked(v.id); })
      .sort(function(a, b){ var la = LOFTS.filter(function(l){ return l.k === a.k; })[0], lb = LOFTS.filter(function(l){ return l.k === b.k; })[0];
        return (la.g !== g) - (lb.g !== g) || Math.abs(la.n - n) - Math.abs(lb.n - n) || la.n - lb.n; });
    return c[0] || null;
  }

  /* ------------------------------------------------------------ paint */
  var CHECK = '<svg class="lc-ck" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>';
  function paint(){
    var n = S.picks.length, t = total(), cut = save(n), base = minPrice(FINS[0]);
    /* tier cards: the price for that many of the finish they're looking at */
    [1, 2, 3].forEach(function(k){
      var u = minPrice(S.fin), sv = save(k), el = $('[data-tp="' + k + '"]'), sl = $('[data-ts="' + k + '"]');
      if (el) el.innerHTML = money(u * k - sv) + (sv ? ' <s>' + money(u * k) + '</s>' : '');
      if (sl && k > 1) sl.textContent = sv ? 'Save ' + money(sv) : '';
    });
    $$('[data-tier]').forEach(function(b){ var k = +b.getAttribute('data-tier'); b.setAttribute('aria-pressed', String(n ? k === Math.min(n, 3) : k === S.tier)); });
    var fins = $('[data-fins]');
    if (fins) fins.innerHTML = FINS.map(function(f){ var d = minPrice(f) - base, ok = D.variants.some(function(v){ return finOf(v) === f && handOf(v) === S.hand; });
      return '<button type="button" class="cs-fin" data-f="' + esc(f) + '" aria-pressed="' + (f === S.fin) + '"' + (ok ? '' : ' data-dead aria-disabled="true"') + '><b>' + esc(fname(f)) + '</b><span>' + money(minPrice(f)) + ' each</span></button>'; }).join('');
    $('[data-hands]').innerHTML = HANDS.map(function(h){ var ok = D.variants.some(function(v){ return finOf(v) === S.fin && handOf(v) === h; });
      return '<button type="button" class="lg-chip" data-h="' + esc(h) + '" aria-pressed="' + (h === S.hand) + '"' + (ok ? '' : ' data-dead aria-disabled="true" aria-label="' + esc(handLabel(h)) + ' hand, not made in ' + esc(fname(S.fin)) + '"') + '>' + esc(handLabel(h)) + '</button>'; }).join('');
    $('[data-lofts]').innerHTML = LOFTS.map(function(l){
      var v = vfor(S.fin, S.hand, l.k); if (!v) return '';
      var d = !live(v), on = picked(v.id), bo = bounce(l.k), sub = d ? 'Sold out' : bo != null ? bo + '° bounce' : '';
      return '<button class="lg-chip" type="button" data-l="' + l.k + '" aria-pressed="' + on + '"' + (d ? ' data-dead' : '')
        + ' aria-label="' + esc(l.label + ' grind' + (sub ? ', ' + sub.toLowerCase() : '')) + '">' + (on ? CHECK : '')
        + '<span class="lc-l">' + l.n + '°<small>' + l.g + '</small></span>' + (sub ? '<span class="lc-s">' + esc(sub) + '</span>' : '') + '</button>'; }).join('');
    /* the photo follows the finish */
    var img = $$('[data-fin-img]'), own = img.some(function(i){ return i.getAttribute('data-fin-img') === S.fin; });
    img.forEach(function(i){ var f = i.getAttribute('data-fin-img'); i.hidden = own ? f !== S.fin : f !== ''; });
    /* the swap row */
    var sw = $('[data-swaprow]'), html = '';
    if (S.swap){
      var k = S.swap, other = FINS.filter(function(f){ return f !== S.fin && live(vfor(f, S.hand, k)); })[0], ov = other && vfor(other, S.hand, k), nv = nearest(k), dv = vfor(S.fin, S.hand, k);
      html = '<b>' + esc(nice(k) + ' ' + fname(S.fin)) + ' is sold out.</b>'
        + (ov ? '<button type="button" class="lg-chip" data-swap="' + ov.id + '">Take it in ' + esc(fname(other)) + ' · ' + money(ov.p) + '</button>' : '')
        + (nv ? '<button type="button" class="lg-chip" data-swap="' + nv.id + '">Take ' + esc(nice(nv.k)) + ' ' + esc(fname(S.fin)) + ' instead</button>' : '')
        + (dv ? '<a href="#" class="cs-tell" data-tell="' + dv.id + '">Tell me when it\'s back</a>' : '');
    }
    sw.innerHTML = html; sw.hidden = !html;
    /* the set */
    $('[data-count]').textContent = n ? n + (n > 1 ? ' wedges' : ' wedge') : '';
    $('[data-tray]').innerHTML = n ? S.picks.map(function(id, i){ var v = BY[id];
      return '<li><span>' + esc(nice(v.k)) + ' · ' + esc(fname(finOf(v))) + (HANDS.length > 1 ? ' · ' + esc(handLabel(handOf(v))) : '') + '</span><span>' + money(v.p)
        + '<button type="button" class="cs-x" data-drop="' + i + '" aria-label="Take ' + esc(nice(v.k)) + ' out">&times;</button></span></li>'; }).join('')
      : '<li class="cs-empty">' + esc(D.say.pick) + '</li>';
    $('[data-total]').textContent = money(t - cut);
    var was = $('[data-was]'); was.hidden = !cut; was.textContent = cut ? money(t) : '';
    var sv = $('[data-save]'); sv.hidden = !cut; sv.textContent = cut ? 'You save ' + money(cut) + (CS && CS.ship && n >= 2 ? ' and shipping is free.' : '.') : '';
    var nu = $('[data-nudge]'), nx = n >= 3 ? '' : n === 2 ? 'Add 1 more wedge and save ' + money(save(3)) + ' instead of ' + money(save(2)) + '.' : n === 1 ? 'Add 1 more wedge and save ' + money(save(2)) + '.' : '';
    nu.hidden = !nx || !save(3); nu.textContent = nx;
    var add = $('[data-add]');
    add.textContent = n ? (n === 2 ? 'Put both in the bag' : n > 1 ? 'Put all ' + n + ' in the bag' : 'Put it in the bag') + ' · ' + money(t - cut) : D.say.pick;
    add.setAttribute('aria-disabled', String(!n));
    var bt = $('[data-bar-total]', document), bc = $('[data-bar-count]', document);
    if (bt){ bt.textContent = n ? money(t - cut) : ''; bc.textContent = n ? n + (n > 1 ? ' wedges' : ' wedge') + (cut ? ', ' + money(cut) + ' off' : '') : ''; }
  }

  /* ------------------------------------------------------------ tracking */
  function track(name, data, std){
    data = data || {};
    try { if (window.Shopify && Shopify.analytics && Shopify.analytics.publish) Shopify.analytics.publish(name, data.ga || data); } catch (e) {}
    try { if (window.fbq) { if (std) fbq('track', std, data.fb || {}); else fbq('trackCustom', name, data.fb || data); } } catch (e) {}
    try { if (window.gtag) gtag('event', data.ga_name || name, data.ga || data); } catch (e) {}
  }

  /* ------------------------------------------------------------ add the set */
  var busy = false;
  function addSet(picks, btn, label){
    picks = picks || S.picks; btn = btn || $('[data-add]');
    var n = picks.length; if (!n || busy){ if (!n) document.getElementById('lofts').scrollIntoView({ behavior: 'smooth' }); return; }
    var merged = {}; picks.forEach(function(id){ merged[id] = (merged[id] || 0) + 1; });
    var items = Object.keys(merged).map(function(id){ return { id: +id, quantity: merged[id] }; });
    var t = picks.reduce(function(a, id){ return a + BY[id].p; }, 0), cut = save(n), value = (t - cut) / 100, cur = D.currency || 'USD';
    busy = true; btn.setAttribute('aria-busy', 'true');
    var go = window.LuckyBag && LuckyBag.add ? LuckyBag.add(items)
      : fetch('/cart/add.js', { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify({ items: items }) })
          .then(function(r){ if (!r.ok) throw r; location.href = '/cart'; });
    go.then(function(){
      track('carver_set_add_to_cart', {
        fb: { value: value, currency: cur, content_type: 'product', content_ids: items.map(function(i){ return String(i.id); }), num_items: n, content_name: label || 'Carver 02 set' },
        ga_name: 'add_to_cart',
        ga: { currency: cur, value: value, items: items.map(function(i){ var v = BY[i.id];
          return { item_id: String(i.id), item_name: D.title, item_variant: v.o.join(' / '), price: v.p / 100, discount: n ? cut / n / 100 : 0, quantity: i.quantity }; }) }
      }, 'AddToCart');
      var was = btn.textContent; btn.removeAttribute('aria-busy'); btn.setAttribute('data-done', ''); btn.textContent = 'In the bag';
      setTimeout(function(){ btn.removeAttribute('data-done'); btn.textContent = was; busy = false; paint(); presets(); }, 1600);
    }).catch(function(){ btn.removeAttribute('aria-busy'); busy = false; refresh(); });
  }

  /* ------------------------------------------------------------ ready-made sets (the "Sets" setting: name|line|52K,56K:Black,60K)
     right hand; a loft with no finish given takes the first finish in stock, so a sold-out Gold 56 shows up in Black */
  var PRESETS = [];
  function presets(){
    var box = $('[data-presets]'); if (!box) return;
    var h = HANDS[0];
    PRESETS = String(D.presets || '').split(/\r?\n/).map(function(line){
      var p = line.split('|'); if (p.length < 3) return null;
      var toks = p[2].split(',').map(function(tok){ var m = tok.trim().split(':'); return { k: loftKey(m[0]), f: m[1] ? m[1].trim().toLowerCase() : '' }; });
      var pick = function(f){ return toks.map(function(t){ return vfor(t.f ? FINS.filter(function(x){ return x.toLowerCase() === t.f; })[0] : f, h, t.k); }); };
      /* no finish given: the whole set in one finish, the first one with every loft in stock */
      var vs = FINS.map(pick).filter(function(set){ return set.every(live); })[0] || [null];
      if (!vs.length || vs.some(function(v){ return !v; })) return null;
      var fs = vs.map(finOf).filter(function(f, i, a){ return a.indexOf(f) === i; });
      return { name: p[0].trim(), line: p[1].trim(), ids: vs.map(function(v){ return v.id; }), one: fs.length === 1 ? fs[0] : '' };
    }).filter(Boolean);
    box.innerHTML = PRESETS.map(function(s, i){
      var n = s.ids.length, t = s.ids.reduce(function(a, id){ return a + BY[id].p; }, 0), cut = save(n);
      var fan = s.ids.map(function(id, j){ var f = finOf(BY[id]), src = (D.imgs || {})[f] || (D.imgs || {})[''];
        return src ? '<img src="' + esc(src) + '" alt="" style="--i:' + (j - (n - 1) / 2) + '" loading="lazy">' : ''; }).join('');
      var tag = cut ? '<i class="cs-card-tag">' + n + ' for ' + money(t - cut) + '</i>' : '';
      return '<article class="cs-card">' + tag + '<div class="cs-fan" aria-hidden="true">' + fan + '</div>'
        + '<h3 class="lg-d3">' + esc(s.name) + (s.one && FINS.indexOf(s.one) > 0 ? ', in ' + esc(fname(s.one).split(' ')[0]) : '') + '</h3><p class="cs-card-ln">' + esc(s.line) + '</p>'
        + '<ul class="cs-card-lofts">' + s.ids.map(function(id){ var v = BY[id]; return '<li>' + esc(nice(v.k)) + ' <span>' + esc(fname(finOf(v))) + '</span></li>'; }).join('') + '</ul>'
        + '<p class="cs-card-pr"><b>' + money(t - cut) + '</b>' + (cut ? ' <s>' + money(t) + '</s> <span>Save ' + money(cut) + '</span>' : '') + '</p>'
        + '<button type="button" class="lg-btn lg-btn-block" data-preset-add="' + i + '">Put the set in the bag</button>'
        + '<button type="button" class="cs-card-edit" data-preset-edit="' + i + '">Change a loft</button></article>';
    }).join('');
    var sec = box.closest('.cs-ready'); if (sec) sec.hidden = !PRESETS.length;
  }

  /* ------------------------------------------------------------ events */
  root.addEventListener('click', function(e){
    var el;
    if (el = e.target.closest('[data-tier]')){ var n = +el.getAttribute('data-tier'); setTier(n); paint(); track('tier_card_select', { ga: { tier: n }, fb: { tier: n } }); return; }
    if (el = e.target.closest('[data-fins] [data-f]')){ if (el.hasAttribute('data-dead')) return; S.fin = el.getAttribute('data-f'); S.swap = null;
      if (!D.variants.some(function(v){ return finOf(v) === S.fin && handOf(v) === S.hand; })) S.hand = HANDS.filter(function(h){ return D.variants.some(function(v){ return finOf(v) === S.fin && handOf(v) === h; }); })[0];
      paint(); return; }
    if (el = e.target.closest('[data-hands] [data-h]')){ if (el.hasAttribute('data-dead')) return; var h = el.getAttribute('data-h'); if (h === S.hand) return;
      /* a set is one hand: the same lofts in the new hand where they're in stock, then topped back up */
      var want = Math.max(S.picks.length, 1); S.hand = h; S.swap = null;
      S.picks = S.picks.map(function(id){ var v = BY[id], w = vfor(finOf(v), h, v.k); return live(w) ? w.id : null; }).filter(Boolean)
        .filter(function(id, i, a){ return a.indexOf(id) === i; });
      fill(want); paint(); return; }
    if (el = e.target.closest('[data-lofts] [data-l]')){
      var v = vfor(S.fin, S.hand, el.getAttribute('data-l')); if (!v) return;
      if (picked(v.id)){ S.picks.splice(S.picks.indexOf(v.id), 1); S.swap = null; paint(); return; }
      if (!live(v)){ S.swap = v.k; paint(); return; }
      if (S.picks.length >= MAX){ if (window.Lucky && Lucky.toast) Lucky.toast('That\'s ' + MAX + '. Take one out first.'); return; }
      S.picks.push(v.id); S.swap = null; paint(); return; }
    if (el = e.target.closest('[data-swap]')){ var sv = BY[+el.getAttribute('data-swap')]; if (sv && live(sv) && !picked(sv.id) && S.picks.length < MAX) S.picks.push(sv.id); S.swap = null; paint(); return; }
    if (el = e.target.closest('[data-tell]')){ e.preventDefault(); var md = document.getElementById('md-notify'), f = md && md.querySelector('[data-notify]'), tv = BY[+el.getAttribute('data-tell')];
      if (f) f.setAttribute('data-variant', el.getAttribute('data-tell'));
      var ln = md && md.querySelector('[data-notify-line]'); if (ln && tv) ln.textContent = 'The ' + nice(tv.k) + ' ' + fname(finOf(tv)) + ' is on its way back. Drop your email and you\'ll get one message when it lands.';
      if (md) md.hidden = false; return; }
    if (el = e.target.closest('[data-drop]')){ S.picks.splice(+el.getAttribute('data-drop'), 1); paint(); return; }
    if (el = e.target.closest('[data-preset-add]')){ var ps = PRESETS[+el.getAttribute('data-preset-add')]; if (ps){ addSet(ps.ids, el, ps.name); track('preset_set_select', { ga: { set: ps.name }, fb: { set: ps.name } }); } return; }
    if (el = e.target.closest('[data-preset-edit]')){ var pe = PRESETS[+el.getAttribute('data-preset-edit')]; if (!pe) return;
      S.picks = pe.ids.slice(); S.hand = handOf(BY[pe.ids[0]]); S.fin = finOf(BY[pe.ids[0]]); S.tier = Math.min(pe.ids.length, 3); S.swap = null; paint();
      document.getElementById('build').scrollIntoView({ behavior: 'smooth' }); return; }
    if (e.target.closest('[data-add]') || e.target.closest('[data-add-bar]')){ addSet(); return; }
  });

  /* ------------------------------------------------------------ the helper: pitching wedge loft + how they play round the green */
  (function(){
    var box = document.querySelector('#md-cs-helper [data-helper]'); if (!box) return; var pw = 46, open = null;
    var has = function(g){ return LOFTS.some(function(l){ return l.g === g && vfor(S.fin, S.hand, l.k); }); };
    function calc(){ var b = pw + 6, l = [b, b + 4, b + 8].map(function(x){ return Math.min(60, Math.max(50, Math.round(x / 2) * 2)); }), g = open === 'yes' && has('S') ? 'S' : 'K';
      if (g === 'S') l = l.map(function(x){ return [52, 56, 60].reduce(function(a, c){ return Math.abs(c - x) < Math.abs(a - x) ? c : a; }); });
      return { lofts: l.filter(function(x, i, a){ return a.indexOf(x) === i; }), g: g }; }
    function draw(){ var r = calc();
      box.innerHTML = '<h4>1 · My pitching wedge is</h4><div class="lg-chips">' + [44, 45, 46, 47, 48].map(function(x){ return '<button class="lg-chip" type="button" data-pw="' + x + '" aria-pressed="' + (x === pw) + '">' + x + '°</button>'; }).join('')
        + '</div><h4>2 · Do you open the face around the green?</h4><div class="lg-chips"><button class="lg-chip" type="button" data-face="no" aria-pressed="' + (open === 'no') + '">Not really, I set up square</button><button class="lg-chip" type="button" data-face="yes" aria-pressed="' + (open === 'yes') + '">Yes, flops and bunkers</button></div>'
        + '<div class="rec"><b>' + r.lofts.map(function(l){ return l + '°'; }).join(' · ') + ' · ' + r.g + ' grind</b>'
        + (open === null ? 'Answer the second one and we\'ll pick the grind. Until then, it\'s the K.' : (r.g === 'K' ? 'The K: set it square and it behaves, in all six lofts.' : 'The S: opens up clean, in the 52, 56 and 60.'))
        + '</div><div class="md-foot"><button class="lg-btn-line" type="button" data-use>Use these lofts</button></div>'; }
    box.addEventListener('click', function(e){ var b;
      if (b = e.target.closest('[data-pw]')){ pw = +b.getAttribute('data-pw'); draw(); return; }
      if (b = e.target.closest('[data-face]')){ open = b.getAttribute('data-face'); draw(); return; }
      if (e.target.closest('[data-use]')){ var r = calc();
        /* sold out in this finish: the same loft in the other finish, else the nearest in stock */
        S.picks = []; r.lofts.forEach(function(l){ var k = l + r.g, v = vfor(S.fin, S.hand, k);
          if (!live(v)) v = FINS.map(function(f){ return vfor(f, S.hand, k); }).filter(live)[0];
          if (!live(v)){ var nv = nearest(k); v = nv; }
          if (live(v) && !picked(v.id)) S.picks.push(v.id); });
        S.tier = Math.min(S.picks.length, 3); S.swap = null; paint();
        document.getElementById('md-cs-helper').hidden = true; document.getElementById('lofts').scrollIntoView({ behavior: 'smooth' }); } });
    draw();
  })();

  /* ------------------------------------------------------------ the clock: to the real end, never reset */
  function clock(){
    var el = $('[data-cs-clock]', document); if (!el || !CS || !CS.end) return false;
    var ms = CS.end - Date.now(); if (ms <= 0){ CS.check(); return false; }
    var two = function(n){ return (n < 10 ? '0' : '') + n; };
    $('[data-d]', el).textContent = Math.floor(ms / 864e5); $('[data-h]', el).textContent = two(Math.floor(ms / 36e5) % 24);
    $('[data-m]', el).textContent = two(Math.floor(ms / 6e4) % 60); $('[data-s]', el).textContent = two(Math.floor(ms / 1e3) % 60);
    return true;
  }
  if (clock()) (function loop(){ setTimeout(function(){ if (clock()) loop(); }, 1000); })();

  /* ------------------------------------------------------------ live stock: re-read so a sell-out since the page was cached never goes in a set */
  function refresh(){
    return fetch(D.url + '.js', { headers: { 'Accept': 'application/json' } }).then(function(r){ return r.ok ? r.json() : null; }).then(function(j){
      if (!j) return;
      (j.variants || []).forEach(function(jv){ var v = BY[jv.id]; if (v){ v.a = !!jv.available; v.p = jv.price; } });
      S.picks = S.picks.filter(function(id){ return live(BY[id]); });
      paint(); presets();
    }).catch(function(){});
  }

  /* ------------------------------------------------------------ the phone bar: once the real button has scrolled away */
  (function(){
    var bar = document.querySelector('[data-cs-bar]'), btn = $('[data-add]'); if (!bar || !btn) return;
    function p(){ var r = btn.getBoundingClientRect(), b = $('#build') || root, br = b.getBoundingClientRect();
      bar.hidden = !(r.bottom < 0 && br.bottom > 0) || !S.picks.length; }
    addEventListener('scroll', p, { passive: true }); addEventListener('resize', p); p();
  })();

  document.addEventListener('lg:cs', function(){ paint(); presets(); });
  setTier(S.tier); paint(); presets();
  refresh();
})();
