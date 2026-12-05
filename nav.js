(function () {
  var nav = document.getElementById('unNav');
  if (!nav) return;
  var burger = nav.querySelector('.un-burger');
  var links = nav.querySelector('.un-links');
  function upd() { nav.classList.toggle('scrolled', window.scrollY > 10); }
  window.addEventListener('scroll', upd, { passive: true });
  upd();
  function set(open) { links.classList.toggle('open', open); burger.setAttribute('aria-expanded', open ? 'true' : 'false'); }
  burger.addEventListener('click', function () { set(!links.classList.contains('open')); });
  links.addEventListener('click', function (e) { if (e.target.closest('a')) set(false); });
})();
