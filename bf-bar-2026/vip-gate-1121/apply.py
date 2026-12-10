# Nov 21 (Cole): VIP early access Tue Nov 24 8am CT behind password LUCKY26, everyone Thu Nov 26 6pm CT.
# Edits the live copies in this folder in place. Run once.
import io, os, re
H = os.path.dirname(os.path.abspath(__file__))
def rd(p): return io.open(os.path.join(H, p), encoding='utf-8').read()
def wr(p, s): io.open(os.path.join(H, p), 'w', encoding='utf-8', newline='').write(s)
def sub(s, a, b, n=1):
    c = s.count(a)
    assert c == n, (a[:80], c)
    return s.replace(a, b)

LIST = '2026-11-24T08:00:00-06:00'
LIVE = '2026-11-26T18:00:00-06:00'

# ---------- Black Friday page settings
p = 'templates/page.black-friday.json'; s = rd(p)
s = sub(s, '"list_start": "2026-11-24T00:00:00-06:00",', '"list_start": "%s",\n        "live_start": "%s",' % (LIST, LIVE))
s = sub(s, '"when": "Nov 24",\n            "start": "2026-11-24T00:00:00-06:00",\n            "until": "2026-11-24T00:00:00-06:00",',
        '"when": "Nov 26",\n            "start": "%s",\n            "until": "%s",' % (LIVE, LIVE))
s = sub(s, 'Towels and divot tools are 25% off for everyone else from Nov 24.', 'Towels and divot tools are 25% off for everyone else on Black Friday.')
wr(p, s)

# ---------- Black Friday page section: the "soon" hero names Thursday
p = 'sections/lg-bfcm.liquid'; s = rd(p)
s = sub(s, "'Black Friday · starts Tuesday, Nov 24'", "'Black Friday · starts Thursday, Nov 26'")
s = sub(s, 'Starts Tuesday, Nov 24.', 'Starts Thursday at 6pm CT.')
wr(p, s)

# ---------- Black Friday page script: the list phase is behind the password
p = 'assets/lg-bfcm.js'; s = rd(p)
old_gate = s[s.index("  /* Nov 17: Nov 24 to Thu 6pm Central is VIP early access by code"):s.index("  if (window.BF_REVIEW_PHASE)")]
new_gate = r'''  /* Nov 21 (Cole): Tue 8am to Thu 6pm Central is VIP early access behind the password (LUCKY26, sent by email and text).
     No password: "Check if you're on the list" takes email + phone + texting consent, joins the list, shows the password. */
  var PASS = 'LUCKY26', gated = false;
  var isVip = function () { try { return localStorage.getItem('lg_vip') === '1' || sessionStorage.getItem('lg_vip') === '1'; } catch (e) { return false; } };
  var setVip = function () { try { localStorage.setItem('lg_vip', '1'); sessionStorage.setItem('lg_vip', '1'); } catch (e) {} };
  if (phase === 'list') {
    if ((q.get('pw') || '').toUpperCase() === PASS) setVip();
    if (!isVip()) { phase = 'soon'; gated = true; }
  }
'''
s = s.replace(old_gate, new_gate)
# the list phase now says "No code" like Black Friday itself (the deal is automatic); only postcard visitors see a code
s = sub(s, "if (phase === 'mail' || phase === 'list') { var en = document.querySelector('[data-bf-ends]');", "if (phase === 'mail') { var en = document.querySelector('[data-bf-ends]');")
s = sub(s, "  if (want && (phase === 'mail' || phase === 'list')) {", "  if (phase === 'list' && ticket) ticket.hidden = true;\n  if (want && phase === 'mail') {")
# the gate itself, drawn over the top of the page while gated
gate_js = r'''
  /* ---------------------------------------------------------------- VIP gate (Nov 21) */
  if (gated) (function () {
    var css = '.vg{max-width:560px;margin:28px auto 8px;padding:28px 22px;border-radius:14px;background:#111a15;color:#f4f3f0;text-align:center;box-shadow:0 20px 60px rgba(0,0,0,.25)}'
      + '.vg-k{margin:0 0 8px;font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#EDD27C}'
      + '.vg h2{margin:0 0 10px;font-size:28px;line-height:1.1}.vg p{margin:0 0 18px;color:rgba(244,243,240,.8);font-size:15px;line-height:1.5}'
      + '.vg form{display:grid;gap:10px;text-align:left}.vg input[type=text],.vg input[type=email],.vg input[type=tel]{width:100%;min-height:48px;padding:0 14px;border:1px solid rgba(244,243,240,.25);border-radius:8px;background:#0b1210;color:#f4f3f0;font:inherit;font-size:16px;box-sizing:border-box}'
      + '.vg button{min-height:48px;border:0;border-radius:8px;background-image:linear-gradient(90deg,#C29A2B,#EDD27C);background-origin:border-box;color:#0B1911;font:inherit;font-size:14px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;cursor:pointer}'
      + '.vg-link{display:inline-block;margin-top:16px;border:0;background:none;color:#EDD27C;font:inherit;font-size:14px;text-decoration:underline;cursor:pointer;min-height:0}'
      + '.vg label{display:flex;gap:10px;align-items:flex-start;font-size:12px;line-height:1.45;color:rgba(244,243,240,.7)}.vg label input{margin-top:2px;flex:none;width:18px;height:18px}'
      + '.vg-err{margin:0;color:#ff9b8a;font-size:13px;text-align:center}.vg-pw{display:inline-block;margin:6px 0 14px;padding:10px 18px;border:1px dashed #EDD27C;border-radius:8px;font-size:22px;font-weight:800;letter-spacing:.12em;color:#EDD27C}';
    var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
    var box = document.createElement('section'); box.className = 'vg'; box.setAttribute('aria-labelledby', 'vg-h');
    box.innerHTML = '<p class="vg-k">VIP early access</p><h2 id="vg-h">Enter your password to shop.</h2>'
      + '<p>Black Friday is open to the VIP list first. Everyone else gets in Thursday at 6pm CT.</p>'
      + '<form data-vg-pw novalidate><input type="text" name="pw" autocomplete="off" autocapitalize="characters" placeholder="Password" aria-label="Password"><button type="submit">Unlock Black Friday</button><p class="vg-err" data-vg-err hidden></p></form>'
      + '<button type="button" class="vg-link" data-vg-open>No password? Check if you\'re on the list</button>'
      + '<form data-vg-join novalidate hidden style="margin-top:16px"><input type="email" name="email" autocomplete="email" placeholder="Email" aria-label="Email"><input type="tel" name="phone" autocomplete="tel" placeholder="Phone number" aria-label="Phone number">'
      + '<label><input type="checkbox" name="ok"><span>Text me the password and Black Friday deals. By checking this box you agree to get marketing texts from Lucky Golf. Msg and data rates may apply. Reply STOP to stop.</span></label>'
      + '<button type="submit">Check if I\'m in</button><p class="vg-err" data-vg-jerr hidden></p></form>'
      + '<div data-vg-done hidden><p style="margin:14px 0 0">You\'re in. Here\'s your password:</p><div class="vg-pw">' + PASS + '</div><br><button type="button" data-vg-go style="padding:0 22px">Shop Black Friday</button></div>';
    page.insertBefore(box, page.firstChild);
    var unlock = function () { setVip(); location.reload(); };
    var pf = box.querySelector('[data-vg-pw]'), err = box.querySelector('[data-vg-err]');
    pf.addEventListener('submit', function (e) {
      e.preventDefault();
      var v = (pf.pw.value || '').trim().toUpperCase();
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
        method: 'POST', headers: { 'Content-Type': 'application/json', revision: '2024-10-15' },
        body: JSON.stringify({ data: { type: 'subscription', attributes: { custom_source: 'Black Friday VIP gate',
          profile: { data: { type: 'profile', attributes: { email: em, phone_number: '+1' + ph, subscriptions: subs } } } },
          relationships: { list: { data: { type: 'list', id: 'W9h4gY' } } } } })
      }).then(function (r) {
        if (!r.ok && r.status !== 202) throw r;
        jf.hidden = true; box.querySelector('[data-vg-done]').hidden = false; setVip();
        try { if (window.fbq) fbq('track', 'Lead'); } catch (x) {}
      }).catch(function () { btn.disabled = false; btn.textContent = 'Check if I\'m in'; say('That didn\'t go through. Try once more?'); });
    });
  })();
'''
s = sub(s, "  tick(); ltick(); setInterval(tick, 1000); setInterval(ltick, 30000);\n",
        "  tick(); ltick(); setInterval(tick, 1000); setInterval(ltick, 30000);\n" + gate_js)
