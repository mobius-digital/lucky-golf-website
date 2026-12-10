/* The giveaway page (sections/lg-giveaway.liquid).
   Entering subscribes the email (and phone, with text consent) to the giveaway
   list in Klaviyo, stamps the profile with the entrant's buddy code (gw_code)
   and, when they came in on a buddy's link, that buddy's code (gw_ref), and
   tracks a "Giveaway Entered" event. The code comes from the email, so the
   same person always gets the same link. Entries are counted at the draw.
   After entering, the video-post bonus takes one Instagram or TikTok link:
   it is stamped on the profile as gw_post (with gw_post_at) and tracked as a
   "Giveaway Post Submitted" event; staff check each post before the draw. */
(function () {
  var root = document.querySelector('[data-gw]'); if (!root) return;
  var $ = function (s) { return root.querySelector(s); };
  var LGc = window.LG || {}, KL = LGc.klaviyo, REV = '2025-07-15';
  var LIST = root.getAttribute('data-list'), SRC = root.getAttribute('data-source') || 'Giveaway';
  var PB = +root.getAttribute('data-phone-bonus') || 0;
  var KEY = 'lg_gw_v1';

  /* the site-wide 15% off pop-up (Alia) covers the entry form on phones: not on this page */
  var popGone = 0;
  var killPop = function () {
    var p = document.querySelector('body > [id^="alia-root"]');
    if (p) { p.remove(); popGone = Date.now(); }
    /* it also locks the page scroll; undo that for a few seconds after it goes */
    if (popGone && Date.now() - popGone < 8000 && document.body.style.overflow === 'hidden') document.body.style.overflow = '';
  };
  killPop();
  new MutationObserver(killPop).observe(document.body, { childList: true, attributes: true, attributeFilter: ['style'] });
  var form = $('[data-gw-form]'), done = $('[data-gw-done]'), closed = $('[data-gw-closed]'), err = $('[data-gw-err]');

  function load() { try { return JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { return {}; } }
  function save(o) { try { localStorage.setItem(KEY, JSON.stringify(o)); } catch (e) {} }
  var st = load();

  /* cyrb53: a short, stable code per email (8 chars) */
  function codeFor(str) {
    str = str.trim().toLowerCase();
    var h1 = 0xdeadbeef, h2 = 0x41c6ce57;
    for (var i = 0, ch; i < str.length; i++) { ch = str.charCodeAt(i); h1 = Math.imul(h1 ^ ch, 2654435761); h2 = Math.imul(h2 ^ ch, 1597334677); }
    h1 = Math.imul(h1 ^ (h1 >>> 16), 2246822507) ^ Math.imul(h2 ^ (h2 >>> 13), 3266489909);
    h2 = Math.imul(h2 ^ (h2 >>> 16), 2246822507) ^ Math.imul(h1 ^ (h1 >>> 13), 3266489909);
    var n = 4294967296 * (2097151 & h2) + (h1 >>> 0);
    return ('00000000' + n.toString(36)).slice(-8);
  }

  /* who sent them: ?ref=CODE, remembered until they enter */
  var q = null;
  try { q = new URLSearchParams(location.search).get('ref'); } catch (e) {}
  if (q && /^[a-z0-9]{6,10}$/i.test(q)) { q = q.toLowerCase(); if (!st.code) { st.ref = q; save(st); } }
  if (st.ref && !st.code) { var fl = $('[data-gw-from]'); if (fl) fl.hidden = false; }

  /* days left in the eyebrow, and the closed state */
  var ends = Date.parse(root.getAttribute('data-ends') || '');
  if (!isNaN(ends)) {
    var left = ends - Date.now(), lf = $('[data-gw-left]');
    if (left <= 0) { form.hidden = true; done.hidden = true; closed.hidden = false; return; }
    var d = Math.ceil(left / 864e5);
    if (lf) { lf.textContent = d <= 1 ? 'Last day' : d + ' days left'; lf.hidden = false; }
  }

  function phoneE164(v) {
    var n = (v || '').replace(/\D/g, '');
    if (n.length === 11 && n[0] === '1') n = n.slice(1);
    return n.length === 10 ? '+1' + n : null;
  }
  var okEmail = function (v) { return /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v || ''); };
  function kl(path, body) {
    return fetch('https://a.klaviyo.com/client/' + path + '/?company_id=' + encodeURIComponent(KL), {
      method: 'POST', headers: { 'Content-Type': 'application/vnd.api+json', 'revision': REV }, body: JSON.stringify(body) })
      .then(function (r) { if (!r.ok && r.status !== 202) throw r; });
  }
  function subscribe(email, phone) {
    var subs = { email: { marketing: { consent: 'SUBSCRIBED' } } };
    var a = { email: email, subscriptions: subs };
    if (phone) { a.phone_number = phone; subs.sms = { marketing: { consent: 'SUBSCRIBED' } }; }
    return kl('subscriptions', { data: { type: 'subscription', attributes: { custom_source: SRC,
      profile: { data: { type: 'profile', attributes: a } } }, relationships: { list: { data: { type: 'list', id: LIST } } } } });
  }

  /* the phone's text consent shows once a number is typed */
  var ph = form.querySelector('[name=phone]'), sms = $('[data-gw-sms]');
  ph.addEventListener('input', function () { sms.hidden = !ph.value.trim(); });

  function showErr(m) { err.textContent = m; err.hidden = !m; }

  /* tell Meta about each entry so the giveaway ads (optimized for Lead) can find more people like them */
  function metaLead() {
    try {
      var P = '2196329423966853';
      if (!window.fbq) {
        var n = window.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
        if (!window._fbq) window._fbq = n; n.push = n; n.loaded = true; n.version = '2.0'; n.queue = [];
        var t = document.createElement('script'); t.async = true; t.src = 'https://connect.facebook.net/en_US/fbevents.js';
        document.head.appendChild(t);
      }
      if (!window.__lgGwPx) { window.fbq('init', P); window.__lgGwPx = 1; }
      window.fbq('trackSingle', P, 'Lead', { content_name: 'Fit Your Foursome' });
    } catch (e) {}
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault(); showErr('');
    var em = form.querySelector('[name=email]'), email = em.value.trim();
    if (!okEmail(email)) { showErr('That email looks off. Try it again?'); em.focus(); return; }
    var phone = null;
    if (ph.value.trim()) { phone = phoneE164(ph.value); if (!phone) { showErr('Phone needs to be a 10-digit US number, or leave it empty.'); ph.focus(); return; } }
    var code = codeFor(email), ref = st.ref && st.ref !== code ? st.ref : null;
    var btn = form.querySelector('[type=submit]'); btn.disabled = true;
    var props = { gw_code: code, gw_entered: new Date().toISOString() };
    if (ref) props.gw_ref = ref;
    var finish = function (withPhone) {
      st = { code: code, email: email, phone: !!withPhone, ref: ref || st.ref || null };
      save(st); showDone(); btn.disabled = false; metaLead();
    };
    if (!KL || !LIST) { finish(!!phone); return; }
    /* text consent can fail on its own (bad number, SMS not set up): fall back to email only */
    subscribe(email, phone).then(function () { return !!phone; }, function () {
      if (!phone) throw 0; return subscribe(email, null).then(function () { return false; });
    }).then(function (withPhone) {
      props.gw_sms = withPhone;
      var prof = { email: email, properties: props };
      return Promise.all([
        kl('profiles', { data: { type: 'profile', attributes: prof } }).catch(function () {}),
        kl('events', { data: { type: 'event', attributes: { properties: props,
          metric: { data: { type: 'metric', attributes: { name: 'Giveaway Entered' } } },
          profile: { data: { type: 'profile', attributes: { email: email } } } } } }).catch(function () {})
      ]).then(function () { finish(withPhone); });
    }).catch(function () { btn.disabled = false; showErr("That didn't go through. Try again?"); });
  });

  function link() { return location.origin + location.pathname + '?ref=' + st.code; }
  function showDone() {
    var n = 1 + (st.phone ? PB : 0);
    $('[data-gw-n]').textContent = n;
    $('[data-gw-nl]').textContent = n === 1 ? 'entry' : 'entries';
    var url = link(), msg = (root.getAttribute('data-share') || '') + ' ' + url;
    $('[data-gw-link]').value = url;
    var ios = /iP(hone|ad|od)/.test(navigator.userAgent);
    $('[data-gw-text]').href = 'sms:' + (ios ? '&' : '?') + 'body=' + encodeURIComponent(msg);
    if (navigator.share) { var sh = $('[data-gw-share]'); sh.hidden = false; sh.onclick = function () { navigator.share({ text: msg.replace(url, '').trim(), url: url }).catch(function () {}); }; }
    form.hidden = true; done.hidden = false;
    renderPost();
  }

  /* the video-post bonus */
  var pf = $('[data-gw-post-form]'), pok = $('[data-gw-post-ok]'), perr = $('[data-gw-post-err]');
  function renderPost() {
    if (!pf) return;
    var has = !!st.post;
    pf.hidden = has; pok.hidden = !has;
    if (!has) pf.querySelector('[name=post]').value = '';
  }
  /* an Instagram or TikTok post link, cleaned up; null if it isn't one */
  function postUrl(v) {
    v = (v || '').trim(); if (!v) return null;
    if (!/^https?:\/\//i.test(v)) v = 'https://' + v;
    var u; try { u = new URL(v); } catch (e) { return null; }
    var h = u.hostname.toLowerCase().replace(/^(www|m)\./, '');
    var ig = h === 'instagram.com' && /^\/(p|reel|reels|tv)\/[^/]+/.test(u.pathname);
    var tt = (h === 'tiktok.com' && /\/video\/\d+/.test(u.pathname)) || ((h === 'vm.tiktok.com' || h === 'vt.tiktok.com') && u.pathname.length > 2) || (h === 'tiktok.com' && /^\/t\/[^/]+/.test(u.pathname));
    if (!ig && !tt) return null;
    return 'https://' + u.hostname.toLowerCase() + u.pathname;
  }
  if (pf) {
    pf.addEventListener('submit', function (e) {
      e.preventDefault(); perr.hidden = true;
      var inp = pf.querySelector('[name=post]'), url = postUrl(inp.value);
      if (!url) { perr.textContent = 'Paste the link to your Instagram or TikTok post. It should look like instagram.com/reel/... or tiktok.com/@you/video/...'; perr.hidden = false; inp.focus(); return; }
      if (!st.email) { perr.textContent = 'Enter the giveaway first, then add your post.'; perr.hidden = false; return; }
      var b = pf.querySelector('[type=submit]'); b.disabled = true;
      var props = { gw_post: url, gw_post_at: new Date().toISOString() };
      var ok = function () { st.post = url; save(st); b.disabled = false; renderPost(); };
      if (!KL) { ok(); return; }
      Promise.all([
        kl('profiles', { data: { type: 'profile', attributes: { email: st.email, properties: props } } }),
        kl('events', { data: { type: 'event', attributes: { properties: props,
          metric: { data: { type: 'metric', attributes: { name: 'Giveaway Post Submitted' } } },
          profile: { data: { type: 'profile', attributes: { email: st.email } } } } } }).catch(function () {})
      ]).then(ok, function () { b.disabled = false; perr.textContent = "That didn't go through. Try again?"; perr.hidden = false; });
    });
    var pc = $('[data-gw-post-change]');
    if (pc) pc.addEventListener('click', function () { st.post = null; save(st); renderPost(); pf.querySelector('[name=post]').focus(); });
  }
  $('[data-gw-copy]').addEventListener('click', function () {
    var i = $('[data-gw-link]'), b = this;
    var ok = function () { b.textContent = 'Copied'; b.setAttribute('data-done', ''); setTimeout(function () { b.textContent = 'Copy'; b.removeAttribute('data-done'); }, 1800); };
    if (navigator.clipboard) navigator.clipboard.writeText(i.value).then(ok, function () { i.select(); });
    else { i.select(); try { document.execCommand('copy'); ok(); } catch (x) {} }
  });
  var cb = $('[data-gw-code]');
  if (cb) cb.addEventListener('click', function () {
    var b = this, c = b.getAttribute('data-gw-code');
    var ok = function () { b.textContent = 'Copied'; setTimeout(function () { b.textContent = 'Copy code'; }, 1800); };
    if (navigator.clipboard) navigator.clipboard.writeText(c).then(ok, function () {}); else ok();
  });
  $('[data-gw-again]').addEventListener('click', function () {
    st = { ref: st.ref }; save(st); done.hidden = true; form.hidden = false; form.querySelector('[name=email]').focus();
  });

  if (st.code) showDone();
})();
