(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // reveal on scroll
  var revealEls = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.05, rootMargin: '0px 0px -5% 0px' });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add('is-in'); });
  }

  // hero slideshow
  var slides = document.querySelectorAll('.hero-slides .slide');
  if (!reduce && slides.length > 1) {
    var idx = 0;
    setInterval(function () {
      slides[idx].classList.remove('is-active');
      idx = (idx + 1) % slides.length;
      slides[idx].classList.add('is-active');
    }, 5000);
  }

  // parallax on band image
  var band = document.querySelector('.band-img');
  if (band && !reduce) {
    var ticking = false;
    window.addEventListener('scroll', function () {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(function () {
        var rect = band.parentElement.getBoundingClientRect();
        var offset = (window.innerHeight - rect.top) * 0.15;
        band.style.transform = 'translateY(' + (offset - 40) + 'px)';
        ticking = false;
      });
    }, { passive: true });
  }

  // counters
  var counters = document.querySelectorAll('[data-count]');
  var cio = 'IntersectionObserver' in window ? new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      var el = e.target, target = parseInt(el.getAttribute('data-count'), 10), start = null, dur = 1400;
      if (reduce) { el.textContent = target; cio.unobserve(el); return; }
      function step(ts) {
        if (!start) start = ts;
        var p = Math.min((ts - start) / dur, 1);
        el.textContent = Math.floor(target * (1 - Math.pow(1 - p, 3)));
        if (p < 1) requestAnimationFrame(step); else el.textContent = target;
      }
      requestAnimationFrame(step);
      cio.unobserve(el);
    });
  }, { threshold: 0.6 }) : null;
  counters.forEach(function (el) { if (cio) cio.observe(el); else el.textContent = el.getAttribute('data-count'); });

  // whatsapp bubble after 6 s
  var bubble = document.getElementById('wa-bubble');
  if (bubble && window.innerWidth > 760) {
    setTimeout(function () { if (window.scrollY > window.innerHeight * 0.8) bubble.classList.add('is-visible'); }, 6000);
    setTimeout(function () { bubble.classList.remove('is-visible'); }, 14000);
  }

  // contact form: confirmation only, no backend in the demo
  var form = document.getElementById('contact-form');
  if (form) {
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var ok = document.getElementById('form-ok');
      ok.hidden = false;
      form.reset();
    });
  }
})();
