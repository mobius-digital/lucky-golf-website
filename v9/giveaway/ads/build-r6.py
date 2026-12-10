# Fit Your Foursome round 6 (1080x1350, 1:1 safe zone x 64-1016, y 135-1215). Copy approved by Cole 2026-10-13: COPY-R6.md.
# Every ad's words come from that file, nothing added. Club scenes are ChatGPT renders checked head by head against the
# real product photos (ai/refs); a scene only goes in once every head passes.
# python build-r6.py writes gw-6*.html; python render-gw.py gw-6 renders them and checks the safe zones.
import os
import importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('gw', os.path.join(HERE, 'build-gw.py')); gw = importlib.util.module_from_spec(_s); _s.loader.exec_module(gw)
HEAD, LW, LI = gw.HEAD, gw.LW, gw.LI

CSS = '''.ad{background:#000}.bg{position:absolute;inset:0;background-size:cover;background-repeat:no-repeat}
.tsh{text-shadow:0 4px 30px rgba(0,0,0,.55)}
.mega{font-variation-settings:'wdth' 62;font-weight:800;text-transform:uppercase;line-height:.82;letter-spacing:-.015em;margin:0}
.sub{font-variation-settings:'wdth' 74;font-weight:800;text-transform:uppercase;letter-spacing:.01em;line-height:1;margin:0}
.sm{font-weight:500;margin:0}
'''
ADS = {}


def ad(name, cls, html, css=''):
    ADS[name] = (CSS + css, cls, html)


# 1 TAKOMO MEGA: the rack in the light, the golfer walking in, the headline as big as the frame allows
ad('gw-601-mega', 'on-dark', f'''<div class="bg" style="background-image:url(ai/r-mega-v2.jpg);background-size:1040px auto;background-position:50% 0"></div>
<div class="shade" style="background:linear-gradient(90deg,#000 3%,rgba(0,0,0,0) 9%,rgba(0,0,0,0) 91%,#000 97%),linear-gradient(180deg,rgba(0,0,0,.92) 0%,rgba(0,0,0,.78) 22%,rgba(0,0,0,.25) 40%,rgba(0,0,0,0) 50%,rgba(0,0,0,0) 78%,rgba(0,0,0,.75) 86%,#000 93%)"></div>
<div class="abs c tsh" style="top:150px">{LW}<h1 class="mega" style="font-size:228px;margin-top:20px">Mega<br>giveaway</h1></div>
<div class="abs c tsh" style="bottom:135px"><p class="sub" style="font-size:52px">Win 4 sets of Lucky clubs</p>
<p class="sm" style="font-size:30px;margin-top:14px">One for you. Three for your golf buddies.</p></div>''')

if __name__ == '__main__':
    for f in os.listdir(HERE):
        if f.startswith('gw-6') and f.endswith('.html'): os.remove(os.path.join(HERE, f))
    for name, (css, cls, html) in ADS.items():
        with open(os.path.join(HERE, name + '.html'), 'w', encoding='utf-8') as f:
            f.write(HEAD.format(css=css, body='', cls=cls, html=html))
        print(name)
