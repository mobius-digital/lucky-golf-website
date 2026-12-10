/* The Black Friday page (sections/lg-bfcm.liquid). Round 11 (2026-11-01): live sets first, coming cards under them, the
   words on a card say the money in order, the list block counts down to Nov 24.
   Phase from the clock (Central time), the countdown (last 48h only), the mail code applied for postcard visitors,
   deal cards that price a set and open the choose-your-lofts sheet, a tabbed shop whose cards fill a tray, the ladder
   meter, the bar as the receipt, polo add, and the two list forms (Klaviyo client API).
   The ladder here only DISPLAYS the price: the real discount is the "Lucky club ladder" function at checkout. */
(function () {
  var cfg = window.LG_BF, page = document.querySelector('[data-bf-page]');
  if (!cfg || !page) return;
  var $ = function (s, r) { return (r || page).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || page).querySelectorAll(s)); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var money = function (c) { return '$' + (c % 100 ? (c / 100).toFixed(2) : Math.round(c / 100)); };
  var phase = 'mail';
  var off = function (n) { var t = (cfg.tiers && cfg.tiers[phase === 'early' ? 'early' : 'full']) || [5000, 10000]; return n >= 3 ? t[1] : n === 2 ? t[0] : 0; };

  /* ---------------------------------------------------------------- phase */
  var q = new URLSearchParams(location.search);
  cfg.phases.forEach(function (p) { if (p[1] && Date.now() >= Date.parse(p[1])) phase = p[0]; });
  /* before the list starts, only postcard visitors see the mail deal; everyone else gets Early Black Friday */
  if (phase === 'mail') {
    var ck = document.cookie.match(/(?:^|;\s*)discount_code=([^;]*)/), mailCode = String(cfg.codes.mail || '').toUpperCase();
    var srcs = (cfg.autoSources || '').toLowerCase().split(/[\s,]+/).filter(Boolean), us = (q.get('utm_source') || '').toLowerCase();
    var isMail = !!q.get('code') || srcs.indexOf(us) > -1 || (ck && decodeURIComponent(ck[1]).toUpperCase() === mailCode);
    try { if (sessionStorage.getItem('lg_bf_code')) isMail = true; } catch (e) {}
    if (!isMail) phase = 'early';
  }
  /* Nov 15: Early Black Friday ends Nov 20 11:59pm Central; until early access opens, say when Black Friday starts */
  if (phase === 'early' && Date.now() >= Date.parse('2026-11-21T06:00:00Z')) phase = 'soon';
  if (q.get('bf_phase')) phase = q.get('bf_phase'); /* preview: the VIP gate below still applies to list */
  /* Nov 22 (Cole): Tue Nov 24 12am to Wed Nov 25 12am Central is VIP early access behind the password (LUCKY26, sent by email and text).
     No password: "Check if you're on the list" takes email + phone + texting consent, joins the list, shows the password. */
  var PASS = 'LUCKY26', gated = false;
  var isVip = function () { try { return localStorage.getItem('lg_vip') === '1' || sessionStorage.getItem('lg_vip') === '1'; } catch (e) { return false; } };
  var setVip = function () { try { localStorage.setItem('lg_vip', '1'); sessionStorage.setItem('lg_vip', '1'); } catch (e) {} try { if (window.LG_DEAL && LG_DEAL.flag) LG_DEAL.flag(); } catch (e) {} };
  if (phase === 'list') {
    if ((q.get('pw') || '').replace(/[\s\-_.]/g, '').toUpperCase() === PASS) setVip();
    if (!isVip()) { phase = 'soon'; gated = true; }
  }
  if (window.BF_REVIEW_PHASE) phase = window.BF_REVIEW_PHASE;
  page.setAttribute('data-phase', phase);
  /* Nov 30 (Cole): after Cyber Monday the ads still point here; Dec 1 to Dec 4 send them to the Cyber Week page */
  if (phase === 'over' && !q.get('bf_phase') && Date.now() < Date.parse('2026-12-05T00:00:00-06:00')) { location.replace('/pages/cyber-week' + location.search); return; }
  /* Nov 13: the postcard and list phases show a code, so the hero must not also say "No code" */
  if (phase === 'mail') { var en = document.querySelector('[data-bf-ends]'); if (en) en.textContent = en.textContent.replace(/No code\.\s*/i, ''); }
  /* Nov 17: postcard visitors see their code, so the deal lines below must not say "No code" either */
  if (phase === 'mail') [].forEach.call(document.querySelectorAll('.b3-ex-note, .b3-how span'), function (el) { el.textContent = el.textContent.replace(/\s*No code\.?/i, ''); });
  $$('[data-bf-show]').forEach(function (el) { el.hidden = el.getAttribute('data-bf-show').split(' ').indexOf(phase) < 0; });
  /* no towel or divot tool on Early Black Friday: the gifts belong to the postcard and to Black Friday itself */
  var noGifts = cfg.giftsGone || phase !== 'mail'; /* Nov 18: only postcard visitors get a towel + divot tool */
  var giftMin = noGifts ? 99 : phase === 'mail' ? 1 : 2;
  if (phase === 'early') {
    var setT = function (q2, t) { var el = $(q2); if (el && t) el.textContent = t; };
    setT('[data-lad-2]', cfg.say.lad2Early); setT('[data-lad-3]', cfg.say.lad3Early); setT('[data-lad-note]', cfg.say.noteEarly);
    setT('[data-m-gift="2"]', cfg.say.meter2Early); setT('[data-m-gift="3"]', cfg.say.meter3Early); setT('[data-sheet-line]', cfg.say.sheetEarly); setT('[data-acc-line]', cfg.say.accEarly);
  }
  $$('[data-m-amt]').forEach(function (el) { el.textContent = money(off(+el.getAttribute('data-m-amt'))) + ' off'; });
  if (giftMin === 1) {
    var lad1 = $('[data-lad-1]'); if (lad1) lad1.textContent = cfg.say.lad1Mail;
    $$('[data-bf-gift-at]').forEach(function (el) { el.textContent = cfg.say.plusMail; });
  }

  /* ---------------------------------------------------------------- clock: only inside the last N hours */
  var clock = $('[data-bf-clock]'), ends = $('[data-bf-ends]'), end = Date.parse(cfg.end);
  /* Nov 2: on Early Black Friday the hero always counts down to its real end (Theme settings > Carver sets offer) */
  var always = (phase === 'early' && window.LG_CS && LG_CS.clockEnd > Date.now()) || phase === 'live' || phase === 'cm';
  if (always && phase === 'early') { end = LG_CS.clockEnd; var cl = $('[data-clock-label]'); if (cl && cfg.clockEarly) cl.textContent = cfg.clockEarly; }
  var two = function (n) { return (n < 10 ? '0' : '') + n; };
  function tick() {
    if (!clock || !end) return;
    var left = end - Date.now(), show = left > 0 && (always || left <= cfg.clockHours * 3600000);
    clock.hidden = !show; if (ends) ends.hidden = show;
    if (!show) return;
    var t = Math.floor(left / 1000);
    $('[data-d]', clock).textContent = Math.floor(t / 86400);
    $('[data-h]', clock).textContent = two(Math.floor(t % 86400 / 3600));
    $('[data-m]', clock).textContent = two(Math.floor(t % 3600 / 60));
    var sc = $('[data-s]', clock); if (sc) sc.textContent = two(t % 60);
  }
  /* the list block counts down to the list start while the list is still the thing to join */
  var lclock = $('[data-list-clock]'), lstart = Date.parse(cfg.listStart || '');
  function ltick() {
    if (!lclock || !lstart) return;
    var left = lstart - Date.now(), show = left > 0 && (phase === 'early' || phase === 'mail');
    lclock.hidden = !show; if (!show) return;
    var t = Math.floor(left / 1000);
    $('[data-d]', lclock).textContent = Math.floor(t / 86400);
    $('[data-h]', lclock).textContent = two(Math.floor(t % 86400 / 3600));
    $('[data-m]', lclock).textContent = two(Math.floor(t % 3600 / 60));
  }
  tick(); ltick(); setInterval(tick, 1000); setInterval(ltick, 30000);

  /* ---------------------------------------------------------------- VIP gate (Nov 21) */
  if (gated) (function () {
    /* Nov 24 (Cole): the gate is the whole screen. Nothing of the page shows until the password is in. */
    var css = 'html.vg-lock,html.vg-lock body{overflow:hidden!important;height:100%}'
      + 'html.vg-lock [data-bf-page]>*:not(.vg){visibility:hidden}'
      + '.vg{position:fixed;inset:0;z-index:2147483000;display:flex;align-items:center;justify-content:center;overflow-y:auto;-webkit-overflow-scrolling:touch;padding:24px 16px;box-sizing:border-box;'
      + 'background:radial-gradient(ellipse 70% 45% at 50% 0%,rgba(237,210,124,.16),rgba(0,0,0,0) 70%),radial-gradient(ellipse 60% 40% at 50% 100%,rgba(17,74,45,.45),rgba(0,0,0,0) 70%),#050806;color:#f4f3f0;text-align:center}'
      + '.vg-in{width:100%;max-width:440px;margin:auto}'
      + '.vg-logo{display:block;margin:0 auto 34px;color:#f4f3f0}.vg-logo svg{display:block;height:28px;width:auto;margin:0 auto}'
      + '.vg-k{display:inline-flex;align-items:center;gap:8px;margin:0 0 18px;padding:7px 14px;border:1px solid rgba(237,210,124,.45);border-radius:999px;font-size:11px;font-weight:800;letter-spacing:.18em;text-transform:uppercase;color:#EDD27C}'
      + '.vg-k i{width:7px;height:7px;border-radius:50%;background:#3ddc84;box-shadow:0 0 10px #3ddc84}'
      + '.vg h1{margin:0;font-size:clamp(52px,15vw,84px);line-height:.88;font-weight:900;letter-spacing:-.01em;text-transform:uppercase}'
      + '.vg h1 span{display:block;background:linear-gradient(90deg,#C29A2B,#F3DE95 55%,#C29A2B);-webkit-background-clip:text;background-clip:text;color:transparent}'
      + '.vg-sub{margin:18px auto 28px;max-width:360px;color:rgba(244,243,240,.78);font-size:16px;line-height:1.5}'
      + '.vg form{display:grid;gap:10px;text-align:left}'
      + '.vg input[type=text],.vg input[type=email],.vg input[type=tel]{width:100%;min-height:54px;padding:0 16px;border:1px solid rgba(244,243,240,.22);border-radius:10px;background:rgba(255,255,255,.05);color:#f4f3f0;font:inherit;font-size:17px;box-sizing:border-box;text-align:center;letter-spacing:.06em}'
      + '.vg input[name=pw]{font-size:20px;font-weight:800;letter-spacing:.2em;text-transform:uppercase}'
      + '.vg input:focus{outline:none;border-color:#EDD27C;box-shadow:0 0 0 3px rgba(237,210,124,.2)}'
      + '.vg button{min-height:54px;border:0;border-radius:10px;background-image:linear-gradient(90deg,#C29A2B,#EDD27C);background-origin:border-box;color:#0B1911;font:inherit;font-size:15px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;cursor:pointer;box-shadow:0 10px 30px rgba(237,210,124,.18)}'
      + '.vg .vg-link{display:inline-block;margin-top:22px;border:0;background:none;background-image:none;box-shadow:none;padding:0;color:#EDD27C;font:inherit;font-size:14px;font-weight:600;letter-spacing:0;text-transform:none;text-decoration:underline;text-underline-offset:3px;cursor:pointer;min-height:0}'
      + '.vg label{display:flex;gap:10px;align-items:flex-start;font-size:12px;line-height:1.45;color:rgba(244,243,240,.62)}.vg label input{margin-top:2px;flex:none;width:18px;height:18px}'
      + '.vg-err{margin:0;color:#ff9b8a;font-size:13px;text-align:center}'
      + '.vg-pw{display:inline-block;margin:6px 0 16px;padding:12px 22px;border:1px dashed #EDD27C;border-radius:10px;font-size:26px;font-weight:900;letter-spacing:.16em;color:#EDD27C}'
      + '.vg-foot{margin:30px 0 0;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:rgba(244,243,240,.45)}';
    var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
    document.documentElement.classList.add('vg-lock');
    var lg = document.querySelector('.lg-logo svg'), logo = lg ? '<div class="vg-logo" aria-hidden="true">' + lg.outerHTML + '</div>' : '';
    var box = document.createElement('section'); box.className = 'vg'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true'); box.setAttribute('aria-labelledby', 'vg-h');
    box.innerHTML = '<div class="vg-in">' + logo + '<p class="vg-k"><i></i>VIP early access</p><h1 id="vg-h">Black<span>Friday</span></h1>'
      + '<p class="vg-sub">The deals are open to the VIP list first. Enter your password to get in. Everyone else gets in Wednesday.</p>'
      + '<form data-vg-pw novalidate><input type="text" name="pw" autocomplete="off" autocapitalize="characters" spellcheck="false" placeholder="PASSWORD" aria-label="Password"><button type="submit">Unlock Black Friday</button><p class="vg-err" data-vg-err hidden></p></form>'
      + '<button type="button" class="vg-link" data-vg-open>No password? Check if you\'re on the list</button>'
      + '<form data-vg-join novalidate hidden style="margin-top:18px"><input type="email" name="email" autocomplete="email" placeholder="Email" aria-label="Email"><input type="tel" name="phone" autocomplete="tel" placeholder="Phone number" aria-label="Phone number">'
      + '<label><input type="checkbox" name="ok"><span>Text me the password and Black Friday deals. By checking this box you agree to get marketing texts from Lucky Golf. Msg and data rates may apply. Reply STOP to stop.</span></label>'
      + '<button type="submit">Check if I\'m in</button><p class="vg-err" data-vg-jerr hidden></p></form>'
      + '<div data-vg-done hidden><p style="margin:16px 0 0;color:rgba(244,243,240,.8)">You\'re in. Here\'s your password:</p><div class="vg-pw">' + PASS + '</div><br><button type="button" data-vg-go style="padding:0 26px">Shop Black Friday</button></div>'
      + '<p class="vg-foot">Buy 2 clubs, get a free wedge</p></div>';
    page.insertBefore(box, page.firstChild);
    setTimeout(function () { var f = box.querySelector('[name=pw]'); if (f && window.innerWidth > 900) f.focus(); }, 50);
    var unlock = function () { setVip(); location.reload(); };
    var pf = box.querySelector('[data-vg-pw]'), err = box.querySelector('[data-vg-err]');
    pf.addEventListener('submit', function (e) {
      e.preventDefault();
      var v = (pf.pw.value || '').replace(/[\s\-_.]/g, '').toUpperCase(); /* any case, any spaces: lucky 26, Lucky26, LUCKY-26 */
      if (v === PASS) return unlock();
      err.textContent = v ? 'That\'s not it. Check your email or texts, or check if you\'re on the list below.' : 'Type your password first.'; err.hidden = false;
    });
    var jf = box.querySelector('[data-vg-join]'), jerr = box.querySelector('[data-vg-jerr]');
    box.querySelector('[data-vg-open]').addEventListener('click', function () { jf.hidden = false; this.hidden = true; jf.email.focus(); });
    box.querySelector('[data-vg-go]').addEventListener('click', unlock);
    jf.addEventListener('submit', function (e) {
      e.preventDefault();
      var say = function (t) { jerr.textContent = t; jerr.hidden = !t; };
      var em = (jf.email.value || '').trim(), ph = (jf.phone.value || '').replace(/\D/g, '');
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em)) { say('That email looks off. Try it again?'); return jf.email.focus(); }
      if (ph.length === 11 && ph[0] === '1') ph = ph.slice(1);
      if (ph.length !== 10) { say('That phone number looks off. Ten digits, please.'); return jf.phone.focus(); }
      if (!jf.ok.checked) { say('Check the box so we can text you.'); return; }
      say(''); var btn = jf.querySelector('button'); btn.disabled = true; btn.textContent = 'Checking...';
      var subs = { email: { marketing: { consent: 'SUBSCRIBED' } }, sms: { marketing: { consent: 'SUBSCRIBED' } } };
      fetch('https://a.klaviyo.com/client/subscriptions/?company_id=' + encodeURIComponent((cfg.klaviyo && cfg.klaviyo.key) || 'SquHGF'), {
        method: 'POST', headers: { 'Content-Type': 'application/vnd.api+json', revision: '2025-07-15' },
        body: JSON.stringify({ data: { type: 'subscription', attributes: { custom_source: 'Black Friday VIP gate',
          profile: { data: { type: 'profile', attributes: { email: em, phone_number: '+1' + ph, subscriptions: subs } } } },
          relationships: { list: { data: { type: 'list', id: 'W9h4gY' } } } } })
      }).then(function (r) {
        if (!r.ok && r.status !== 202) throw r;
        jf.hidden = true; box.querySelector('[data-vg-done]').hidden = false; setVip();
        try { if (window.fbq) fbq('track', 'Lead'); } catch (x) {}
      }).catch(function () { /* never strand a shopper: email-only retry, then show the password anyway */
        fetch('https://a.klaviyo.com/client/subscriptions/?company_id=' + encodeURIComponent((cfg.klaviyo && cfg.klaviyo.key) || 'SquHGF'), { method: 'POST', headers: { 'Content-Type': 'application/vnd.api+json', revision: '2025-07-15' },
          body: JSON.stringify({ data: { type: 'subscription', attributes: { custom_source: 'Black Friday VIP gate', profile: { data: { type: 'profile', attributes: { email: em, subscriptions: { email: { marketing: { consent: 'SUBSCRIBED' } } } } } } }, relationships: { list: { data: { type: 'list', id: 'W9h4gY' } } } } }) }).catch(function () {});
        jf.hidden = true; box.querySelector('[data-vg-done]').hidden = false; setVip();
      });
    });
  })();

  /* ---------------------------------------------------------------- the code */
  var ticket = $('[data-bf-code]');
  var code = (phase === 'list' && cfg.codes.list) ? cfg.codes.list : cfg.codes.mail;
  if (ticket) $('[data-code-text]', ticket).textContent = code;
  var src = (q.get('utm_source') || '').toLowerCase();
  var sources = (cfg.autoSources || '').toLowerCase().split(/[\s,]+/).filter(Boolean);
  var want = q.get('code') || (sources.indexOf(src) > -1 ? code : '');
  try { if (!want) want = sessionStorage.getItem('lg_bf_code') || ''; } catch (e) {}
  var member = !!want || !!q.get('utm_medium') && /email|sms/i.test(q.get('utm_medium'));
  if (phase === 'list' && ticket) ticket.hidden = true;
  if (want && phase === 'mail') {
    fetch('/discount/' + encodeURIComponent(want), { credentials: 'same-origin' }).then(function () {
      try { sessionStorage.setItem('lg_bf_code', want); } catch (e) {}
      if (!ticket) return;
      $('[data-code-text]', ticket).textContent = want;
      $('[data-code-off]', ticket).hidden = true;
      $('[data-code-on]', ticket).hidden = false;
      ticket.classList.add('is-on');
    }).catch(function () {});
  }
  var listBox = $('[data-bf-list]'); if (listBox) listBox.hidden = member;

  /* ---------------------------------------------------------------- the clubs */
  var CLUBS = cfg.clubs || [];
  /* Nov 7: cut-outs without the white floor blob under the gold Carver and the blade */
  if (cfg.clean) CLUBS.forEach(function (c) { if (/lg-card-carver-gold\./.test(c.img)) c.img = cfg.clean.gold; else if (/lg-card-blade\./.test(c.img)) c.img = cfg.clean.blade; else if (cfg.clean.mallet && /lg-card-mallet\./.test(c.img)) c.img = cfg.clean.mallet; });
  var BY = {};
  CLUBS.forEach(function (c) {
    var hi = c.opts.findIndex(function (o) { return /hand/i.test(o); });
    var fi = c.opts.findIndex(function (o) { return /finish/i.test(o); });
    var li = c.opts.findIndex(function (o) { return /loft/i.test(o); });
    c.variants.forEach(function (v) {
      v.club = c;
      v.hand = hi > -1 ? (/left/i.test(v.o[hi]) ? 'L' : 'R') : 'R';
      v.fin = fi > -1 ? v.o[fi] : '';
      var m = li > -1 ? String(v.o[li]).match(/(\d+)\s*°?\s*([A-Za-z])?/) : null;
      v.loft = m ? m[1] + (m[2] || 'K').toUpperCase() : '';
      v.label = [m ? m[1] + '°' + (m[2] ? ' ' + m[2].toUpperCase() : '') : '', fi > -1 && !c.finish ? v.fin : ''].filter(Boolean).join(' ');
      BY[v.id] = v;
    });
  });
  /* Nov 2 pricing: the Stryker and Eclipse sale prices (snippets/lg-cs) replace the Shopify price everywhere on the page;
     v.was keeps the struck-through price. The club tiers come off on top. Carvers never get a single-club price. */
  var saleStage = (phase === 'list' || phase === 'live' || phase === 'cm') ? 'bf' : window.LG_CS && LG_CS.saleStage ? LG_CS.saleStage() : 'off';
  if (window.LG_CS && LG_CS.salePrice) CLUBS.forEach(function (c) {
    var k = c.group === 'hybrid' ? 'hybrid' : c.group === 'putters' ? 'putter' : '';
    if (k) c.variants.forEach(function (v) { var S = LG_CS.salePrice(k, v.p, saleStage); if (S) { v.was = S.was; v.p = S.now; } });
  });
  /* Nov 24: black Carver is $99 for Black Friday (the "Black Friday price" discount takes $20 off at checkout) */
  if (saleStage === 'bf' && Date.now() < Date.parse('2026-12-01T06:00:00Z')) CLUBS.forEach(function (c) {
    if (c.group === 'putters' || c.group === 'hybrid') return;
    c.variants.forEach(function (v) { if (/black/i.test(v.fin || '') && v.p === 11900) { v.was = 11900; v.p = 9900; } });
  });
  var wasOf = function (v) { return v.was || v.p; };
  var HAND = 'R';
  try { HAND = localStorage.getItem('lg_hand') === 'L' ? 'L' : 'R'; } catch (e) {}
  if (q.get('hand')) HAND = /^l/i.test(q.get('hand')) ? 'L' : 'R';
  var isLow = function (v) { return v.a && v.q > 0 && v.q < cfg.lowAt; };
  var lowRow = function (vs) { var a = vs.filter(function (v) { return v.a; }); return a.length > 0 && a.filter(isLow).length * 2 > a.length; };
  var pieceName = function (v) { return (v.loft ? v.loft.replace(/^(\d+)(\w)$/, '$1° $2') + (v.fin ? ' ' + v.fin : '') + ' ' : '') + v.club.name.replace(/ 02 (Gold|Black)$/, ' 02'); };
  var CH = {};
  var handOf = function (c) { return CH[c.key] || HAND; };
  var clubVariants = function (c, fin, h) { var hh = h || HAND; return c.variants.filter(function (v) { return v.hand === hh && (!(c.finish || fin) || v.fin.toLowerCase() === (c.finish || fin).toLowerCase()); }); };
  var TRAY = [];
  var giftsWorth = function () { return cfg.worth.towel + cfg.worth.divot; };

  /* ---------------------------------------------------------------- deal cards: price the set, open the loft sheet */
  /* a piece = { club, fin, loft, v (fixed variant) | opts (variants to pick from) } */
  function piece(tok) {
    var p = tok.trim().split(':'), loft = (p[1] || '').toUpperCase(), fin = p[2] || '';
    var cs = CLUBS.filter(function (x) { return x.key === p[0] && (!fin || !x.finish || x.finish.toLowerCase() === fin.toLowerCase()); });
    if (!cs.length) return null;
    var opts = []; cs.forEach(function (x) { opts = opts.concat(clubVariants(x, fin)); });
    opts = opts.filter(function (v) { return v.a; });
    if (!opts.length) return null;
    if (loft) { var v = opts.filter(function (x) { return x.loft === loft; })[0]; return v ? { club: v.club, v: v, opts: [v] } : null; }
    return { club: cs[0], v: opts.length === 1 ? opts[0] : null, opts: opts };
  }
  /* same wedge three times: start them four degrees apart (50/54/58), not all on the first loft */
  function spread(ps) {
    var groups = {};
    ps.forEach(function (p, j) { if (!p.v && p.opts.length > 1) { var k = p.club.key + '|' + p.opts[0].fin; (groups[k] = groups[k] || []).push(j); } });
    Object.keys(groups).forEach(function (k) {
      var idx = groups[k], opts = ps[idx[0]].opts, n = idx.length;
      var want = n === 3 ? ['50K', '54K', '58K'] : n === 2 ? ['54K', '58K'] : ['56K'];
      idx.forEach(function (j, i) {
        var v = opts.filter(function (o) { return o.loft === want[i]; })[0] || opts[Math.min(opts.length - 1, Math.round(i * (opts.length - 1) / Math.max(1, n - 1)))];
        ps[j].pick = v;
      });
    });
    return ps;
  }
  function setSaving(ps) {
    var n = ps.length, cut = off(n), gifts = n >= giftMin ? giftsWorth() : 0;
    var cover = ps.filter(function (p) { return p.club.cover; }).length * cfg.worth.cover;
    return { cut: cut, gifts: gifts, cover: cover, total: cut + gifts + cover };
  }
  var SETS = {};
  function drawCards() {
    $$('[data-card]').forEach(function (card, i) {
      var soon = (card.getAttribute('data-soon') || '').split(' ').indexOf(phase) > -1;
      var live = $('[data-card-live]', card), soonEl = $('[data-card-soon]', card), btn = $('[data-card-btn]', card), sbtn = $('[data-card-btn-soon]', card);
      if (live) live.hidden = soon; if (soonEl) soonEl.hidden = !soon; if (btn) btn.hidden = soon; if (sbtn) sbtn.hidden = !soon;
      card.classList.toggle('is-soon', soon);
      var toks = (card.getAttribute('data-pieces') || '').split(',').map(function (t) { return t.trim(); }).filter(Boolean);
      if (!toks.length) return;
      var ps = toks.map(piece);
      if (ps.some(function (p) { return !p; })) { card.hidden = true; return; }
      ps = spread(ps);
      SETS[i] = ps; card.setAttribute('data-set', i);
      var n = ps.length, t = ps.reduce(function (a, p) { return a + (p.v || p.pick || p.opts[0]).p; }, 0), tw = ps.reduce(function (a, p) { return a + wasOf(p.v || p.pick || p.opts[0]); }, 0);
      var sv = setSaving(ps);
      var shipsFree = t - sv.cut >= cfg.ship;
      /* round 11: the price line is "today, was"; "ships free" moved into the deal line */
      var pr = $('[data-card-price]', card); if (pr) { var allW = ps.every(function (p) { return p.club.group === 'wedges'; }); pr.innerHTML = '<b>' + money(t - sv.cut) + '</b><s>was ' + money(tw) + '</s>' + (n > 1 ? '<em class="bf-each">' + money(Math.round((t - sv.cut) / n / 100) * 100) + ' a ' + (allW ? 'wedge' : 'club') + '</em>' : ''); }
      var sl = $('[data-card-save]', card);
      /* free shipping counts in what you save (what shipping usually costs), same as the loft sheet's receipt */
      if (sl) sl.innerHTML = '<b>You save ' + money(sv.total + (tw - t) + (shipsFree ? cfg.shipCost : 0)) + '</b>';
      /* what it is, in plain words: "3 black Carver wedges, your lofts" / "2 gold Carver wedges + the Eclipse Mallet" */
      var what = $('[data-card-what]', card);
      if (what) {
        var cnt = {}, order = [], pick = false;
        ps.forEach(function (p) {
          var c = p.club, base = c.name.replace(/ 02 (Gold|Black)$/, ''), fin = (c.finish || (p.v || p.pick || p.opts[0]).fin || '').toLowerCase();
          var k = base + '|' + fin + '|' + c.group;
          if (!cnt[k]) { cnt[k] = { n: 0, base: base, fin: fin, group: c.group }; order.push(k); } cnt[k].n++;
          if (!p.v && p.opts.length > 1) pick = true;
        });
        what.textContent = order.map(function (k) {
          /* Nov 7 copy pass: short. "3 gold Carvers", "2 gold Carvers + 1 black Carver", "2 gold Carvers + the Eclipse Mallet" */
          var g = cnt[k];
          if (g.group === 'wedges') return g.n + ' ' + (g.fin ? g.fin + ' ' : '') + g.base + (g.n > 1 ? 's' : '');
          return 'the ' + g.base;
        }).join(' + ') + (pick ? ', your lofts' : '');
      }
      /* what comes off, one line: "$50 off + free towel + free divot tool + ships free" */
      var deal = $('[data-card-deal]', card);
      if (deal) {
        var bits = [money(sv.cut + (tw - t)) + ' off'];
        if (n >= giftMin && !cfg.giftsGone) bits.push('free towel', 'free divot tool');
        if (sv.cover) bits.push('free head cover');
        if (shipsFree) bits.push('ships free');
        deal.innerHTML = bits.map(function (b, j) { return (j ? '<i>+</i>' : '') + '<span>' + esc(b) + '</span>'; }).join('');
      }
      var kit = $('[data-card-kit]', card); if (kit) kit.innerHTML = '';
      /* before Black Friday, say what the same set is on Black Friday */
      var bfl = $('[data-card-bf]', card);
      if (bfl) {
        var full = (cfg.tiers && cfg.tiers.full) || [5000, 10000], fullCut = n >= 3 ? full[1] : n === 2 ? full[0] : 0;
        var show = phase === 'early' && cfg.bfLine && fullCut > sv.cut;
        bfl.hidden = !show; if (show) bfl.textContent = String(cfg.bfLine).replace('[full]', money(fullCut));
      }
      var lo = $('[data-card-low]', card); if (lo) lo.hidden = soon || !ps.some(function (p) { return p.v ? isLow(p.v) : lowRow(p.opts); });
    });
    moveUpcoming();
  }
  /* round 11: cards that are only coming (and the driver card) live under the deals, not in front of them */
  var upSec = $('[data-upcoming]'), upTrack = upSec && $('[data-cards-up]', upSec);
  function moveUpcoming() {
    if (!upTrack) return;
    var mainTrack = $('[data-cards]');
    $$('[data-card]').forEach(function (card) {
      var goes = card.classList.contains('is-soon') || card.hasAttribute('data-next');
      if (goes && card.parentNode !== upTrack) upTrack.appendChild(card);
      else if (!goes && card.parentNode === upTrack && mainTrack) mainTrack.appendChild(card);
    });
    var any = $$('[data-card]', upTrack).some(function (c) { return !c.hidden; });
    upSec.hidden = !any || phase === 'over' || phase === 'live' || phase === 'cm';
  }

  /* ---------------------------------------------------------------- the loft sheet */
  var sheet = $('[data-sheet]'), CUR = null;
  /* each row in the sheet is its own club: finish, hand and loft are picked per row, so a set can mix */
  var dedupe = function (vs) { var seen = {}; return vs.filter(function (v) { if (seen[v.id]) return false; seen[v.id] = 1; return true; }); };
  function rowFins(key) { var f = []; CLUBS.forEach(function (c) { if (c.key === key && c.finish && f.indexOf(c.finish) < 0) f.push(c.finish); }); return f; }
  function rowClub(r) { var cs = CLUBS.filter(function (c) { return c.key === r.key; }); return cs.filter(function (c) { return c.finish && r.fin && c.finish.toLowerCase() === r.fin.toLowerCase(); })[0] || cs[0]; }
  function rowOpts(r) {
    var vs = []; CLUBS.forEach(function (c) { if (c.key !== r.key) return; c.variants.forEach(function (v) { if (v.a && v.hand === r.hand && (!r.fin || !v.fin || v.fin.toLowerCase() === r.fin.toLowerCase())) vs.push(v); }); });
    return dedupe(vs);
  }
  function refit(r, loft) { r.club = rowClub(r); r.opts = rowOpts(r); var want = loft || (r.v && r.v.loft); r.v = r.opts.filter(function (v) { return v.loft === want; })[0] || r.opts[0] || null; }
  function openSheet(i, name) {
    CUR = SETS[i].map(function (p) { var v = p.v || p.pick || p.opts[0]; var r = { key: p.club.key, fin: v.fin || p.club.finish || '', hand: v.hand || HAND, v: v }; refit(r, v.loft); return r; });
    $('[data-sheet-name]').textContent = name;
    var ln = $('[data-sheet-line]'); if (ln && ln.getAttribute('data-was')) ln.textContent = ln.getAttribute('data-was');
    sheetMode(false); drawSheet();
    sheet.hidden = false; document.body.classList.add('bf-lock');
    setTimeout(function () { var f = $('button, select', $('[data-sheet-rows]')); if (f) f.focus(); }, 50);
  }
  function openClub(i) {
    var c = CLUBS[i]; if (!c) return;
    var hd = handOf(c), vs = clubVariants(c, null, hd).filter(function (v) { return v.a; });
    var def = vs.filter(function (v) { return v.loft === '56K'; })[0] || vs[0]; if (!def) return;
    var r = { key: c.key, fin: c.finish || def.fin || '', hand: hd, v: def }; refit(r, def.loft); CUR = [r];
    $('[data-sheet-name]').textContent = c.name;
    var ln = $('[data-sheet-line]'); if (ln) { ln.setAttribute('data-was', ln.getAttribute('data-was') || ln.textContent); ln.textContent = nudge(CART_N + 1); }
    var stp = $('[data-sheet-stamp]', sheet); if (stp) stp.textContent = phase === 'early' ? 'Early Black Friday' : stp.getAttribute('data-set');
    var ad = $('[data-sheet-add]', sheet); if (ad) { ad.setAttribute('data-was', ad.getAttribute('data-was') || ad.textContent); ad.textContent = 'Add to bag'; }
    sheet.classList.add('is-one'); sheetMode(false); drawSheet();
    sheet.hidden = false; document.body.classList.add('bf-lock');
  }
  /* what the next club gets you, said plainly */
  function nudge(n) {
    if (n <= 1) return 'Add one more club and take ' + money(off(2)) + ' off. Three gets ' + money(off(3)) + ' off.';
    if (n === 2) return 'That makes 2 in your bag: ' + money(off(2)) + ' off. One more and it\'s ' + money(off(3)) + ' off.';
    return 'That\'s ' + n + ' clubs: ' + money(off(3)) + ' off the lot.';
  }
  function closeSheet() { sheet.classList.remove('is-one'); var ad0 = $('[data-sheet-add]', sheet); if (ad0 && ad0.getAttribute('data-was')) ad0.textContent = ad0.getAttribute('data-was'); var stp = $('[data-sheet-stamp]', sheet); if (stp) stp.textContent = stp.getAttribute('data-set'); sheet.hidden = true; document.body.classList.remove('bf-lock'); CUR = null; sheet.classList.remove('is-next'); sheetMode(false); }
  function sheetMode(next) {
    ['[data-sheet-rows]', '[data-sheet-lines]', '[data-sheet-sum]', '.bf-r-total', '[data-sheet-add]'].forEach(function (q) { var el = $(q, sheet); if (el) el.hidden = next; });
    var f = $('[data-sheet-form]', sheet); if (f) f.hidden = !next;
  }
  function openNext(card) {
    var nc = card || $('[data-next]'); if (!nc) return;
    $('[data-sheet-name]').textContent = $('.bf-card-name', nc).textContent;
    var ln = $('[data-sheet-line]'); if (ln) { ln.setAttribute('data-was', ln.getAttribute('data-was') || ln.textContent); ln.textContent = $('.bf-card-line', nc).textContent; }
    /* the sign-up is tagged with what they asked about (the driver card, or a coming-soon set like the black Eclipse) */
    var sf = $('[data-sheet-form]', sheet); if (sf) { sf.setAttribute('data-source', card ? 'Black Friday page: ' + $('.bf-card-name', nc).textContent.trim() : 'Driver and irons list'); sf.setAttribute('data-list', sf.getAttribute('data-list0') || ''); }
    sheetMode(true); sheet.classList.add('is-next'); sheet.hidden = false; document.body.classList.add('bf-lock');
    setTimeout(function () { var f = $('[data-sheet-form] input', sheet); if (f) f.focus(); }, 50);
  }
  /* a coming-up tile's Notify me: the same sheet, tagged and listed for that tile */
  function openNotify(day) {
    $('[data-sheet-name]').textContent = $('.bf-day-h', day).textContent;
    var ln = $('[data-sheet-line]'), dl = $('.bf-day-l', day);
    if (ln) { ln.setAttribute('data-was', ln.getAttribute('data-was') || ln.textContent); ln.textContent = dl ? dl.textContent : ''; }
    var sf = $('[data-sheet-form]', sheet);
    if (sf) { sf.setAttribute('data-source', day.getAttribute('data-src') || 'Black Friday page'); sf.setAttribute('data-list', day.getAttribute('data-list') || sf.getAttribute('data-list0') || ''); var fb = $('[data-form-btn]', sf); if (fb) fb.textContent = cfg.notifyBtn; }
    var stp = $('[data-sheet-stamp]', sheet); if (stp) stp.textContent = $('.bf-day-k', day).firstChild.textContent;
    sheetMode(true); sheet.classList.add('is-next'); sheet.hidden = false; document.body.classList.add('bf-lock');
    setTimeout(function () { var f = $('[data-sheet-form] input', sheet); if (f) f.focus(); }, 50);
  }
  function seg(kind, j, pairs, cur) {
    return '<span class="bf-seg" role="group" aria-label="' + (kind === 'fin' ? 'Finish' : 'Hand') + '">' + pairs.map(function (p) {
      return '<button type="button" data-sr="' + kind + '" data-j="' + j + '" data-val="' + esc(p[0]) + '" aria-pressed="' + (p[0] === cur) + '">' + esc(p[1]) + '</button>'; }).join('') + '</span>';
  }
  var strike = function (c) { return c > 0 ? '<s>' + money(c) + '</s> ' : ''; };
  var PUTK = ['blade', 'mallet'].filter(function (pk) { return CLUBS.some(function (c) { return c.key === pk && c.variants.some(function (v) { return v.a; }); }); });
  function drawSheet() {
    if (!CUR) return;
    $('[data-sheet-rows]').innerHTML = CUR.map(function (r, j) {
      var fins = rowFins(r.key), c = r.club;
      var loft = !r.v ? '<span class="bf-out">None left in this one</span>'
        : r.opts.length > 1 ? '<select class="bf-sel" data-sheet-pick="' + j + '" aria-label="Loft">' + r.opts.map(function (v) { return '<option value="' + v.id + '"' + (v.id === r.v.id ? ' selected' : '') + '>' + esc(v.label || v.loft) + (isLow(v) ? ' · running low' : '') + '</option>'; }).join('') + '</select>'
        : '<span class="bf-fixed">' + esc(r.v.label || 'One loft') + '</span>';
      return '<div class="bf-sheet-row"><img src="' + esc(c.img) + '" alt=""><div class="bf-sr-main"><b>' + esc(c.name) + '</b>' + (c.cover ? '<small>Free head cover</small>' : '')
        + '<div class="bf-sr-ctl">' + ((r.key === 'mallet' || r.key === 'blade') && PUTK.length > 1 ? seg('key', j, PUTK.map(function (pk) { return [pk, pk === 'blade' ? 'Blade' : 'Mallet']; }), r.key) : '') + (fins.length > 1 ? seg('fin', j, fins.map(function (f) { return [f, f]; }), r.fin) : '') + seg('hand', j, [['R', 'Right'], ['L', 'Left']], r.hand) + loft + '</div></div>'
        + '<span class="bf-sr-p">' + (r.v ? money(r.v.p) : '') + '</span></div>';
    }).join('');
    var rows = CUR.filter(function (r) { return r.v; }), n = rows.length;
    var t = rows.reduce(function (a, r) { return a + r.v.p; }, 0), tw = rows.reduce(function (a, r) { return a + wasOf(r.v); }, 0), cut = off(n);
    var gifts = n >= giftMin && !cfg.giftsGone, covers = rows.filter(function (r) { return r.club.cover; }).length;
    var shipFree = t - cut >= cfg.ship, lines = [];
    lines.push(['Clubs (' + n + ')', money(tw), '']);
    if (tw > t) lines.push(['Sale prices', '−' + money(tw - t), 'is-cut']);
    if (cut) lines.push(['Black Friday, ' + n + (n >= 3 ? '+' : '') + ' clubs', '−' + money(cut), 'is-cut']);
    if (!noGifts) {
      lines.push(['Towel', gifts ? strike(cfg.worth.towel) + 'Free' : 'Free at 2 clubs', gifts ? 'is-free' : 'is-dim']);
      lines.push(['Divot tool', gifts ? strike(cfg.worth.divot) + 'Free' : 'Free at 2 clubs', gifts ? 'is-free' : 'is-dim']);
    }
    if (covers) lines.push(['Head cover' + (covers > 1 ? ' × ' + covers : ''), strike(cfg.worth.cover * covers) + 'Free', 'is-free']);
    lines.push(['Shipping', shipFree ? strike(cfg.shipCost) + 'Free' : 'From ' + money(cfg.shipCost), shipFree ? 'is-free' : 'is-dim']);
    $('[data-sheet-lines]').innerHTML = lines.map(function (l) { return '<li class="' + l[2] + '"><span>' + esc(l[0]) + '</span><b>' + l[1] + '</b></li>'; }).join('');
    var usual = tw + (gifts ? cfg.worth.towel + cfg.worth.divot : 0) + cfg.worth.cover * covers + (shipFree ? cfg.shipCost : 0);
    var today = t - cut;
    $('[data-sheet-sum]').innerHTML = usual > today ? '<span>Usually <s>' + money(usual) + '</s></span><span class="is-save">You save ' + money(usual - today) + '</span>' : '';
    $('[data-sheet-total]').textContent = money(today);
    var add = $('[data-sheet-add]'); if (add) { add.disabled = !n; if (!add.getAttribute('aria-busy')) add.textContent = !n ? 'Sold out in that hand' : sheet.classList.contains('is-one') ? 'Add to bag' : 'Add the set to bag'; }
    dd(sheet);
  }

  /* ---------------------------------------------------------------- what's coming: status + countdown from each tile's own dates */
  var cal = $('[data-cal]'), calFirst = true;
  var clk = function (ms) { var m = Math.floor(ms / 60000); return Math.floor(m / 1440) + 'd ' + two(Math.floor(m % 1440 / 60)) + 'h ' + two(m % 60) + 'm'; };
  function drawCal() {
    if (!cal) return;
    var now = Date.now(), firstOpen = null;
    $$('[data-day]', cal).forEach(function (d) {
      var st = Date.parse(d.getAttribute('data-start') || ''), un = Date.parse(d.getAttribute('data-until') || ''), cnt = d.getAttribute('data-count') || 'auto';
      var s = !st ? 'soon' : now < st ? 'from' : un && now >= un ? 'ended' : 'active';
      d.setAttribute('data-state', s);
      var pill = $('[data-day-st]', d), lab = pill && $('span', pill);
      if (pill) pill.className = 'bf-live is-sm' + (s === 'active' ? '' : s === 'ended' ? ' is-off' : ' is-soon');
      if (lab) lab.textContent = s === 'active' ? cfg.calSay.active : s === 'ended' ? cfg.calSay.ended : s === 'soon' ? cfg.calSay.soon : cfg.calSay.from + ' ' + (d.getAttribute('data-when') || '');
      /* countdowns only to the tile's real start or end */
      var to = 0, say = '';
      if (cnt === 'until' && un && now < un) { to = un; say = d.getAttribute('data-clk') || cfg.calSay.ends; }
      else if (cnt === 'auto' && s === 'from') { to = st; say = d.getAttribute('data-clk') || cfg.calSay.starts; }
      else if (cnt === 'auto' && s === 'active' && un) { to = un; say = cfg.calSay.ends; }
      var ck = $('[data-day-clk]', d); if (ck) { ck.hidden = !to; if (to) { $('[data-day-clk-l]', ck).textContent = say; $('[data-day-clk-t]', ck).textContent = clk(to - now); } }
      var shop = $('[data-day-shop]', d), nb = $('[data-day-notify]', d);
      if (shop) shop.hidden = s !== 'active';
      if (nb) nb.hidden = !(s === 'from' || s === 'soon');
      if (!firstOpen && s !== 'ended') firstOpen = d;
    });
    if (calFirst && firstOpen) { calFirst = false; var x = firstOpen.offsetLeft - cal.firstElementChild.offsetLeft; if (x > 0) cal.scrollLeft = x; }
    drawCalArrows();
  }
  function drawCalArrows() {
    if (!cal) return;
    var row = cal.parentNode, pv = $('[data-cal-prev]', row), nx = $('[data-cal-next]', row);
    if (pv) pv.disabled = cal.scrollLeft <= 4; if (nx) nx.disabled = cal.scrollLeft + cal.clientWidth >= cal.scrollWidth - 4;
  }
  if (cal) { cal.addEventListener('scroll', function () { clearTimeout(cal._t); cal._t = setTimeout(drawCalArrows, 120); }, { passive: true }); setInterval(drawCal, 30000); }

  /* ---------------------------------------------------------------- the shop: tabs, cards, meter */
  function drawHands() {
    $$('[data-hands]').forEach(function (box) {
      box.innerHTML = [['R', 'Right'], ['L', 'Left']].map(function (h) {
        return '<button type="button" class="bf-chip" data-hand="' + h[0] + '" aria-pressed="' + (HAND === h[0]) + '">' + h[1] + '-handed</button>'; }).join('');
    });
  }
  /* Nov 7 (Cole, phone): Takomo-style cards. One photo that fills its box (the shaft runs off the edge, never ends mid-air),
     the deal written on the photo, name + price, one button that opens the pick-your-loft sheet from the bottom (Primo-style quick add). */
  var SHIFT = { 'carver-gold': -9, 'carver-black': 5, 'mallet': -9, 'blade': -17, 'stryker': 5 };
  function shiftOf(src) { for (var k in SHIFT) if (String(src).indexOf('lg-card-' + k) > -1) return SHIFT[k]; return 0; }
  /* Nov 7 (Cole, "like Vice"): the tag says this club's own deal first. A price drop says "Save $X"; clubs at their everyday
     price lead with the 3-club deal. */
  function dealPill(price, was) {
    if (was > price) return '<span class="bf-pc-deal"><b>Save ' + money(was - price) + '</b><i>+ ' + money(off(3)) + ' off 3 clubs</i></span>';
    return '<span class="bf-pc-deal"><b>' + money(off(3)) + ' off 3 clubs</b><i>' + money(off(2)) + ' off 2</i></span>';
  }
  /* Nov 13 (Cole: "our quick add needs to be way better"): a wedge card shows its lofts; one tap puts that loft in the bag */
  function lofts(c, vs, i) {
    if (c.group !== 'wedges') return '';
    var av = vs.filter(function (v) { return v.a && v.loft; }); if (!av.length) return '';
    var nums = {}; av.forEach(function (v) { var n = parseInt(v.loft, 10); nums[n] = (nums[n] || 0) + 1; });
    return '<div class="bf-lofts" role="group" aria-label="Tap a loft to add it">' + av.map(function (v) { var n = parseInt(v.loft, 10); var lab = n + '&deg;' + (nums[n] > 1 ? ' ' + v.loft.replace(/^\d+/, '') : ''); return '<button type="button" class="bf-loft" data-loft-add="' + v.id + '">' + lab + '</button>'; }).join('') + '</div>';
  }
  function toast(n) {
    var t = document.querySelector('[data-tk-toast]'); if (!t) return;
    t.innerHTML = '<span>' + (n >= 3 ? 'Free wedge unlocked.' : n === 2 ? money(off(2)) + ' off unlocked. 1 more club for a free wedge.' : 'Added. 1 more club for ' + money(off(2)) + ' off.') + '</span><button type="button" data-open-bag>View bag</button>';
    t.hidden = false; clearTimeout(t._h); t._h = setTimeout(function () { t.hidden = true; }, 4200);
  }
  function kindOf(c) { return c.group === 'wedges' ? 'Forged wedge' : c.group === 'hybrid' ? 'Hybrid' : /mallet/i.test(c.name) ? 'Mallet putter' : /blade/i.test(c.name) ? 'Blade putter' : 'Putter'; }
  function cardHtml(c) {
    var hd = handOf(c), vs = clubVariants(c, null, hd);
    if (!vs.length) return '';
    var price = Math.min.apply(null, vs.map(function (v) { return v.p; })), was = Math.min.apply(null, vs.map(wasOf));
    var can = vs.some(function (v) { return v.a; }), i = CLUBS.indexOf(c);
    var lofted = c.group === 'wedges' && vs.filter(function (v) { return v.a && v.loft; }).length > 1;
    var html = '<article class="bf-pc tk-card' + (can ? '' : ' is-out') + '" data-ci="' + i + '"><div class="tk-card-tile"><a class="tk-card-ph" href="' + esc(c.url) + '"><img src="' + esc(c.img) + '" alt="' + esc(c.name) + '" loading="lazy">'
      + (was > price ? '<i class="tk-card-tag">Save ' + money(was - price) + '</i>' : '') + '</a>'
      + ''; var addBtn = (can ? '<button type="button" class="tk-add" ' + (vs.length > 1 ? 'data-quick="' + i + '"' : 'data-loft-add="' + vs.filter(function (v) { return v.a; })[0].id + '"') + ' aria-label="Add ' + esc(c.name) + '">Add to bag</button>' : ''); if (lofted) addBtn = ''; html += '</div>'
      + '<div class="tk-card-bd"><h3><a href="' + esc(c.url) + '">' + esc(c.name) + '</a></h3>' + (c.stars ? '<i class="tk-card-st">&#9733; ' + c.stars + '</i>' : '')
      + '<p class="tk-card-pr"><b>' + money(price) + '</b>' + (was > price ? ' <s>' + money(was) + '</s>' : '') + (can ? '' : ' <em>Sold out</em>') + '</p>' + addBtn + '</div>'
      + (lofted ? '<div class="tk-card-lofts"><p>Pick your loft</p>' + lofts(c, vs, i).replace('<div class="bf-lofts" role="group" aria-label="Tap a loft to add it">', '').replace(/<\/div>$/, '') + '<button type="button" class="bf-more" data-quick="' + i + '">Other grinds</button></div>' : '')
      + '</article>';
    return html;
  }
  function drawRows() {
    $$('[data-rows]').forEach(function (box) {
      var g = box.getAttribute('data-rows'); if (g === 'apparel') return;
      if (g !== 'wedges') { box.innerHTML = ''; box.hidden = true; return; }
      var list = CLUBS.filter(function (c) { return c.drop ? phase !== 'mail' : true; });
      var avail = function (c) { return clubVariants(c, null, handOf(c)).some(function (v) { return v.a; }); };
      box.innerHTML = list.filter(avail).map(function (c) { return cardHtml(c); }).join('');
    });
    dd(page);
  }
  function showTab(t) {
    $$('[data-tab]').forEach(function (b) { b.setAttribute('aria-selected', String(b.getAttribute('data-tab') === t)); });
    $$('[data-rows]').forEach(function (box) { box.hidden = box.getAttribute('data-rows') !== t; });
  }
  /* the deals: one wide card at a time; arrows on desktop, the swipe on phones, dots for both */
  var cars = $('[data-cars]'), track = cars && $('[data-cards]', cars), dots = cars && $('[data-cars-dots]', cars);
  function carsCards() { return track ? $$('.bf-card', track).filter(function (c) { return !c.hidden && c.offsetParent !== null && c.parentNode === track; }) : []; }
  function carsIdx() { var cs = carsCards(); if (!cs.length) return 0; var x = track.scrollLeft, best = 0; cs.forEach(function (c, i) { if (Math.abs(c.offsetLeft - x) < Math.abs(cs[best].offsetLeft - x)) best = i; }); return best; }
  function drawCars() {
    if (!cars) return;
    var cs = carsCards(), i = CI < 0 ? carsIdx() : CI;
    if (dots) dots.innerHTML = cs.map(function (c, j) { return '<i' + (j === i ? ' class="is-on"' : '') + '></i>'; }).join('');
    var pv = $('[data-cars-prev]', cars), nx = $('[data-cars-next]', cars);
    if (pv) pv.disabled = i <= 0; if (nx) nx.disabled = i >= cs.length - 1;
  }
  var CI = -1;
  function carsGo(d) { var cs = carsCards(), i = Math.max(0, Math.min(cs.length - 1, (CI < 0 ? carsIdx() : CI) + d)); CI = i; if (cs[i]) track.scrollTo({ left: cs[i].offsetLeft - track.offsetLeft, behavior: 'smooth' }); setTimeout(drawCars, 450); }
  if (track) { var tmr; track.addEventListener('scroll', function () { clearTimeout(tmr); tmr = setTimeout(function () { CI = -1; drawCars(); }, 160); }, { passive: true }); }
  /* round 11: the ladder meter reads the real bag (clubs already in it), not a tray on the page */
  var CART_N = 0;
  function drawMeter() {
    var n = CART_N;
    $$('.bf-meter li[data-m]').forEach(function (li) { var k = +li.getAttribute('data-m'); li.classList.toggle('is-on', n >= k && (k < 3 || n >= 3)); li.classList.toggle('is-next', n + 1 === k); });
  }
  function refreshMeter() {
    return fetch('/cart.js', { credentials: 'same-origin' }).then(function (r) { return r.json(); }).then(function (c) {
      CART_N = (c.items || []).reduce(function (a, i) { return a + (BY[i.variant_id] ? i.quantity : 0); }, 0); drawMeter();
    }).catch(function () {});
  }

  /* ---------------------------------------------------------------- the bar (retired in round 11: Add goes straight to the bag) */
  var bar = document.querySelector('[data-bf-bar]');
  function drawBar() {
    drawMeter();
    if (!bar) return;
    var n = TRAY.length;
    bar.hidden = true; TRAY = [];
    page.classList.toggle('has-bar', !bar.hidden);
    if (!n) return;
    var t = TRAY.reduce(function (a, id) { return a + BY[id].p; }, 0), cut = off(n);
    $('[data-bar-total]', bar).textContent = money(t - cut);
    $('[data-bar-sub]', bar).textContent = n + (n === 1 ? ' club' : ' clubs') + (cut ? ' · ' + money(cut) + ' off' : '') + (n >= giftMin && !cfg.giftsGone ? ' · towel + divot free' : '') + (t - cut >= cfg.ship ? ' · ships free' : '');
    var nu = $('[data-bar-nudge]', bar), msg = n === 1 ? 'One more club: ' + money(off(2)) + ' off' + (giftMin === 2 && !cfg.giftsGone ? ', towel and divot tool on us.' : '.') : n === 2 ? 'One more: ' + money(off(3)) + ' off and it ships free.' : '';
    nu.textContent = msg; nu.hidden = !msg;
  }

  /* ---------------------------------------------------------------- add to bag */
  function track(items) {
    var value = items.reduce(function (a, i) { return a + (BY[i.id] ? BY[i.id].p : 0) * i.quantity; }, 0) / 100;
    try { if (window.fbq) fbq('track', 'AddToCart', { value: value, currency: 'USD', content_type: 'product', content_ids: items.map(function (i) { return String(i.id); }), num_items: items.length }); } catch (e) {}
  }
  function addIds(ids, btn, quiet) {
    var m = {}; ids.forEach(function (id) { m[id] = (m[id] || 0) + 1; });
    var items = Object.keys(m).map(function (id) { return { id: +id, quantity: m[id] }; });
    if (btn) btn.setAttribute('aria-busy', 'true');
    /* Nov 13: stay on the page. Use the bag drawer when it has loaded (it loads late); otherwise add quietly and let the toast + meter say what happened */
    var waitBag = new Promise(function (res) { var n = 0; (function w() { if (window.LuckyBag && LuckyBag.add) return res(true); if (++n > 40) return res(false); setTimeout(w, 100); })(); });
    var go = waitBag.then(function (has) {
      if (has) return LuckyBag.add(items, { open: !quiet });
      return fetch('/cart/add.js', { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify({ items: items }) })
        .then(function (r) { if (!r.ok) throw r; document.dispatchEvent(new CustomEvent('cart:refresh')); if (!quiet && window.LuckyBag && LuckyBag.open) LuckyBag.open(); });
    });
    return Promise.resolve(go).then(function () {
      track(items);
      if (btn) { var was = btn.textContent; btn.removeAttribute('aria-busy'); btn.textContent = 'In your bag'; setTimeout(function () { btn.textContent = was; }, 1800); }
    }).catch(function () { if (btn) { btn.removeAttribute('aria-busy'); btn.textContent = 'Try again'; } });
  }
  function emptyTray() { TRAY = []; setTimeout(function () { drawRows(); drawBar(); }, 1800); }

  /* ---------------------------------------------------------------- dropdowns: Lucky's own list over the native select */
  var DDL = null;
  function dd(root) {
    $$('select.bf-sel', root || page).forEach(function (sel) {
      var w = sel.parentNode;
      if (!w.classList.contains('bf-dd')) {
        w = document.createElement('span'); w.className = 'bf-dd'; sel.parentNode.insertBefore(w, sel); w.appendChild(sel);
        sel.tabIndex = -1; sel.setAttribute('aria-hidden', 'true');
        var b = document.createElement('button'); b.type = 'button'; b.className = 'bf-dd-btn'; b.setAttribute('aria-haspopup', 'listbox'); b.setAttribute('aria-expanded', 'false');
        b.setAttribute('aria-label', sel.getAttribute('aria-label') || 'Choose'); w.appendChild(b);
      }
      var o = sel.options[sel.selectedIndex]; w.querySelector('.bf-dd-btn').textContent = o ? o.text : '';
    });
  }
  function ddClose() { if (!DDL) return; var b = DDL._w.querySelector('.bf-dd-btn'); b.setAttribute('aria-expanded', 'false'); DDL.remove(); DDL = null; }
  function ddOpen(w) {
    ddClose();
    var sel = w.querySelector('select'), b = w.querySelector('.bf-dd-btn'), ul = document.createElement('ul');
    ul.className = 'bf-dd-list'; ul.setAttribute('role', 'listbox'); ul.setAttribute('aria-label', b.getAttribute('aria-label'));
    [].forEach.call(sel.options, function (o, i) { ul.insertAdjacentHTML('beforeend', '<li role="option" tabindex="-1" data-ddi="' + i + '" aria-selected="' + o.selected + '"' + (o.disabled ? ' aria-disabled="true"' : '') + '>' + esc(o.text) + '</li>'); });
    document.body.appendChild(ul); DDL = ul; ul._w = w; b.setAttribute('aria-expanded', 'true');
    if (window.innerWidth >= 750) {
      var rc = b.getBoundingClientRect(), below = window.innerHeight - rc.bottom;
      ul.style.left = rc.left + 'px'; ul.style.minWidth = rc.width + 'px';
      if (below < 280 && rc.top > below) { ul.style.bottom = (window.innerHeight - rc.top + 6) + 'px'; } else { ul.style.top = (rc.bottom + 6) + 'px'; }
    }
    var cur = ul.querySelector('[aria-selected="true"]') || ul.firstChild; if (cur) { cur.focus(); cur.scrollIntoView({ block: 'nearest' }); }
  }
  function ddPick(li) {
    if (li.getAttribute('aria-disabled') === 'true') return;
    var w = DDL._w, sel = w.querySelector('select'); sel.selectedIndex = +li.getAttribute('data-ddi');
    ddClose(); dd(w.parentNode); sel.dispatchEvent(new Event('change', { bubbles: true })); var b = w.querySelector('.bf-dd-btn'); if (b) b.focus();
  }
  document.addEventListener('click', function (e) {
    var li = e.target.closest('.bf-dd-list [data-ddi]'); if (li && DDL) { ddPick(li); return; }
    var b = e.target.closest('.bf-dd-btn'); if (b) { var w = b.parentNode; if (DDL && DDL._w === w) ddClose(); else ddOpen(w); return; }
    if (DDL && !e.target.closest('.bf-dd-list')) ddClose();
  });
  document.addEventListener('keydown', function (e) {
    if (!DDL) return;
    var li = document.activeElement && document.activeElement.closest && document.activeElement.closest('.bf-dd-list [data-ddi]');
    if (e.key === 'Escape') { e.stopPropagation(); var b = DDL._w.querySelector('.bf-dd-btn'); ddClose(); b.focus(); return; }
    if (!li) return;
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); var n = e.key === 'ArrowDown' ? li.nextElementSibling : li.previousElementSibling; if (n) n.focus(); }
    if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); ddPick(li); }
  }, true);
  window.addEventListener('scroll', function () { if (DDL && window.innerWidth >= 750) ddClose(); }, { passive: true });
  window.addEventListener('resize', ddClose);

  page.addEventListener('click', function (e) {
    var el;
    if (el = e.target.closest('[data-card][data-set]')) {
      if (el.classList.contains('is-soon')) { openNext(el); return; }
      openSheet(+el.getAttribute('data-set'), el.getAttribute('data-name')); return;
    }
    if (el = e.target.closest('[data-day-notify]')) { openNotify(el.closest('[data-day]')); return; }
    if (el = e.target.closest('[data-cal-prev],[data-cal-next]')) { cal.scrollBy({ left: (el.hasAttribute('data-cal-next') ? 1 : -1) * Math.max(280, cal.clientWidth * .8), behavior: 'smooth' }); return; }
    if (el = e.target.closest('[data-cars-prev]')) { carsGo(-1); return; }
    if (el = e.target.closest('[data-cars-next]')) { carsGo(1); return; }
    if (el = e.target.closest('[data-card][data-next]')) { openNext(); return; }
    if (el = e.target.closest('a[data-card].is-soon')) { e.preventDefault(); openNext(el); return; }
    if (e.target.closest('[data-sheet-close]')) { closeSheet(); return; }
    if (el = e.target.closest('[data-sr]')) { var r = CUR && CUR[+el.getAttribute('data-j')]; if (r) { r[el.getAttribute('data-sr')] = el.getAttribute('data-val'); refit(r); drawSheet(); } return; }
    if (el = e.target.closest('[data-sheet-add]')) { if (CUR) addIds(CUR.filter(function (r) { return r.v; }).map(function (r) { return r.v.id; }), el).then(function () { return refreshMeter(); }).then(function () { toast(CART_N); setTimeout(closeSheet, 1200); }); return; }
    if (el = e.target.closest('[data-rv-prev],[data-rv-next]')) { var rt = $('[data-rv]'); rt.scrollBy({ left: (el.hasAttribute('data-rv-next') ? 1 : -1) * rt.clientWidth * .8, behavior: 'smooth' }); return; }
    if (el = e.target.closest('[data-lofts-open]')) { var cd = el.closest('.tk-card'), lp = cd && cd.querySelector('.tk-card-lofts'); if (lp) { var open = lp.hidden; $$('.tk-card-lofts').forEach(function (x) { x.hidden = true; }); lp.hidden = !open; cd.classList.toggle('is-open', open); } return; }
    if (el = e.target.closest('[data-open-bag]')) { if (window.LuckyBag) LuckyBag.open(); else location.href = '/cart'; return; }
    if (el = e.target.closest('[data-loft-add]')) { addIds([+el.getAttribute('data-loft-add')], el, true).then(function () { return refreshMeter(); }).then(function () { toast(CART_N); }); return; }
    if (el = e.target.closest('[data-quick]')) { openClub(+el.getAttribute('data-quick')); return; }
    if (el = e.target.closest('[data-tab]')) { showTab(el.getAttribute('data-tab')); return; }
    if (el = e.target.closest('[data-chand]')) { CH[el.getAttribute('data-ckey')] = el.getAttribute('data-chand'); drawRows(); return; }
    if (el = e.target.closest('[data-gtab]')) { var g = el.getAttribute('data-gtab'), gs = el.getAttribute('data-gset'); $$('[data-gtab][data-gset="' + gs + '"]').forEach(function (b) { b.setAttribute('aria-selected', String(b === el)); }); $$('[data-grow][data-gset="' + gs + '"]').forEach(function (r) { r.hidden = r.getAttribute('data-grow') !== g; }); return; }
    if (el = e.target.closest('[data-row-prev],[data-row-next]')) { var tr = $('[data-row-track]', el.closest('.bf-row')); tr.scrollBy({ left: (el.hasAttribute('data-row-next') ? 1 : -1) * tr.clientWidth * .9, behavior: 'smooth' }); return; }
    if (el = e.target.closest('[data-hand]')) {
      HAND = el.getAttribute('data-hand'); try { localStorage.setItem('lg_hand', HAND); } catch (x) {}
      TRAY = []; drawHands(); drawRows(); drawCards(); drawBar();
      return;
    }
    if (el = e.target.closest('[data-add]')) {
      var pc = el.closest('.bf-pc'), pk = $('[data-pick]', pc), id = pk ? +pk.value : 0;
      if (!BY[id] || !BY[id].a) return;
      /* round 11: straight into the bag, the drawer opens, the ladder meter follows */
      addIds([id], el).then(refreshMeter); return;
    }
    if (el = e.target.closest('[data-polo-add]')) { var sel = $('select', el.closest('.bf-pc')); if (sel && sel.value) addIds([+sel.value], el); return; }
  });
  page.addEventListener('change', function (e) {
    var sel = e.target.closest('[data-sheet-pick]'); if (!sel || !CUR) return;
    var r = CUR[+sel.getAttribute('data-sheet-pick')]; r.v = BY[+sel.value] || r.v; drawSheet();
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && CUR) closeSheet(); });
  if (bar) bar.addEventListener('click', function (e) {
    var b = e.target.closest('[data-bar-add]'); if (!b || !TRAY.length) return;
    addIds(TRAY.slice(), b).then(emptyTray);
  });

  /* ---------------------------------------------------------------- the lists (Klaviyo client API, same as the giveaway page) */
  $$('[data-bf-form]').forEach(function (form) {
    /* Nov 3: the list is read at submit, so each tile's own list (or the page's fallback list) is the one used */
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var em = form.querySelector('[name=email]'), msg = $('[data-bf-form-msg]', form), email = em.value.trim();
      var say = function (t) { msg.textContent = t; msg.hidden = !t; };
      var list = form.getAttribute('data-list') || cfg.klaviyo.list;
      if (!cfg.klaviyo.key || !list) { say('That did not go through. Try once more?'); return; }
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) { say('That email looks off. Try it again?'); em.focus(); return; }
      var btn = form.querySelector('[type=submit]'); btn.disabled = true;
      fetch('https://a.klaviyo.com/client/subscriptions/?company_id=' + encodeURIComponent(cfg.klaviyo.key), {
        method: 'POST', headers: { 'Content-Type': 'application/vnd.api+json', 'revision': '2025-07-15' },
        body: JSON.stringify({ data: { type: 'subscription', attributes: { custom_source: form.getAttribute('data-source') || 'Black Friday page',
          profile: { data: { type: 'profile', attributes: { email: email, subscriptions: { email: { marketing: { consent: 'SUBSCRIBED' } } } } } } },
          relationships: { list: { data: { type: 'list', id: list } } } } })
      }).then(function (r) { if (!r.ok && r.status !== 202) throw r; say('You\'re on it. Watch your inbox.'); em.value = ''; try { if (window.fbq) fbq('track', 'Lead'); } catch (x) {} })
        .catch(function () { say('That didn\'t go through. Try once more?'); btn.disabled = false; });
    });
  });

  /* Klaviyo's free-shipping pop-up covers the hero for postcard visitors; keep it off this page */
  new MutationObserver(function () {
    $$('div[role="dialog"][aria-label*="POPUP" i], .needsclick.kl-private-reset-css-Xuajs1', document).forEach(function (el) {
      if (el.closest('[data-bf-page]')) return;
      var root = el.closest('.needsclick') || el; root.style.display = 'none';
    });
  }).observe(document.body, { childList: true, subtree: true });

  drawHands(); drawCal(); drawCards(); drawRows(); drawBar(); drawCars(); dd(page); refreshMeter();
  window.addEventListener('resize', function () { drawCars(); drawCalArrows(); });
})();

