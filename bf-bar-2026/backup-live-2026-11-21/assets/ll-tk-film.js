/* Lucky scroll film. Markup: section[data-film][data-frames][data-src="path/f{n}.webp"] > .hv-film-pin > canvas + [data-beat] headings. */
(function(){
  /* scroll film: draw the frame that matches how far through the section we are */
  [].forEach.call(document.querySelectorAll('[data-film]'), function(film){
    var cv = film.querySelector('canvas'), cx = cv.getContext('2d'), N = +film.dataset.frames, src = film.dataset.src, imgs = [], last = -1;
    var beats = [].slice.call(film.querySelectorAll('[data-beat]'));
    for (var i = 0; i < N; i++){ var im = new Image(); im.decoding = 'async'; im.src = src.replace('{n}', ('00' + i).slice(-3)); imgs.push(im); }
    function size(){ var r = devicePixelRatio || 1; cv.width = cv.clientWidth * r; cv.height = cv.clientHeight * r; last = -1; draw(); }
    function draw(){
      var r = film.getBoundingClientRect(), span = film.offsetHeight - innerHeight;
      var p = Math.min(1, Math.max(0, -r.top / (span || 1)));
      if (matchMedia('(prefers-reduced-motion: reduce)').matches) p = .5;
      film.style.setProperty('--p', p);
      /* the move plays over the first 65% of the scroll, then holds on the last frame, like Takomo's impact hold */
      var k = Math.min(N - 1, Math.round(Math.min(1, p / .65) * (N - 1)));
      var im = imgs[k]; if (!im.complete || !im.naturalWidth){ for (var j = k; j >= 0; j--){ if (imgs[j].complete && imgs[j].naturalWidth){ im = imgs[j]; break; } } }
      if (im.naturalWidth && k !== last){
        var W = cv.width, H = cv.height, s = Math.max(W / im.naturalWidth, H / im.naturalHeight);
        var w = im.naturalWidth * s, h = im.naturalHeight * s, x = W * .15, y = (H - h) / 2; /* push the club right of the headline; the gap on the left is filled by stretching the clip's plain dark left edge */
        if (W < 900 * (devicePixelRatio || 1)) x = (W - w) / 2;
        cx.fillStyle = '#000'; cx.fillRect(0, 0, W, H); if (x > 0) cx.drawImage(im, 0, 0, 2, im.naturalHeight, 0, y, x + 1, h); cx.drawImage(im, x, y, w, h); last = k;
      }
      var b = Math.min(beats.length - 1, p < .34 ? 0 : p < .68 ? 1 : 2);
      beats.forEach(function(e, j){ e.classList.toggle('is-on', j === b); });
    }
    imgs[0].onload = size; addEventListener('resize', size); addEventListener('scroll', function(){ requestAnimationFrame(draw); }, { passive: true }); size();
  });
})();
