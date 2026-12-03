// Wiki: Suche über alle Seiten (window.WIKI_INDEX aus search.js) und Filter der Gegenstandsliste.
(function () {
  var main = document.querySelector('main.wiki');
  if (!main) return;
  var base = main.getAttribute('data-base'), root = main.getAttribute('data-root');
  function norm(s) { return (s || '').toLowerCase().replace(/ß/g, 'ss').normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
  var idx = window.WIKI_INDEX || [];
  idx.forEach(function (x) { x.k = norm(x[0]); });
  document.querySelectorAll('.wsearch').forEach(function (form) {
    var input = form.querySelector('input'), out = form.querySelector('.wresults');
    function show() {
      var q = norm(input.value.trim());
      out.innerHTML = '';
      if (q.length < 2) { out.hidden = true; return; }
      var hits = idx.filter(function (x) { return x.k.indexOf(q) >= 0; });
      hits.sort(function (a, b) { return (a.k.indexOf(q) !== 0) - (b.k.indexOf(q) !== 0) || a.k.length - b.k.length; });
      hits.slice(0, 14).forEach(function (x) {
        var a = document.createElement('a');
        a.href = base + x[1];
        if (x[3]) { var img = document.createElement('img'); img.src = root + x[3]; img.alt = ''; a.appendChild(img); }
        var b = document.createElement('b'); b.textContent = x[0]; a.appendChild(b);
        var s = document.createElement('small'); s.textContent = x[2]; a.appendChild(s);
        out.appendChild(a);
      });
      if (!hits.length) { var p = document.createElement('p'); p.className = 'none'; p.textContent = form.getAttribute('data-none'); out.appendChild(p); }
      out.hidden = false;
    }
    input.addEventListener('input', show);
    input.addEventListener('focus', show);
    input.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') { out.hidden = true; } });
    form.addEventListener('submit', function (ev) { ev.preventDefault(); var f = out.querySelector('a'); if (f) location.href = f.href; });
    document.addEventListener('click', function (ev) { if (!form.contains(ev.target)) out.hidden = true; });
  });
  var list = document.getElementById('ilist');
  if (list) {
    var rows = Array.prototype.slice.call(list.querySelectorAll('li')), kind = 'all', text = '';
    rows.forEach(function (r) { r.k = norm(r.getAttribute('data-n')); });
    var count = document.getElementById('icount'), chips = document.querySelectorAll('.chips button');
    function apply() {
      var n = 0;
      rows.forEach(function (r) { var ok = (kind === 'all' || r.getAttribute('data-k') === kind) && (!text || r.k.indexOf(text) >= 0); r.hidden = !ok; if (ok) n++; });
      if (count) count.textContent = n;
    }
    chips.forEach(function (b) {
      b.addEventListener('click', function () {
        chips.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        kind = b.getAttribute('data-k');
        history.replaceState(null, '', kind === 'all' ? location.pathname : '#' + kind);
        apply();
      });
    });
    var f = document.getElementById('ifilter');
    if (f) f.addEventListener('input', function () { text = norm(f.value.trim()); apply(); });
    var h = location.hash.slice(1);
    if (h) { var btn = document.querySelector('.chips button[data-k="' + h + '"]'); if (btn) btn.click(); }
  }
})();
