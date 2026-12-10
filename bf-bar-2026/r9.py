import sys
root = sys.argv[1]
def patch(path, pairs):
    p = root + '/' + path; s = open(p, encoding='utf-8').read()
    for old, new in pairs:
        assert old in s, (path, old[:80])
        s = s.replace(old, new, 1)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
patch('assets/lg-dealbar.js', [
 # 3 clubs with no wedge in the bag is "$100 off", never "free wedge"
 ("  function headline(n, mode) {\n    if (n >= 3) return '<b>Free wedge unlocked ✓</b> ' + money(D.t3) + ' off your clubs.';",
  "  function hasW(c) { return (c.items || []).some(function (l) { return !isGift(l) && l.handle === D.carver; }); }\n"
  "  function headline(n, mode, c) {\n    if (n >= 3) return hasW(c) ? '<b>Free wedge unlocked ✓</b> ' + money(D.t3) + ' off your clubs.' : '<b>' + money(D.t3) + ' off unlocked ✓</b> Off your 3 clubs.';"),
 ("headline(n, mode) + '</p>'", "headline(n, mode, c) + '</p>'"),
 ("'<span><b>' + (fl ? 'Free wedge added.' : 'Free wedge unlocked.') + '</b> ' + money(D.t3) + ' off your clubs.</span></p></div>'",
  "'<span><b>' + (fl ? 'Free wedge added.' : hasW(c) ? 'Free wedge unlocked.' : money(D.t3) + ' off unlocked.') + '</b> ' + (hasW(c) ? money(D.t3) + ' off your clubs.' : 'Off your 3 clubs.') + '</span></p></div>'"),
 ("(n === 2 ? 'Your free wedge gets you there.' : 'Free over ' + money(D.ship) + '.')",
  "(n === 2 && t + 9900 - (D.t3 - D.t2) >= D.ship ? 'Your free wedge gets you there.' : 'Ships in 1 to 2 business days.')"),
 # under the price: what THIS club does for THIS bag. White line = the action, gold line = the reward.
 ("""    var t = n >= 3 ? ['Free wedge unlocked ✓', money(D.t3) + ' off your clubs']
      : n === 2 ? (wedge ? ['Add this wedge', 'it is your free wedge'] : ['Add this club', money(D.t3) + ' off your 3 clubs'])
      : n === 1 ? ['Add this club', 'to unlock your free wedge']
      : ['Buy 2 clubs', 'to unlock your free wedge'];""",
  """    var it = wedge ? 'wedge' : 'club';
    var t = n >= 3 ? [money(D.t3) + ' off unlocked ✓', 'your clubs ship free']
      : n === 2 ? (wedge ? ['Add this wedge', 'it is free with your 2 clubs'] : ['Add this club for', money(D.t3) + ' off your 3 clubs'])
      : n === 1 ? ['Add this ' + it + ' to unlock', 'your free wedge']
      : ['Buy 2 clubs to unlock', 'your free wedge'];"""),
 ("money(pr ? pr.price : 9900)", "money(bfP(pr ? pr.price : 9900, fin === 'Black'))"),
 ("<a href=\"/pages/black-friday#shop\">Putter or the Stryker</a></span><em>' + money(D.t3) + ' off</em>", "<a href=\"/pages/black-friday#shop\">Putter or the Stryker</a></span><em>You get<strong>' + money(D.t3) + ' off</strong></em>"),
])
patch('snippets/lg-dealbar.liquid', [
 ("  .dbx-keep-h{", "  .dbx--cart:has(.dbx-pickrow){background:#0d0d0c}\n  .dbx .dbx-keep{background:#151513}\n  .dbx-sel-ph{background:#000!important}\n  .dbx-keep-h{"),
])
p = root + '/assets/lg-bf3.css'; s = open(p, encoding='utf-8').read()
old = "mix-blend-mode:screen;"; assert old in s
s = s.replace(old, "", 1) + ".b3-tier,.b3-tier.is-top{background:#000!important}\n"
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('ok')
