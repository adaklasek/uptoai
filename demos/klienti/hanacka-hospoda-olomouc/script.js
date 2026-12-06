(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Split hero title into words for staggered reveal
  var title = document.querySelector('.split-words');
  if (title) {
    var words = title.textContent.trim().split(/\s+/);
    title.innerHTML = words.map(function (w, i) {
      return '<span class="w" style="transition-delay:' + (i * 0.08) + 's">' + w + '</span>';
    }).join(' ');
    requestAnimationFrame(function () { setTimeout(function () { title.classList.add('in'); }, 120); });
  }

  // Scroll reveal with stagger for groups
  var reveals = document.querySelectorAll('.reveal');
  reveals.forEach(function (el, i) {
    var group = el.parentElement ? el.parentElement.querySelectorAll(':scope > .reveal') : [];
    if (group.length > 1) {
      var idx = Array.prototype.indexOf.call(group, el) % 3;
      if (idx === 1) el.classList.add('stagger-2');
      if (idx === 2) el.classList.add('stagger-3');
    }
  });
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.15, rootMargin: '0px 0px -40px 0px' });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('in'); });
  }

  // Counters
  var counters = document.querySelectorAll('[data-count]');
  function runCounter(el) {
    var target = parseFloat(el.getAttribute('data-count'));
    var decimals = (String(target).split('.')[1] || '').length;
    if (reduce) { el.textContent = target.toLocaleString('cs-CZ', { minimumFractionDigits: decimals, maximumFractionDigits: decimals }); return; }
    var start = null, dur = 1400;
    function step(ts) {
      if (!start) start = ts;
      var p = Math.min((ts - start) / dur, 1);
      var eased = 1 - Math.pow(1 - p, 3);
      var val = target * eased;
      el.textContent = val.toLocaleString('cs-CZ', { minimumFractionDigits: decimals, maximumFractionDigits: decimals });
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  if ('IntersectionObserver' in window) {
    var cio = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { runCounter(e.target); cio.unobserve(e.target); }
      });
    }, { threshold: 0.5 });
    counters.forEach(function (c) { cio.observe(c); });
  } else {
    counters.forEach(runCounter);
  }

  // Parallax on story photo
  var par = document.querySelector('.parallax');
  if (par && !reduce) {
    var img = par.querySelector('img');
    var ticking = false;
    window.addEventListener('scroll', function () {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(function () {
        var r = par.getBoundingClientRect();
        var speed = parseFloat(par.getAttribute('data-speed')) || 0.12;
        var offset = (r.top + r.height / 2 - window.innerHeight / 2) * speed;
        img.style.transform = 'translate3d(0,' + offset.toFixed(1) + 'px,0)';
        ticking = false;
      }, { passive: true });
    }, { passive: true });
  }

  // Reservation form
  var form = document.getElementById('reserve-form');
  var done = document.getElementById('reserve-done');
  if (form) {
    var today = new Date().toISOString().slice(0, 10);
    var dateInput = document.getElementById('r-date');
    if (dateInput) dateInput.min = today;

    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var ok = true;
      form.querySelectorAll('input[required], select[required]').forEach(function (inp) {
        var field = inp.closest('.field');
        var valid = inp.value.trim() !== '';
        if (inp.id === 'r-phone') valid = valid && /^[+0-9 ]{9,}$/.test(inp.value.trim());
        if (inp.id === 'r-date') valid = valid && inp.value >= today;
        if (field) field.classList.toggle('invalid', !valid);
        if (!valid && ok) { inp.focus(); }
        if (!valid) ok = false;
      });
      if (!ok) return;
      form.hidden = true;
      done.hidden = false;
      done.setAttribute('tabindex', '-1');
      done.focus();
    });

    var again = document.getElementById('reserve-again');
    if (again) again.addEventListener('click', function () {
      form.reset();
      form.hidden = false;
      done.hidden = true;
    });
  }

  // WhatsApp bubble, shown once after a short delay, closable
  var bubble = document.getElementById('wa-bubble');
  if (bubble) {
    var closeBtn = bubble.querySelector('.wa-close');
    setTimeout(function () {
      if (!bubble.dataset.closed) bubble.hidden = false;
    }, 6000);
    if (closeBtn) closeBtn.addEventListener('click', function () {
      bubble.hidden = true;
      bubble.dataset.closed = '1';
    });
  }
})();
