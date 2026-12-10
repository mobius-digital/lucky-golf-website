# Nov 22 2026: homepage Black Friday band switches by itself. Before Black Friday (and for non-VIPs on Tuesday):
# "starts Wednesday". From the sale stage (html[data-sale=bf], VIPs Tuesday, everyone Wed 12am CT): the deal.
# Mon Nov 30: Cyber Monday line. Dec 1 12am CT: the band hides.
import io, os, json, re
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-1122')
def rd(p): return io.open(os.path.join(H, p), encoding='utf-8').read()
def wr(p, s): io.open(os.path.join(H, p), 'w', encoding='utf-8', newline='').write(s)
def sub(s, a, b, n=1):
    c = s.count(a)
    assert c == n, (a[:90], c)
    return s.replace(a, b)

p = 'sections/lg-bf-home.liquid'; s = rd(p)
old = s[s.index('<section class="bfh"'):s.index('<style>')]
new = '''<section class="bfh" aria-label="Black Friday" data-bfh>
  <div class="bfh-ph"><img src="{{ 'lg-bf-hero-2400.jpg' | asset_url }}" srcset="{{ 'lg-bf-hero-1200.jpg' | asset_url }} 1200w, {{ 'lg-bf-hero-2400.jpg' | asset_url }} 2400w" sizes="100vw" alt="" loading="eager" width="2400" height="1350"></div>
  <div class="lg-wrap bfh-in">
    <p class="bfh-st" data-sale-show="bf"><i></i><span data-bfh-status>{{ s.on_status }}</span></p>
    <p class="bfh-st is-soon" data-sale-show="off eb"><i></i>{{ s.soon_status }}</p>
    <h2 class="bfh-h"><span>{{ s.line1 }}</span><b data-sale-show="bf">{{ s.line2 }}</b><b data-sale-show="off eb">{{ s.soon_line2 }}</b></h2>
    <p class="bfh-l" data-sale-show="bf">{{ s.gifts }}</p>
    <p class="bfh-l" data-sale-show="bf" data-bfh-cm hidden>{{ s.cm_line }}</p>
    <p class="bfh-l" data-sale-show="off eb">{{ s.soon_line }}</p>
    <a class="lg-btn bfh-btn" href="{{ s.url }}">{{ s.btn }}</a>
  </div>
</section>
<script>(function(){
  var el = document.querySelector('[data-bfh]'); if (!el) return;
  var t = Date.now(), end = Date.parse({{ settings.sale_bf_end | default: '2026-12-01T00:00:00-06:00' | json }});
  if (t >= end) { el.hidden = true; return; }
  if (t >= Date.parse('2026-11-30T06:00:00Z')) { /* Cyber Monday, Central time */
    var cm = el.querySelector('[data-bfh-cm]'); if (cm) cm.hidden = false;
    var st = el.querySelector('[data-bfh-status]'); if (st) st.textContent = {{ s.cm_status | json }};
  }
})();</script>
'''
s = s.replace(old, new)
s = sub(s, '<style>\n', '<style>\n  .bfh[hidden],.bfh [hidden]{display:none!important}\n')
s = sub(s, '''    { "type": "text", "id": "btn", "label": "Button", "default": "See the deals" },''',
           '''    { "type": "text", "id": "soon_line2", "label": "Big line before", "default": "starts Wednesday." },
    { "type": "text", "id": "soon_line", "label": "Line before", "default": "Buy 2 clubs, get a free wedge." },
    { "type": "text", "id": "cm_status", "label": "Status on Cyber Monday", "default": "Cyber Monday · Last day" },
    { "type": "text", "id": "cm_line", "label": "Cyber Monday line", "default": "Cyber Monday: an extra $10 off your order today." },
    { "type": "text", "id": "btn", "label": "Button", "default": "See the deals" },''')
wr(p, s)

p = 'templates/index.json'; s = rd(p)
old = s[s.index('"bf": {\n      "type": "lg-bf-home",'):]
old = old[:old.index('\n    }\n') + 6]
new = '''"bf": {
      "type": "lg-bf-home",
      "settings": {
        "on_status": "Black Friday · Live now",
        "soon_status": "Black Friday · Starts Wednesday",
        "cm_status": "Cyber Monday · Last day",
        "line1": "Black Friday",
        "line2": "is on.",
        "soon_line2": "starts Wednesday.",
        "gifts": "Buy 2 clubs, get a free wedge. Or take $50 off 2 clubs. Putters and the Stryker $169, black Carver $99, polos and hats buy one get one free. Ends Monday night.",
        "cm_line": "Cyber Monday: an extra $10 off your order today.",
        "soon_line": "Buy 2 clubs, get a free wedge. On the VIP list? You shop first, on Tuesday.",
        "btn": "Shop Black Friday",
        "url": "/pages/black-friday"
      }
    }
'''
s = s.replace(old, new)
wr(p, s)
print('ok')
