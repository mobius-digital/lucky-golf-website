import sys
root = sys.argv[1]
def patch(path, pairs):
    p = root + '/' + path; s = open(p, encoding='utf-8').read()
    for old, new in pairs:
        assert old in s, (path, old[:80])
        s = s.replace(old, new, 1)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
patch('assets/lg-dealbar.js', [
 # free shipping is named on the third step, and the strip under the bar counts down to it
 ("<b>Free wedge</b><small>' + (n === 2 ? 'pick it below' : '3rd club, ships free') + '</small>",
  "<b>Free wedge</b><small>+ free shipping</small>"),
 ("'<span>Ships in 1 to 2 business days. Free over ' + money(D.ship) + '.</span>')",
  "'<span>' + (has && t > 0 ? '<b class=\"is-away\">' + money(D.ship - t) + ' from free shipping.</b> ' + (n === 2 ? 'Your free wedge gets you there.' : 'Free over ' + money(D.ship) + '.') : 'Free shipping over ' + money(D.ship) + '. Ships in 1 to 2 business days.') + '</span>')"),
 ("  function shipLine(t, has) {", "  function shipLine(t, has, n) {"),
 ("money(D.t3) + ' off your clubs.</span></p></div>' + shipLine(t, has);", "money(D.t3) + ' off your clubs.</span></p></div>' + shipLine(t, has, n);"),
 ("(mode === 'cart' ? shipLine(t, has) : '')", "(mode === 'cart' ? shipLine(t, has, n) : '')"),
 # the box under a club's price: the action in white, "to unlock your free wedge" in gold foil
 ("""    var t = n >= 3 ? 'Free wedge unlocked ✓'
      : n === 2 ? (wedge ? 'Add this as your free wedge' : 'Add this club: ' + money(D.t3) + ' off your 3')
      : n === 1 ? 'Add this club to unlock your free wedge'
      : 'Buy 2 clubs, get a free wedge';
    return '<div class="dbx-mini"><b>' + t + '</b><small>' + how('is-inline') + '</small></div>';""",
  """    var t = n >= 3 ? ['Free wedge unlocked ✓', money(D.t3) + ' off your clubs']
      : n === 2 ? (wedge ? ['Add this wedge', 'it is your free wedge'] : ['Add this club', money(D.t3) + ' off your 3 clubs'])
      : n === 1 ? ['Add this club', 'to unlock your free wedge']
      : ['Buy 2 clubs', 'to unlock your free wedge'];
    return '<div class="dbx-mini"><b>' + t[0] + '</b><i>' + t[1] + '</i><small>' + how('is-inline') + '</small></div>';"""),
])
patch('snippets/lg-dealbar.liquid', [
 ("  .dbx-mini small{", "  .dbx-mini b{color:#fff}\n  .dbx-mini i{font-style:normal;text-wrap:balance;font-family:Archivo,system-ui,sans-serif;font-variation-settings:\"wdth\" 70;font-size:17px;font-weight:900;letter-spacing:.02em;text-transform:uppercase;background:linear-gradient(100deg,#C29A2B,#F3DF9A 45%,#C29A2B 90%);-webkit-background-clip:text;background-clip:text;color:transparent}\n  .dbx-del b.is-away{color:#17140F}\n  .dbx-mini small{"),
])
print('ok')
