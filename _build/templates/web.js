(function () {
  'use strict';
  var KEY = 'sdh-progress-v1', TKEY = 'sdh-theme';
  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
  var S = load(); S.visited = S.visited || {}; S.done = S.done || {}; S.current = S.current || {};
  var $ = function (q, el) { return (el || document).querySelector(q); };
  var $$ = function (q, el) { return Array.prototype.slice.call((el || document).querySelectorAll(q)); };
  var main = $('main');
  var pages = $$('main > section, main > article');
  pages.forEach(function (p) { p.classList.add('page'); });
  var LESSONS = $$('article.chapter').map(function (a) { return a.dataset.lid; });

  /* ---------- theme ---------- */
  function setTheme(t) { document.documentElement.setAttribute('data-theme', t); try { localStorage.setItem(TKEY, t); } catch (e) {} $('#theme').textContent = t === 'dark' ? '☀' : '☾'; }
  var t0 = null; try { t0 = localStorage.getItem(TKEY); } catch (e) {}
  setTheme(t0 || (window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'));
  $('#theme').onclick = function () { setTheme(document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark'); };

  /* ---------- nav ---------- */
  $('#menu').onclick = function () { document.body.classList.toggle('nav'); };
  $('.backdrop').onclick = function () { document.body.classList.remove('nav'); };
  $$('.side .gh').forEach(function (g) { g.onclick = function (e) { var grp = g.parentElement; if (e.target.closest('a')) { grp.classList.add('open'); return; } grp.classList.toggle('open'); }; });

  function show(id, anchor) {
    var page = document.getElementById(id) || pages[0];
    pages.forEach(function (p) { p.classList.toggle('on', p === page); });
    $$('.side .it').forEach(function (i) { i.classList.toggle('cur', i.dataset.page === page.id); });
    var cur = $('.side .it.cur'); if (cur) { var g = cur.closest('.grp'); if (g) g.classList.add('open'); }
    if (page.id.indexOf('part-') === 0) { var pg = $('.side .grp[data-part="' + page.id.slice(5) + '"]'); if (pg) pg.classList.add('open'); }
    document.body.classList.remove('nav');
    pauseOthers(page);
    if (page.classList.contains('chapter')) { initWalk(page); }
    if (page.id !== 'home' && location.hash) { S.last = location.hash; save(); }
    var target = anchor ? document.getElementById(anchor) : null;
    if (target && !page.contains(target)) target = null;
    if (target) {
      var st = target.closest('.step');
      if (st) { var w = st.closest('.walk'); goStep(w, +st.dataset.i, true); }
      setTimeout(function () { target.scrollIntoView({ block: 'start' }); window.scrollBy(0, -70); target.classList.add('flash'); setTimeout(function () { target.classList.remove('flash'); }, 1700); }, 30);
    } else { window.scrollTo(0, 0); }
    document.title = (page.querySelector('h1') ? page.querySelector('h1').textContent + ' · ' : '') + 'System Design — Εγχειρίδιο';
  }
  function route() {
    var h;
    try { h = decodeURIComponent(location.hash.replace(/^#\/?/, '')); }
    catch (e) { show('home'); return; }
    if (!h) { show('home'); return; }
    var parts = h.split('/');
    var id = parts[0], anchor = parts[1];
    var el = document.getElementById(id);
    var page = el && el.closest('.page');
    if (!page) { show('home'); return; }
    show(page.id, el === page ? anchor : id);
  }
  window.addEventListener('hashchange', route);
  // internal links like href="#ch-xxx" -> route
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="#"]'); if (!a) return;
    var h = a.getAttribute('href'); if (h.indexOf('#/') === 0) return;
    var t = document.getElementById(h.slice(1)); if (!t) return;
    var pg = t.closest('.page'); if (!pg) return;
    e.preventDefault();
    location.hash = '#/' + pg.id + (t === pg ? '' : '/' + t.id);
  });

  /* ---------- walkthrough stepper ---------- */
  function pauseOthers(page) { $$('svg.dg').forEach(function (s) { if (!page.contains(s) && s.pauseAnimations) { try { s.pauseAnimations(); } catch (e) {} } }); }
  function initWalk(page) {
    $$('.walk', page).forEach(function (w) {
      if (w.dataset.init) { goStep(w, +(w.dataset.cur || 0)); return; }
      w.dataset.init = 1; w.classList.add('one');
      var lid = w.dataset.lesson;
      $('.wprev', w).onclick = function () { goStep(w, +w.dataset.cur - 1); };
      $('.wnext', w).onclick = function () {
        if (+w.dataset.cur < $$('.step', w).length - 1) {
          goStep(w, +w.dataset.cur + 1);
        } else {
          var next = w.closest('.sec').nextElementSibling;
          if (next && next.id) location.hash = '#/' + page.id + '/' + next.id;
        }
      };
      $$('.wdot', w).forEach(function (d) { d.onclick = function () { goStep(w, +d.dataset.go); }; });
      $('.wplay', w).onclick = function () { togglePlay(w); };
      $('.wmode', w).onclick = function () {
        var one = w.classList.toggle('one');
        this.textContent = one ? 'Όλα τα βήματα' : 'Ένα βήμα τη φορά';
        syncAnimations(w);
        if (one) goStep(w, +w.dataset.cur);
      };
      var v = S.visited[lid] || [];
      var current = Number.isInteger(S.current[lid]) ? S.current[lid] : (v.length ? Math.max.apply(null, v) : 0);
      goStep(w, current, true);
    });
  }
  function goStep(w, i, quiet) {
    var steps = $$('.step', w); if (!steps.length) return;
    i = Math.max(0, Math.min(steps.length - 1, i)); w.dataset.cur = i;
    steps.forEach(function (s, k) { s.classList.toggle('cur', k === i); });
    syncAnimations(w);
    var lid = w.dataset.lesson; var v = S.visited[lid] || [];
    if (v.indexOf(i) < 0) { v.push(i); S.visited[lid] = v; }
    S.current[lid] = i;
    if (!quiet) S.last = '#/chapter-' + lid + '/' + steps[i].id;
    save();
    $$('.wdot', w).forEach(function (d, k) { d.classList.toggle('cur', k === i); d.classList.toggle('seen', v.indexOf(k) >= 0); });
    $('.wprev', w).disabled = i === 0;
    var next = $('.wnext', w);
    var label = i === steps.length - 1 ? 'Τέλος οδηγού →' : 'Επόμενο βήμα →';
    next.textContent = label;
    next.setAttribute('aria-label', label);
    if (!quiet && w.classList.contains('one')) { var top = w.getBoundingClientRect().top; if (top < 0 || top > innerHeight * .6) { w.scrollIntoView({ block: 'start' }); window.scrollBy(0, -66); } }
    renderProgress();
  }
  function togglePlay(w) {
    var paused = !w.dataset.paused; if (paused) w.dataset.paused = 1; else delete w.dataset.paused;
    $('.wplay', w).textContent = paused ? '▶' : '❚❚';
    $('.wplay', w).setAttribute('aria-label', paused ? 'Συνέχεια animation' : 'Παύση animation');
    syncAnimations(w);
  }
  function syncAnimations(w) {
    $$('svg.dg', w).forEach(function (s) {
      if (!s.pauseAnimations) return;
      var hidden = w.classList.contains('one') && !s.closest('.step.cur');
      if (w.dataset.paused || hidden) s.pauseAnimations();
      else s.unpauseAnimations();
    });
  }
  document.addEventListener('keydown', function (e) {
    if (e.target.closest('input, textarea')) return;
    var page = $('.page.on'); if (!page) return; var w = $('.walk.one', page); if (!w) return;
    if (e.key === 'ArrowRight') { goStep(w, +w.dataset.cur + 1); e.preventDefault(); }
    else if (e.key === 'ArrowLeft') { goStep(w, +w.dataset.cur - 1); e.preventDefault(); }
    else if (e.key === ' ' && !e.target.closest('button, summary, a')) { togglePlay(w); e.preventDefault(); }
  });

  /* ---------- progress ---------- */
  $$('input[data-done]').forEach(function (cb) {
    cb.checked = !!S.done[cb.dataset.done];
    cb.onchange = function () { S.done[cb.dataset.done] = cb.checked; save(); renderProgress(); };
  });
  function renderProgress() {
    var done = LESSONS.filter(function (l) { return S.done[l]; }).length;
    $('#progtxt').textContent = done + ' / ' + LESSONS.length;
    $('#progbar').style.width = (100 * done / Math.max(1, LESSONS.length)) + '%';
    $$('.side .it[data-lid]').forEach(function (it) {
      var lid = it.dataset.lid; var n = +it.dataset.n || 1; var v = (S.visited[lid] || []).length;
      it.classList.toggle('done', !!S.done[lid]); var pc = $('.pc', it); if (pc) pc.textContent = S.done[lid] ? '' : (v ? Math.round(100 * v / n) + '%' : '');
    });
    $$('.side .grp[data-part]').forEach(function (g) {
      var items = $$('.it[data-lid]', g); var d = items.filter(function (i) { return S.done[i.dataset.lid]; }).length;
      var c = $('.cnt', g); if (c) c.textContent = d + '/' + items.length;
    });
    $$('.home .pc[data-part]').forEach(function (c) {
      var ls = (c.dataset.lessons || '').split(','); var d = ls.filter(function (l) { return S.done[l]; }).length;
      $('.p', c).textContent = d + ' / ' + ls.length + ' ολοκληρωμένα';
    });
  }
  // chapter prev/next links
  $$('article.chapter').forEach(function (a, k) {
    var nav = $('.ch-nav', a); if (!nav) return;
    var prev = LESSONS[k - 1], next = LESSONS[k + 1], html = '';
    if (prev) html += '<a href="#/chapter-' + prev + '">← ' + document.querySelector('#chapter-' + prev + ' h1').textContent + '</a>';
    if (next) html += '<a href="#/chapter-' + next + '">' + document.querySelector('#chapter-' + next + ' h1').textContent + ' →</a>';
    nav.innerHTML = html;
  });
  var cont = $('#continue'); if (cont) cont.onclick = function () { location.hash = S.last && S.last !== '#/home' ? S.last : '#/chapter-' + LESSONS[0]; };

  /* ---------- search ---------- */
  function norm(s) { return (s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/ς/g, 'σ'); }
  var IDX = [];
  pages.forEach(function (p) {
    var ptitle = p.querySelector('h1') ? p.querySelector('h1').textContent : '';
    $$('.step', p).forEach(function (s) { IDX.push({ page: p.id, id: s.id, title: $('h4', s).textContent, where: ptitle + ' · βήμα ' + (+s.dataset.i + 1), text: s.textContent }); });
    $$('h1, h2, h3, dt, .box, details', p).forEach(function (h) {
      if (h.closest('.step')) return;
      if (!h.id) h.id = p.id + '-x' + IDX.length;
      var txt = [h.textContent];
      if (h.matches('h1, h2, h3, dt')) {
        for (var el = h.nextElementSibling; el && !el.matches('h1, h2, h3, dt, .gl-letter'); el = el.nextElementSibling) {
          if (!el.matches('.walk, .box, details, dl')) txt.push(el.textContent);
        }
      }
      IDX.push({ page: p.id, id: h.id, title: ($('summary, .box-h', h) || h).textContent.slice(0, 120), where: ptitle, text: txt.join(' ') });
    });
  });
  IDX.forEach(function (r) { r.n = norm(r.title + ' ' + r.text); r.nt = norm(r.title); });
  var inp = $('#q'), box = $('#results'), sel = -1;
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function snippet(r, terms) {
    var t = r.text.replace(/\s+/g, ' '); var nt = norm(t); var i = nt.indexOf(terms[0]); if (i < 0) i = 0;
    var s = t.slice(Math.max(0, i - 60), i + 140);
    var j = norm(s).indexOf(terms[0]);
    var end = j + terms[0].length;
    var out = j < 0 ? esc(s) : esc(s.slice(0, j)) + '<mark>' + esc(s.slice(j, end)) + '</mark>' + esc(s.slice(end));
    return (i > 60 ? '…' : '') + out + '…';
  }
  function search() {
    var q = norm(inp.value.trim()); if (q.length < 2) { box.classList.remove('on'); return; }
    var terms = q.split(/\s+/);
    var res = IDX.filter(function (r) { return terms.every(function (t) { return r.n.indexOf(t) >= 0; }); })
      .map(function (r) { return { r: r, s: terms.reduce(function (a, t) { return a + (r.nt.indexOf(t) >= 0 ? 5 : 0); }, 0) }; })
      .sort(function (a, b) { return b.s - a.s; }).slice(0, 40);
    box.innerHTML = res.length ? res.map(function (x, k) { return '<div class="res" data-k="' + k + '" data-page="' + x.r.page + '" data-id="' + x.r.id + '"><b>' + esc(x.r.title) + '</b><span class="where">' + esc(x.r.where) + '</span><div>' + snippet(x.r, terms) + '</div></div>'; }).join('') : '<div class="res">Κανένα αποτέλεσμα</div>';
    box.classList.add('on'); sel = -1;
  }
  inp.addEventListener('input', search);
  inp.addEventListener('focus', search);
  inp.addEventListener('keydown', function (e) {
    var items = $$('.res[data-page]', box);
    if (e.key === 'ArrowDown') { sel = Math.min(items.length - 1, sel + 1); } else if (e.key === 'ArrowUp') { sel = Math.max(0, sel - 1); }
    else if (e.key === 'Enter' && items.length) { (items[sel] || items[0]).click(); return; } else if (e.key === 'Escape') { box.classList.remove('on'); inp.blur(); return; } else return;
    items.forEach(function (it, k) { it.classList.toggle('sel', k === sel); }); e.preventDefault();
  });
  box.addEventListener('click', function (e) { var r = e.target.closest('.res[data-page]'); if (!r) return; box.classList.remove('on'); inp.blur(); location.hash = '#/' + r.dataset.page + '/' + r.dataset.id; });
  document.addEventListener('click', function (e) { if (!e.target.closest('.search')) box.classList.remove('on'); });
  document.addEventListener('keydown', function (e) { if ((e.key === 'k' && (e.metaKey || e.ctrlKey)) || (e.key === '/' && !e.target.closest('input'))) { e.preventDefault(); inp.focus(); } });

  renderProgress();
  route();
})();