wr(p, s)

# ---------- deal bar: VIPs from Tue 8am CT, everyone from Thu 6pm CT; the password unlock counts as VIP
p = 'snippets/lg-dealbar.liquid'; s = rd(p)
s = sub(s, "vipFrom: Date.parse('2026-11-24T06:00:00Z'), allFrom: Date.parse('2026-11-24T06:00:00Z')",
        "vipFrom: Date.parse('2026-11-24T14:00:00Z'), allFrom: Date.parse('2026-11-27T00:00:00Z')")
s = sub(s, "if (localStorage.getItem('lg_mail') === '1' || sessionStorage.getItem('lg_vip') === '1'",
        "if (localStorage.getItem('lg_mail') === '1' || localStorage.getItem('lg_vip') === '1' || sessionStorage.getItem('lg_vip') === '1'")
wr(p, s)

# ---------- early access page: sign-up until Tue 8am, then it sends everyone to the Black Friday page (one gate)
p = 'templates/page.early-access.json'; s = rd(p)
s = sub(s, '      "settings": {}\n', '      "settings": {\n        "open_at": "%s",\n        "all_at": "%s"\n      }\n' % (LIST, LIVE))
wr(p, s)
p = 'sections/lg-early-access.liquid'; s = rd(p)
s = sub(s, "  paint(); setInterval(paint, 20000);\n",
        "  /* Nov 21 (Cole): from Tue 8am CT the password lives on the Black Friday page, so this page sends people there */\n"
        "  if (stage() !== 'soon') { location.replace('/pages/black-friday' + location.search); return; }\n"
        "  paint(); setInterval(function(){ if (stage() !== 'soon') location.replace('/pages/black-friday'); else paint(); }, 20000);\n")
s = sub(s, "  if (stage() === 'early') { fetch('/discount/LUCKYMAIL', { credentials: 'same-origin' }).catch(function(){}); try { sessionStorage.setItem('lg_bf_code', 'LUCKYMAIL'); sessionStorage.setItem('lg_vip', '1'); } catch (e) {} }\n", "")
wr(p, s)
print('ok')
