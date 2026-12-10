# Nov 22 2026 (Cole's plan): Tue Nov 24 = VIP day (password page on /pages/black-friday, the deal works in the cart
# for shoppers who unlocked it), Wed Nov 25 12am CT = everyone, ends Mon Nov 30 11:59pm CT, Cyber Monday extra $10 off.
# Edits the live copies in ../live-1122 in place. Run once. Push with Shopify CLI --only for the changed files.
import io, os
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-1122')
def rd(p): return io.open(os.path.join(H, p), encoding='utf-8').read()
def wr(p, s): io.open(os.path.join(H, p), 'w', encoding='utf-8', newline='').write(s)
def sub(s, a, b, n=1):
    c = s.count(a)
    assert c == n, (a[:90], c)
    return s.replace(a, b)

TUE = '2026-11-24T00:00:00-06:00'
WED = '2026-11-25T00:00:00-06:00'
END = '2026-12-01T00:00:00-06:00'

# ---------- deal bar (every page): VIP from Tue 12am, everyone Wed 12am; VIP carts carry lg_vip=1 for the Shopify discount
p = 'snippets/lg-dealbar.liquid'; s = rd(p)
s = sub(s, "vipFrom: Date.parse('2026-11-24T14:00:00Z'), allFrom: Date.parse('2026-11-27T00:00:00Z'),",
           "vipFrom: Date.parse('2026-11-24T06:00:00Z'), allFrom: Date.parse('2026-11-25T06:00:00Z'),")
s = sub(s, "  D.mark();\n})();\n</script>", r"""  D.mark();
  /* Nov 22 (Cole): Tuesday Nov 24 is VIP day. A VIP's cart carries the attribute lg_vip=1, and the Shopify club
     discount ("VIP day" in its settings) only gives the deal to carts with it until Wed 12am CT, then to everyone. */
  D.flag = function(){
    if (D.stage() !== 'vip') return;
    fetch('/cart.js', { credentials: 'same-origin' }).then(function(r){ return r.json(); }).then(function(c){
      if (c && c.attributes && c.attributes.lg_vip === '1') return;
      return fetch('/cart/update.js', { method: 'POST', credentials: 'same-origin', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ attributes: { lg_vip: '1' } }) });
    }).catch(function(){});
  };
  D.flag();
})();
</script>""")
wr(p, s)

# ---------- Black Friday page script: gate copy + flag the cart on unlock
p = 'assets/lg-bfcm.js'; s = rd(p)
s = sub(s, "/* Nov 21 (Cole): Tue 8am to Thu 6pm Central is VIP early access behind the password",
           "/* Nov 22 (Cole): Tue Nov 24 12am to Wed Nov 25 12am Central is VIP early access behind the password")
s = sub(s, "var setVip = function () { try { localStorage.setItem('lg_vip', '1'); sessionStorage.setItem('lg_vip', '1'); } catch (e) {} };",
           "var setVip = function () { try { localStorage.setItem('lg_vip', '1'); sessionStorage.setItem('lg_vip', '1'); } catch (e) {} try { if (window.LG_DEAL && LG_DEAL.flag) LG_DEAL.flag(); } catch (e) {} };")
s = sub(s, "Everyone else gets in Thursday at 6pm CT.", "Everyone else gets in Wednesday.")
wr(p, s)

# ---------- page section: the "soon" hero (what non-VIPs see Tuesday)
p = 'sections/lg-bfcm.liquid'; s = rd(p)
s = sub(s, "'Black Friday · starts Thursday, Nov 26'", "'Black Friday · starts Wednesday, Nov 25'")
s = sub(s, 'Starts Thursday at 6pm CT.', 'Starts Wednesday, Nov 25.')
wr(p, s)

# ---------- page settings
p = 'templates/page.black-friday.json'; s = rd(p)
s = sub(s, '"list_start": "2026-11-24T08:00:00-06:00",', '"list_start": "%s",' % TUE)
s = sub(s, '"live_start": "2026-11-26T18:00:00-06:00",', '"live_start": "%s",' % WED)
s = sub(s, '"when": "Nov 26",\n            "start": "2026-11-26T18:00:00-06:00",\n            "until": "2026-11-26T18:00:00-06:00",',
           '"when": "Nov 25",\n            "start": "%s",\n            "until": "%s",' % (WED, WED))
s = sub(s, '"2026-12-01T00:00:00-05:00"', '"%s"' % END, 7)
s = sub(s, '"cm_deal": "Or $100 off any third club. Just want 2? $50 off.', '"cm_deal": "Plus $10 off your order today. Or $100 off any third club. Just want 2? $50 off.')
wr(p, s)

# ---------- early access page: opens Tue 12am (then sends people to the Black Friday page), everyone Wed 12am
p = 'templates/page.early-access.json'; s = rd(p)
s = sub(s, '"open_at": "2026-11-24T08:00:00-06:00",', '"open_at": "%s",' % TUE)
s = sub(s, '"all_at": "2026-11-26T18:00:00-06:00"', '"all_at": "%s"' % WED)
wr(p, s)
p = 'sections/lg-early-access.liquid'; s = rd(p)
s = sub(s, 'Everyone else waits till Thursday at 6pm Central.', 'Everyone else waits till Wednesday.')
s = sub(s, '/* Nov 21 (Cole): from Tue 8am CT the password lives', '/* Nov 22 (Cole): from Tue 12am CT the password lives')
wr(p, s)

# ---------- sitewide sale stage (prices on cards, announcement bar): everyone Wed 12am, ends 11:59pm CT Mon
p = 'config/settings_data.json'; s = rd(p)
s = sub(s, '"cs_bf_start": "2026-11-26T18:00:00-06:00",', '"cs_bf_start": "%s",' % WED)
s = sub(s, '"sale_bf_end": "2026-12-01T00:00:00-05:00",', '"sale_bf_end": "%s",' % END)
wr(p, s)

# VIPs see Black Friday prices sitewide on Tuesday too (their cart gets them)
p = 'snippets/lg-cs.liquid'; s = rd(p)
s = sub(s, "    if (t >= C.bfStart && t < C.bfEnd) return 'bf';\n",
           "    if (t >= C.bfStart && t < C.bfEnd) return 'bf';\n"
           "    /* Nov 22: Tue Nov 24 is VIP day; a shopper who unlocked the password page sees Black Friday prices */\n"
           "    if (t >= Date.parse('2026-11-24T06:00:00Z') && t < C.bfEnd) { try { if (localStorage.getItem('lg_vip') === '1') return 'bf'; } catch (e) {} }\n")
wr(p, s)
print('ok')
