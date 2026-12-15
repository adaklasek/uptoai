(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Hero: slideshow z fotek klienta/bistra
  var slides = document.querySelectorAll('.slide');
  if (slides.length > 1 && !reduce) {
    var current = 0;
    setInterval(function () {
      slides[current].classList.remove('is-active');
      current = (current + 1) % slides.length;
      slides[current].classList.remove('is-active');
      void slides[current].offsetWidth;
      slides[current].classList.add('is-active');
    }, 5000);
  }

  // Hero: rozdělení nadpisu na slova
  var h1 = document.querySelector('.split');
  if (h1) {
    var words = h1.textContent.trim().split(/\s+/);
    h1.innerHTML = words.map(function (w, i) {
      return '<span class="w" style="animation-delay:' + (0.15 + i * 0.12) + 's">' + w + '</span>';
    }).join(' ');
  }

  // Reveal na scrollu
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.15 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  // Počítadla čísel
  var counters = document.querySelectorAll('.count');
  var cio = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      var el = e.target, to = parseInt(el.dataset.to, 10), start = null, dur = 1400;
      if (reduce) { el.textContent = to; return; }
      function step(ts) {
        if (!start) start = ts;
        var p = Math.min((ts - start) / dur, 1);
        el.textContent = Math.round(to * (1 - Math.pow(1 - p, 3)));
        if (p < 1) requestAnimationFrame(step);
      }
      requestAnimationFrame(step);
      cio.unobserve(el);
    });
  }, { threshold: 0.5 });
  counters.forEach(function (c) { cio.observe(c); });

  // Parallax: fotka v příběhu se posouvá pomaleji než text
  var pImg = document.querySelector('.story-img img');
  var band = document.querySelector('.gallery-band img');
  if (!reduce) {
    var ticking = false;
    window.addEventListener('scroll', function () {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(function () {
        var y = window.scrollY;
        if (pImg) {
          var r = pImg.parentElement.getBoundingClientRect();
          var off = (r.top + r.height / 2 - window.innerHeight / 2) * -0.08;
          pImg.style.transform = 'translateY(' + (off - 6) + '%)';
        }
        if (band) {
          var br = band.parentElement.getBoundingClientRect();
          if (br.bottom > 0 && br.top < window.innerHeight) {
            band.style.transform = 'translateY(' + (-((window.innerHeight - br.top) * 0.12)) + 'px)';
          }
        }
        var toTop = document.querySelector('.to-top');
        if (toTop) toTop.classList.toggle('show', y > 600);
        ticking = false;
      });
    }, { passive: true });
  }

  // Formulář: potvrzení bez odeslání na server (demo)
  var form = document.getElementById('contactForm');
  if (form) {
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      form.querySelector('button').disabled = true;
      document.getElementById('formOk').hidden = false;
    });
  }
})();
