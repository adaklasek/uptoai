(function () {
  document.documentElement.classList.add('js');

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Split headings into words for a word-by-word reveal
  document.querySelectorAll('.split').forEach(function (el) {
    var words = el.textContent.trim().split(/\s+/);
    el.innerHTML = words.map(function (w) { return '<span class="word">' + w + '</span>'; }).join(' ');
  });

  // Scroll reveal
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) {
        e.target.classList.add('in');
        if (e.target.querySelector && e.target.querySelectorAll('.counter') && e.target.hasAttribute('data-count-group')) {}
        io.unobserve(e.target);
      }
    });
  }, { threshold: 0.15 });
  document.querySelectorAll('.reveal, .split').forEach(function (el, i) {
    el.classList.add('d' + ((i % 3) + 1));
    io.observe(el);
  });

  // Counters
  var counters = document.querySelectorAll('[data-count]');
  var cio = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      var el = e.target;
      var target = parseInt(el.getAttribute('data-count'), 10);
      if (reduce) { el.textContent = target; cio.unobserve(el); return; }
      var start = null, dur = 1400;
      function step(ts) {
        if (!start) start = ts;
        var p = Math.min((ts - start) / dur, 1);
        el.textContent = Math.round(target * (1 - Math.pow(1 - p, 3)));
        if (p < 1) requestAnimationFrame(step);
      }
      requestAnimationFrame(step);
      cio.unobserve(el);
    });
  }, { threshold: 0.5 });
  counters.forEach(function (c) { cio.observe(c); });

  // Hero slideshow every 5 s
  var slides = document.querySelectorAll('.hero .slide');
  var current = 0;
  if (slides.length > 1 && !reduce) {
    setInterval(function () {
      slides[current].classList.remove('active');
      current = (current + 1) % slides.length;
      slides[current].classList.add('active');
    }, 5000);
  }

  // Parallax on the photo band
  var pbg = document.querySelector('.parallax-bg');
  if (pbg && !reduce) {
    window.addEventListener('scroll', function () {
      var rect = pbg.parentElement.getBoundingClientRect();
      var offset = (rect.top + rect.height / 2 - window.innerHeight / 2) * 0.2;
      pbg.style.transform = 'translate3d(0,' + offset.toFixed(1) + 'px,0)';
    }, { passive: true });
  }

  // WhatsApp bubble: show after 6 s, hide on click
  var bubble = document.getElementById('waBubble');
  if (bubble) {
    setTimeout(function () { bubble.classList.add('show'); }, 6000);
    bubble.addEventListener('click', function (ev) { ev.preventDefault(); bubble.classList.remove('show'); });
  }

  // Contact form: confirmation only, no backend (no reservation promised)
  var form = document.getElementById('contactForm');
  if (form) {
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var status = form.querySelector('.form-status');
      var name = form.querySelector('[name="jmeno"]');
      var tel = form.querySelector('[name="telefon"]');
      if (!name.value.trim() || !tel.value.trim()) {
        status.textContent = 'Vyplňte prosím jméno a telefon.';
        return;
      }
      status.textContent = 'Děkujeme, ozveme se.';
      form.reset();
    });
  }
})();
