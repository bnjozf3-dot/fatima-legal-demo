/* BSA-language build: menu + slider dots/arrows */
(function () {
  var burger = document.querySelector('.m-burger');
  var menu = document.getElementById('menu');
  if (burger && menu) {
    burger.addEventListener('click', function () {
      var open = menu.classList.toggle('open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
      document.body.classList.toggle('menu-open', open);
    });
    menu.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () {
        menu.classList.remove('open');
        burger.setAttribute('aria-expanded', 'false');
        document.body.classList.remove('menu-open');
      });
    });
  }

  document.querySelectorAll('[data-slider]').forEach(function (root) {
    var track = root.querySelector('.m-track');
    var dots = root.querySelector('.m-dots');
    var prev = root.querySelector('.m-prev');
    var next = root.querySelector('.m-next');
    if (!track) return;
    var n = track.children.length;
    if (dots) {
      dots.innerHTML = '';
      for (var i = 0; i < n; i++) {
        var b = document.createElement('b');
        if (i === 0) b.className = 'on';
        dots.appendChild(b);
      }
    }
    function idx() {
      var w = track.clientWidth || 1;
      return Math.min(n - 1, Math.max(0, Math.round(Math.abs(track.scrollLeft) / w)));
    }
    function paint() {
      if (!dots) return;
      var i = idx();
      Array.prototype.forEach.call(dots.children, function (d, j) {
        d.className = j === i ? 'on' : '';
      });
    }
    track.addEventListener('scroll', function () { window.requestAnimationFrame(paint); }, { passive: true });
    function go(dir) {
      var w = track.clientWidth || 1;
      var cur = Math.abs(track.scrollLeft);
      var target = (idx() + dir) * w;
      track.scrollTo({ left: (track.scrollLeft < 0 ? -target : target), behavior: 'smooth' });
      void cur;
    }
    if (prev) prev.addEventListener('click', function () { go(-1); });
    if (next) next.addEventListener('click', function () { go(1); });
    paint();
  });

  document.querySelectorAll('.m-hero-video').forEach(function (v) {
    v.addEventListener('playing', function () { v.classList.add('on'); });
    var p = v.play();
    if (p && p.catch) p.catch(function () {});
  });

  /* tooltip واتساب: ما يظهر عند التحميل، يطلع بعد 300px سكرول، 6 ثواني، ويرجع مع السكرول الجاي */
  (function () {
    var tip = document.querySelector('.wa-tip');
    if (!tip) return;
    var timer = null, on = false, last = window.pageYOffset || 0;
    function hide() { tip.classList.remove('is-on'); on = false; }
    function hitsText() {
      var r = tip.getBoundingClientRect();
      if (!r.width || !r.height) return false;
      var n = document.querySelectorAll('h1,h2,h3,h4,p,li,a.btn,blockquote');
      for (var i = 0; i < n.length; i++) {
        var b = n[i].getBoundingClientRect();
        if (!b.width || !b.height) continue;
        if (r.left < b.right && r.right > b.left && r.top < b.bottom && r.bottom > b.top) return true;
      }
      return false;
    }
    function maybe() {
      if (on || hitsText()) return;
      on = true; tip.classList.add('is-on');
      clearTimeout(timer); timer = setTimeout(hide, 6000);
      setTimeout(function () { if (on && hitsText()) hide(); }, 260);
    }
    var raf = false;
    function tick() {
      raf = false;
      var y = window.pageYOffset || 0;
      if (on) { if (hitsText()) hide(); }
      else if (y > 300 && y > last) maybe();
      last = y;
    }
    window.addEventListener('scroll', function () {
      if (!raf) { raf = true; window.requestAnimationFrame(tick); }
    }, { passive: true });
  })();

  /* تشغيل تلقائي بطيء للكاروسيل، ويتوقف عند اللمس */
  (function () {
    if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    document.querySelectorAll('[data-slider]').forEach(function (sec) {
      var track = sec.querySelector('.m-track');
      if (!track) return;
      var i = 0, paused = false;
      function step() {
        if (paused || document.hidden) return;
        var w = track.clientWidth || 1;
        var n = Math.max(1, Math.round(track.scrollWidth / w));
        i = (i + 1) % n;
        var neg = track.scrollLeft < 0;
        track.scrollTo({ left: neg ? -(i * w) : i * w, behavior: 'smooth' });
      }
      setInterval(step, 5500);
      ['pointerdown', 'touchstart', 'wheel'].forEach(function (e) {
        track.addEventListener(e, function () {
          paused = true; setTimeout(function () { paused = false; }, 12000);
        }, { passive: true });
      });
    });
  })();

  /* فيلم المكتب: الصوت ما يشتغلش تلقائي، فالزر ظاهر وواضح والزائر يبدأه بضغطة */
  (function () {
    var v = document.getElementById('hero-film');
    if (!v) return;
    var btn = document.getElementById('hero-play');
    function play() {
      if (!v.src) v.src = v.getAttribute('data-src');
      v.controls = true;
      var p = v.play();
      if (p && p.catch) p.catch(function () { v.controls = true; });
    }
    v.addEventListener('playing', function () {
      v.classList.add('on');
      if (btn) btn.hidden = true;
    });
    if (btn) btn.addEventListener('click', function (e) { e.preventDefault(); play(); });
    v.addEventListener('click', function () { if (v.paused) play(); });
  })();

  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();
