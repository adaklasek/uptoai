(function () {
  var hub = document.querySelector('.hubx');
  if (!hub) return;
  var NS = 'http://www.w3.org/2000/svg';
  var svg = hub.querySelector('.hubx-stage > svg');
  var core = hub.querySelector('.hubx-core');
  var cap = hub.querySelector('.hubx-cap');
  var nodes = [].slice.call(hub.querySelectorAll('.hubx-node'));
  var wires = [].slice.call(svg.querySelectorAll('.hubx-wire'));
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var idle = cap.innerHTML;
  function bounce() { core.classList.remove('hit'); void core.offsetWidth; core.classList.add('hit'); }
  // inward = od nástroje do středu, jinak ze středu k nástroji
  function pulse(i, inward, done) {
    var p = wires[i].cloneNode();
    p.setAttribute('class', 'hubx-pulse');
    svg.appendChild(p);
    var len = p.getTotalLength(), seg = 90, start = null;
    p.style.strokeDasharray = seg + ' ' + (len + seg);
    function step(t) {
      if (start === null) start = t;
      var k = Math.min((t - start) / 1100, 1);
      var head = k * (len + seg);
      p.style.strokeDashoffset = inward ? seg - head : head - len - seg;
      if (inward && !p.hit && head >= len) { p.hit = true; bounce(); if (done) done(); }
      if (k < 1) requestAnimationFrame(step); else p.remove();
    }
    p.style.strokeDashoffset = inward ? seg : -len - seg;
    requestAnimationFrame(step);
  }
  function run(i) {
    if (reduce) return;
    var out = (i + 3 + Math.floor(Math.random() * 5)) % nodes.length;
    pulse(i, true, function () { setTimeout(function () { pulse(out, false); }, 150); });
  }
  var active = -1;
  function show(i) {
    active = i;
    nodes.forEach(function (n, j) { n.classList.toggle('on', i === j); wires[j].classList.toggle('on', i === j); });
    if (i < 0) { cap.innerHTML = idle; return; }
    cap.innerHTML = '<b></b> ';
    cap.firstChild.textContent = nodes[i].getAttribute('aria-label') + ':';
    cap.appendChild(document.createTextNode(nodes[i].getAttribute('data-text')));
  }
  nodes.forEach(function (n, i) {
    n.addEventListener('mouseenter', function () { show(i); run(i); });
    n.addEventListener('mouseleave', function () { show(-1); });
    n.addEventListener('focus', function () { show(i); });
    n.addEventListener('blur', function () { show(-1); });
    n.addEventListener('click', function () { show(i); run(i); });
  });
  var order = [0, 7, 2, 5, 4, 9, 1, 6, 3, 8], k = 0;
  if (!reduce) {
    run(order[0]);
    setInterval(function () { if (!document.hidden && active < 0) run(order[++k % order.length]); }, 1300);
  }
})();
