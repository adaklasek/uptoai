(function () {
  var nav = document.getElementById('unNav');
  if (!nav) return;
  var burger = nav.querySelector('.un-burger');
  var links = nav.querySelector('.un-links');
  function upd() { nav.classList.toggle('scrolled', window.scrollY > 10); }
  window.addEventListener('scroll', upd, { passive: true });
  upd();
  // plynulé zrychlení přelévání barev po najetí na tlačítko v liště
  var cta = nav.querySelector('.un-cta');
  if (cta && cta.getAnimations) {
    var raf = 0;
    var ramp = function (target) {
      cancelAnimationFrame(raf);
      var anim = cta.getAnimations().filter(function (a) { return a.animationName === 'unFlow'; })[0];
      if (!anim) return;
      var from = anim.playbackRate, t0 = performance.now();
      (function step(t) {
        var k = Math.max(0, Math.min((t - t0) / 500, 1));
        anim.playbackRate = from + (target - from) * k;
        if (k < 1) raf = requestAnimationFrame(step);
      })(t0);
    };
    ['mouseenter', 'focus'].forEach(function (e) { cta.addEventListener(e, function () { ramp(4.5); }); });
    ['mouseleave', 'blur'].forEach(function (e) { cta.addEventListener(e, function () { ramp(1); }); });
  }
  function set(open) { links.classList.toggle('open', open); burger.setAttribute('aria-expanded', open ? 'true' : 'false'); }
  burger.addEventListener('click', function () { set(!links.classList.contains('open')); });
  links.addEventListener('click', function (e) { if (e.target.closest('a')) set(false); });
})();
