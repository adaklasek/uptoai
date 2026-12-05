(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Nav scroll effect
  var navEl = document.querySelector('.nav');
  if (navEl) {
    function updateNav() {
      navEl.classList.toggle('scrolled', window.scrollY > 10);
    }
    window.addEventListener('scroll', updateNav, { passive: true });
    updateNav();
  }

  // Mobile menu
  var burger = document.getElementById('burger');
  var links = document.getElementById('navLinks');
  if (burger && links) {
    burger.addEventListener('click', function () {
      var open = links.classList.toggle('open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    links.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () {
        links.classList.remove('open');
        burger.setAttribute('aria-expanded', 'false');
      });
    });
  }

  // Demo widget
  var demoWidget = document.querySelector('.demo-widget');
  if (demoWidget) {
    var CYCLE = 9000;
    var cards = demoWidget.querySelectorAll('.demo-card');
    var tabs = demoWidget.querySelectorAll('.demo-tab');
    var bar = demoWidget.querySelector('.demo-bar');
    var current = 0;
    var timer = null;

    function resetCard(card) {
      card.querySelectorAll('.demo-step, .demo-result').forEach(function (el) {
        el.classList.remove('on');
      });
    }

    function animateCard(card) {
      if (reduce) {
        card.querySelectorAll('.demo-step, .demo-result').forEach(function (el) { el.classList.add('on'); });
        return;
      }
      card.querySelectorAll('.demo-step').forEach(function (step) {
        var delay = parseInt(step.getAttribute('data-delay') || '0');
        setTimeout(function () { step.classList.add('on'); }, delay);
      });
      var result = card.querySelector('.demo-result');
      if (result) {
        var rDelay = parseInt(result.getAttribute('data-delay') || '7200');
        setTimeout(function () { result.classList.add('on'); }, rDelay);
      }
    }

    function startBar() {
      if (!bar || reduce) return;
      bar.style.transition = 'none';
      bar.style.width = '0';
      requestAnimationFrame(function () {
        requestAnimationFrame(function () {
          bar.style.transition = 'width ' + CYCLE + 'ms linear';
          bar.style.width = '100%';
        });
      });
    }

    function showCard(idx) {
      cards.forEach(function (c, i) {
        var active = i === idx;
        c.classList.toggle('active', active);
        resetCard(c);
      });
      tabs.forEach(function (t, i) { t.classList.toggle('active', i === idx); });
      current = idx;
      animateCard(cards[idx]);
      startBar();
    }

    function startCycle() {
      if (timer) clearInterval(timer);
      timer = setInterval(function () { showCard((current + 1) % cards.length); }, CYCLE);
    }

    tabs.forEach(function (tab, i) {
      tab.addEventListener('click', function () {
        clearInterval(timer);
        showCard(i);
        startCycle();
      });
    });

    showCard(0);
    if (!reduce) startCycle();
  }

  // Reveal on scroll
  var rv = document.querySelectorAll('.rv');
  if (reduce || !('IntersectionObserver' in window)) {
    rv.forEach(function (el) { el.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    rv.forEach(function (el) { io.observe(el); });
  }

  // Odkazy na garanci otevřou odpověď ve FAQ
  var faqG = document.getElementById('garance');
  if (faqG) {
    document.querySelectorAll('a[href="#garance"]').forEach(function (a) {
      a.addEventListener('click', function () { faqG.open = true; faqG.parentNode.classList.add('in'); });
    });
    var openHash = function () { if (location.hash === '#garance') { faqG.open = true; faqG.scrollIntoView(); } };
    window.addEventListener('hashchange', openHash);
    openHash();
  }

  // Psací efekt v hlavním nadpisu
  var typed = document.getElementById('typed');
  if (typed && !reduce) {
    var h1 = typed.closest('h1');
    var plain = typed.querySelector('.type-plain');
    var col = typed.querySelector('.em');
    var phrases = [['práce, ', 'za kterou vás platí.'], ['', 'více volného času.'], ['', 'čas na to podstatné.'], ['', 'prostor pro další projekty.']];
    var idx = 0, n = (phrases[0][0] + phrases[0][1]).length, del = true;
    var put = function (p, c) { plain.textContent = p[0].slice(0, c); col.textContent = p[1].slice(0, Math.max(0, c - p[0].length)); };
    var reserve = function () {
      h1.style.minHeight = '';
      var max = 0;
      phrases.forEach(function (p) { put(p, 99); max = Math.max(max, h1.offsetHeight); });
      put(phrases[idx], n);
      h1.style.minHeight = max + 'px';
    };
    var caret = document.createElement('span');
    caret.className = 'type-caret';
    caret.setAttribute('aria-hidden', 'true');
    typed.appendChild(caret);
    reserve();
    if (document.fonts) document.fonts.ready.then(reserve);
    window.addEventListener('resize', reserve);
    var tick = function () {
      var wait;
      if (del) {
        n--; put(phrases[idx], n); wait = 35;
        if (n <= 0) { del = false; idx = (idx + 1) % phrases.length; wait = 350; }
      } else {
        var len = (phrases[idx][0] + phrases[idx][1]).length;
        n++; put(phrases[idx], n); wait = 70;
        if (n >= len) { del = true; wait = 2400; }
      }
      setTimeout(tick, wait);
    };
    setTimeout(tick, 2800);
  }

  // Kroky jako kartičky
  var deck = document.querySelector('.steps[data-deck]');
  if (deck) {
    var steps = [].slice.call(deck.querySelectorAll('.step'));
    var base = steps.length - 1, pos = 0, busy = false;
    var nav = deck.nextElementSibling;
    var count = nav.querySelector('.deck-count');
    deck.classList.add('deck');
    nav.hidden = false;
    var layout = function () {
      var total = pos === base ? steps.length : base;
      deck.classList.toggle('egg-on', pos === base);
      steps.forEach(function (s, i) {
        var p = i < total ? (i - pos + total) % total : 4;
        s.setAttribute('data-pos', p);
        s.setAttribute('aria-hidden', p === 0 ? 'false' : 'true');
        s.inert = p !== 0;
      });
      count.textContent = (pos + 1) + ' / ' + total;
    };
    var go = function (dir) {
      if (busy) return;
      var next = dir > 0 ? (pos === base ? 0 : pos + 1) : (pos === 0 ? base - 1 : pos - 1);
      if (reduce) { pos = next; layout(); return; }
      busy = true;
      var moving = steps[dir > 0 ? pos : next];
      moving.classList.add('out');
      setTimeout(function () {
        pos = next; layout();
        moving.classList.remove('out');
        setTimeout(function () { busy = false; }, 250);
      }, 380);
    };
    nav.querySelector('.deck-prev').addEventListener('click', function () { go(-1); });
    nav.querySelector('.deck-next').addEventListener('click', function () { go(1); });
    deck.addEventListener('click', function (e) { if (!e.target.closest('a')) go(1); });
    layout();
  }

  // Calculator
  var p = document.getElementById('c-people');
  var h = document.getElementById('c-hours');
  var r = document.getElementById('c-rate');
  if (p && h && r) {
    var fmt = function (n) { return Math.round(n).toLocaleString('cs-CZ') + ' Kč'; };
    var upd = function () {
      var people = +p.value, hours = +h.value, rate = +r.value;
      var yearHours = people * hours * 52;
      document.getElementById('o-people').textContent = people;
      document.getElementById('o-hours').textContent = hours + ' h';
      document.getElementById('o-rate').textContent = fmt(rate);
      document.getElementById('o-year').textContent = fmt(yearHours * rate);
      document.getElementById('o-sub').textContent = 'To je ' + yearHours.toLocaleString('cs-CZ') + ' hodin práce ročně, kterou by mohl dělat agent.';
    };
    [p, h, r].forEach(function (el) { el.addEventListener('input', upd); });
    upd();
  }
})();
