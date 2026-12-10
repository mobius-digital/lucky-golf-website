import io
p='assets/lg-bfcm.js'; s=io.open(p,encoding='utf-8',newline='').read()
A1=r".vg-link{display:inline-block;margin-top:16px;border:0;background:none;"
B1=r".vg .vg-link{display:inline-block;margin-top:16px;border:0;background:none;background-image:none;padding:0;"
A2=r"}).catch(function () { btn.disabled = false; btn.textContent = 'Check if I\'m in'; say('That didn\'t go through. Try once more?'); });"
B2=("}).catch(function () { /* never strand a shopper: email-only retry, then show the password anyway */\r\n"
 r"        fetch('https://a.klaviyo.com/client/subscriptions/?company_id=' + encodeURIComponent((cfg.klaviyo && cfg.klaviyo.key) || 'SquHGF'), { method: 'POST', headers: { 'Content-Type': 'application/json', revision: '2024-10-15' }," "\r\n"
 r"          body: JSON.stringify({ data: { type: 'subscription', attributes: { custom_source: 'Black Friday VIP gate', profile: { data: { type: 'profile', attributes: { email: em, subscriptions: { email: { marketing: { consent: 'SUBSCRIBED' } } } } } } }, relationships: { list: { data: { type: 'list', id: 'W9h4gY' } } } } }) }).catch(function () {});" "\r\n"
 "        jf.hidden = true; box.querySelector('[data-vg-done]').hidden = false; setVip();\r\n      });")
print(s.count(A1), s.count(A2))
s=s.replace(A1,B1).replace(A2,B2); io.open(p,'w',encoding='utf-8',newline='').write(s); print(len(s))
