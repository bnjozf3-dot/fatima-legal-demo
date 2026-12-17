
/* ---------- v14: swipe rails (arrows on desktop, drag on mobile) ---------- */
(function () {
  var rails = document.querySelectorAll('[data-rail]');
  Array.prototype.forEach.call(rails, function (wrap) {
    var rail = wrap.querySelector('.rail');
    var prev = wrap.querySelector('.rail-prev');
    var next = wrap.querySelector('.rail-next');
    if (!rail || !prev || !next) return;

    function step() {
      var card = rail.querySelector('figure');
      if (!card) return 300;
      var gap = parseFloat(getComputedStyle(rail).columnGap || '16') || 16;
      return card.getBoundingClientRect().width + gap;
    }
    function rtl() {
      return getComputedStyle(rail).direction === 'rtl';
    }
    function update() {
      var max = rail.scrollWidth - rail.clientWidth - 2;
      var pos = Math.abs(rail.scrollLeft);
      prev.disabled = pos <= 2;
      next.disabled = pos >= max;
    }
    prev.addEventListener('click', function () {
      rail.scrollBy({ left: (rtl() ? 1 : -1) * step(), behavior: 'smooth' });
    });
    next.addEventListener('click', function () {
      rail.scrollBy({ left: (rtl() ? -1 : 1) * step(), behavior: 'smooth' });
    });
    rail.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
    update();
  });
})();
