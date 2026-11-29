/* AriesLinter site: small progressive enhancements. The page works without this file. */
(function () {
  'use strict';
  var doc = document, root = doc.documentElement, body = doc.body;
  var $ = function (s, c) { return (c || doc).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || doc).querySelectorAll(s)); };
  var wait = function (ms) { return new Promise(function (r) { setTimeout(r, ms); }); };

  /* theme */
  var themeBtn = $('[data-theme-toggle]');
  if (themeBtn) themeBtn.addEventListener('click', function () {
    var next = root.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
    root.setAttribute('data-theme', next);
    var meta = $('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', next === 'light' ? '#fbf6ef' : '#140e0a');
    try { localStorage.setItem('aries-theme', next); } catch (e) {}
  });

  /* mobile menu */
  var nav = $('.nav'), menuBtn = $('[data-menu]');
  function closeMenu() { if (nav) nav.classList.remove('is-open'); if (menuBtn) menuBtn.setAttribute('aria-expanded', 'false'); }
  if (menuBtn && nav) {
    menuBtn.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    $$('.nav-links a').forEach(function (a) { a.addEventListener('click', closeMenu); });
    doc.addEventListener('keydown', function (e) { if (e.key === 'Escape') { closeMenu(); menuBtn.focus(); } });
  }

  /* generic roving tabs */
  function rove(tabs, select) {
    tabs.forEach(function (tab, i) {
      tab.addEventListener('keydown', function (e) {
        var n = -1;
        if (e.key === 'ArrowDown' || e.key === 'ArrowRight') n = (i + 1) % tabs.length;
        else if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') n = (i - 1 + tabs.length) % tabs.length;
        else if (e.key === 'Home') n = 0;
        else if (e.key === 'End') n = tabs.length - 1;
        if (n < 0) return;
        e.preventDefault();
        select(tabs[n]); tabs[n].focus();
      });
    });
  }

  /* smell catalog */
  var smellTabs = $$('.rail-i');
  if (smellTabs.length) {
    var panels = $$('.smell');
    var selectSmell = function (tab, push) {
      var id = tab.getAttribute('href').slice(1);
      smellTabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.setAttribute('tabindex', on ? '0' : '-1');
      });
      panels.forEach(function (p) { p.classList.toggle('is-on', p.id === id); });
      if (push && history.replaceState) history.replaceState(null, '', '#' + id);
      if (push && window.innerWidth <= 1020) {
        var p = doc.getElementById(id);
        if (p && p.scrollIntoView) p.scrollIntoView({ block: 'start' });
      }
    };
    smellTabs.forEach(function (t) {
      t.addEventListener('click', function (e) { e.preventDefault(); selectSmell(t, true); });
    });
    rove(smellTabs, function (t) { selectSmell(t, true); });
    var start = smellTabs[0];
    if (location.hash.indexOf('#smell-') === 0) {
      var m = smellTabs.filter(function (t) { return t.getAttribute('href') === location.hash; })[0];
      if (m) start = m;
    }
    selectSmell(start, false);
    window.addEventListener('hashchange', function () {
      var m2 = smellTabs.filter(function (t) { return t.getAttribute('href') === location.hash; })[0];
      if (m2) { selectSmell(m2, false); var s2 = $('#smells'); if (s2) s2.scrollIntoView(); }
    });
    if (start !== smellTabs[0]) { var sec = $('#smells'); if (sec) sec.scrollIntoView(); }
  }

  /* OS tabs */
  var osTabs = $$('[data-os-tab]'), steps = $('.in-steps');
  if (osTabs.length && steps) {
    var selectOs = function (tab) {
      var os = tab.getAttribute('data-os-tab');
      steps.setAttribute('data-os', os);
      osTabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.setAttribute('tabindex', on ? '0' : '-1');
      });
    };
    osTabs.forEach(function (t) { t.addEventListener('click', function () { selectOs(t); }); });
    rove(osTabs, selectOs);
    var ua = (navigator.userAgent || '') + ' ' + (navigator.platform || '');
    selectOs(/Win/i.test(ua) && !/Darwin|Mac/i.test(ua) ? osTabs[1] : osTabs[0]);
  }

  /* copy buttons */
  var live = doc.createElement('span');
  live.className = 'sr'; live.setAttribute('role', 'status'); body.appendChild(live);
  function legacyCopy(text) {
    var ta = doc.createElement('textarea');
    ta.value = text; ta.setAttribute('readonly', ''); ta.style.cssText = 'position:fixed;opacity:0;top:0';
    body.appendChild(ta); ta.select();
    var ok = false;
    try { ok = doc.execCommand('copy'); } catch (e) {}
    body.removeChild(ta); return ok;
  }
  $$('[data-copy]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var code = $('code', btn.parentNode); if (!code) return;
      var text = code.textContent.replace(/\n$/, '');
      var done = function (ok) {
        var l = $('.copy-l', btn);
        if (!ok) return;
        btn.classList.add('is-done'); l.textContent = body.getAttribute('data-l-copied'); live.textContent = body.getAttribute('data-l-copied');
        setTimeout(function () { btn.classList.remove('is-done'); l.textContent = body.getAttribute('data-l-copy'); live.textContent = ''; }, 1800);
      };
      if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(legacyCopy(text)); });
      else done(legacyCopy(text));
    });
  });

  /* active section in nav */
  if ('IntersectionObserver' in window) {
    var links = {};
    $$('.nav-links a[href^="#"]').forEach(function (a) { links[a.getAttribute('href').slice(1)] = a; });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        var a = links[en.target.id]; if (!a) return;
        if (en.isIntersecting) { Object.keys(links).forEach(function (k) { links[k].removeAttribute('aria-current'); }); a.setAttribute('aria-current', 'true'); }
        else a.removeAttribute('aria-current');
      });
    }, { rootMargin: '-35% 0px -55% 0px' });
    Object.keys(links).forEach(function (id) { var s = doc.getElementById(id); if (s) io.observe(s); });
  }

  /* hero editor: types the test, then the linter underlines each smell */
  var ed = $('[data-editor]');
  if (ed && root.classList.contains('motion-ok')) {
    var lines = $$('.line', ed), items = $$('.ed-prob li', ed), count = $('[data-count]', ed);
    var tpl = body.getAttribute('data-l-problems') || '{n}';
    var data = lines.map(function (line) {
      var tx = $('.tx', line), nodes = [], w = doc.createTreeWalker(tx, NodeFilter.SHOW_TEXT), n;
      while ((n = w.nextNode())) nodes.push({ node: n, text: n.nodeValue });
      nodes.forEach(function (o) { o.node.nodeValue = ''; });
      return { line: line, tx: tx, nodes: nodes };
    });
    var shown = 0;
    count.textContent = tpl.replace('{n}', '0');
    ed.setAttribute('data-ready', '');
    var type = function () {
      var caret = doc.createElement('span'); caret.className = 'caret';
      var p = Promise.resolve();
      data.forEach(function (d) {
        p = p.then(function () {
          d.tx.appendChild(caret);
          var q = Promise.resolve();
          d.nodes.forEach(function (o) {
            var i = 0;
            q = q.then(function step() {
              if (i >= o.text.length) return;
              // indentation lands at once; typing starts at the first visible character
              var lead = /^\s+/.exec(o.text.slice(i));
              var take = lead ? lead[0].length : 1;
              i += take; o.node.nodeValue = o.text.slice(0, i);
              return wait(lead ? 30 : 11 + Math.random() * 20).then(step);
            });
          });
          return q.then(function () {
            var flagged = $$('.sq[data-p]', d.line), seq = Promise.resolve();
            flagged.forEach(function (s) {
              seq = seq.then(function () {
                s.classList.add('on');
                var li = items.filter(function (x) { return x.getAttribute('data-p') === s.getAttribute('data-p'); })[0];
                if (li) { li.classList.add('on'); shown++; count.textContent = tpl.replace('{n}', String(shown)); }
                return wait(380);
              });
            });
            return seq;
          }).then(function () { if (caret.parentNode) caret.parentNode.removeChild(caret); return wait(d.nodes.length ? 170 : 40); });
        });
      });
      return p;
    };
    wait(450).then(type);
  }
})();
