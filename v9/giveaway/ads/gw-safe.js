// Safe-zone check for the gw-* ads. Every text box and every .k element (logo, button, sticker, tag) must sit inside
// the zone. Result goes to body[data-safe] ("OK" or "FAIL ..."); #guides draws the zone and outlines offenders.
(function () {
  function run() {
    var story = document.body.classList.contains('story');
    var Z = story ? { l: 64, r: 1016, t: 270, b: 1248 } : { l: 64, r: 1016, t: 135, b: 1215 };
    var H = story ? 1920 : 1350, bad = [];
    function out(q) { return q.left < Z.l - 1 || q.right > Z.r + 1 || q.top < Z.t - 1 || q.bottom > Z.b + 1; }
    function fmt(q) { return [q.left, q.top, q.right, q.bottom].map(Math.round).join(','); }
    var w = document.createTreeWalker(document.querySelector('.ad'), NodeFilter.SHOW_TEXT), n;
    while ((n = w.nextNode())) {
      if (!n.textContent.trim()) continue;
      var r = document.createRange(); r.selectNodeContents(n);
      var rs = r.getClientRects();
      for (var i = 0; i < rs.length; i++) {
        if (rs[i].width < 1) continue;
        if (out(rs[i])) { bad.push(n.textContent.trim().slice(0, 28) + ' @' + fmt(rs[i])); n.parentElement.classList.add('bad'); break; }
      }
    }
    document.querySelectorAll('.k').forEach(function (e) {
      var q = e.getBoundingClientRect();
      if (out(q)) { bad.push((e.className + ' ' + (e.textContent || e.getAttribute('src'))).trim().slice(0, 40) + ' @' + fmt(q)); e.classList.add('bad'); }
    });
    document.body.setAttribute('data-safe', bad.length ? 'FAIL ' + bad.join(' | ') : 'OK');
    if (location.hash !== '#guides') document.querySelectorAll('.bad').forEach(function (e) { e.classList.remove('bad'); });
    else {
      var ad = document.querySelector('.ad');
      ad.insertAdjacentHTML('beforeend',
        '<div class="guide-out" style="top:0;height:' + Z.t + 'px"></div><div class="guide-out" style="top:' + Z.b + 'px;height:' + (H - Z.b) + 'px"></div>' +
        '<div class="guide" style="left:' + Z.l + 'px;top:' + Z.t + 'px;width:' + (Z.r - Z.l) + 'px;height:' + (Z.b - Z.t) + 'px"></div>');
    }
  }
  if (document.readyState === 'complete') run(); else addEventListener('load', run);
})();