/* Nov 14: driver + irons first-access sign-up (Klaviyo client API, public key only) */
(function () {
  document.addEventListener('submit', function (e) {
    var f = e.target.closest && e.target.closest('[data-launch-form]'); if (!f) return;
    e.preventDefault();
    var em = f.querySelector('input[type=email]').value.trim(), btn = f.querySelector('button'); if (!em) return;
    btn.disabled = true; btn.textContent = 'Adding you...';
    fetch('https://a.klaviyo.com/client/subscriptions/?company_id=SquHGF', { method: 'POST', headers: { 'Content-Type': 'application/vnd.api+json', revision: '2025-07-15' },
      body: JSON.stringify({ data: { type: 'subscription', attributes: { custom_source: f.getAttribute('data-src'), profile: { data: { type: 'profile', attributes: { email: em, subscriptions: { email: { marketing: { consent: 'SUBSCRIBED' } } } } } } },
        relationships: { list: { data: { type: 'list', id: f.getAttribute('data-list') } } } } }) })
      .then(function (r) { if (!r.ok) throw r; f.querySelector('input').hidden = true; btn.hidden = true; f.querySelector('.tk-launch-ok').hidden = false; })
      .catch(function () { btn.disabled = false; btn.textContent = 'Try again'; });
  });
})();
