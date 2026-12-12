/* ==========================================================================
   《面向经管专业的智能体通识》· 全书单页阅读
   目录树展开 / 滚动同步 / 进度条 / 插图放大
   ========================================================================== */
(function () {
  'use strict';

  var rd = document.getElementById('rd');
  var side = document.getElementById('rdSide');
  var menu = document.getElementById('rdMenu');
  var closeBtn = document.getElementById('rdClose');
  var scrim = document.getElementById('rdScrim');
  var bar = document.getElementById('progressBar');
  var stateEl = document.getElementById('rdState');
  var list = document.getElementById('rdOut');

  var parts = list ? [].slice.call(list.querySelectorAll('.sb-part')) : [];
  var links = list ? [].slice.call(list.querySelectorAll('a[href^="#"]')) : [];
  var targets = links.map(function (a) {
    return document.getElementById(a.getAttribute('href').slice(1));
  });

  /* ---------------- 抽屉（窄屏） ---------------- */
  function setDrawer(on) {
    if (!rd) return;
    rd.classList.toggle('open', on);
    if (scrim) scrim.hidden = !on;
    if (menu) menu.setAttribute('aria-expanded', on ? 'true' : 'false');
    document.body.style.overflow = on ? 'hidden' : '';
  }
  if (menu) {
    menu.addEventListener('click', function () {
      setDrawer(!rd.classList.contains('open'));
    });
  }
  if (closeBtn) closeBtn.addEventListener('click', function () { setDrawer(false); });
  if (scrim) scrim.addEventListener('click', function () { setDrawer(false); });

  /* ---------------- 目录树 ---------------- */
  /* 一次只展开一篇：整本书全展开会有七十多条，侧栏变成一根长面条。
     当前在读的那篇永远是展开的那篇，其余收起。 */
  function openPart(li) {
    parts.forEach(function (x) { x.classList.toggle('open', x === li); });
  }

  function reveal(a) {
    if (!side || window.innerWidth <= 1024) return;
    var ar = a.getBoundingClientRect();
    var sr = side.getBoundingClientRect();
    var top = ar.top - sr.top + side.scrollTop;
    var bottom = top + ar.height;
    var view = side.clientHeight;
    if (top - 96 < side.scrollTop) {
      side.scrollTop = Math.max(0, top - 96);
    } else if (bottom + 96 > side.scrollTop + view) {
      side.scrollTop = bottom + 96 - view;
    }
  }

  /* ---------------- 跳转 ---------------- */
  var smooth = !window.matchMedia('(prefers-reduced-motion:reduce)').matches;

  function jump(id, instant) {
    var t = document.getElementById(id);
    if (!t) return;
    var y = Math.max(0, t.getBoundingClientRect().top + window.scrollY - 62);
    window.scrollTo({ top: y, behavior: (instant || !smooth) ? 'auto' : 'smooth' });
    if (history.replaceState) history.replaceState(null, '', '#' + id);
  }

  var cur = null;

  function mark(i, force) {
    var a = links[i];
    if (!a) return;
    if (a === cur && !force) return;
    if (cur) cur.classList.remove('on');
    a.classList.add('on');
    cur = a;

    var li = a.closest('.sb-part');
    if (!li) return;
    parts.forEach(function (x) {
      x.classList.toggle('on', x === li);
      if (x === li) x.classList.add('open');
      else x.classList.remove('open');
    });
    var label = li.querySelector('.sb-hd b');
    if (stateEl && label) stateEl.textContent = label.textContent;
    reveal(a);
  }

  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('#rdOut a[href^="#"]');
    if (!a) return;
    e.preventDefault();
    var li = a.closest('.sb-part');
    if (li && !li.classList.contains('open')) openPart(li);
    jump(a.getAttribute('href').slice(1));
    mark(links.indexOf(a), true);
    if (window.innerWidth <= 1024) setDrawer(false);
  });

  /* ---------------- 滚动同步 ---------------- */
  function upd() {
    if (!bar) return;
    var h = document.documentElement.scrollHeight - window.innerHeight;
    var p = h > 0 ? (window.scrollY / h) * 100 : 0;
    bar.style.width = Math.min(100, Math.max(0, p)) + '%';
  }

  function sync() {
    upd();
    if (!targets.length) return;
    var line = window.innerHeight * 0.3;
    var idx = 0;
    for (var i = 0; i < targets.length; i++) {
      var t = targets[i];
      if (t && t.getBoundingClientRect().top <= line) idx = i;
    }
    if (window.innerHeight + window.scrollY >=
        document.documentElement.scrollHeight - 4) {
      idx = targets.length - 1;
    }
    mark(idx);
  }

  var ticking = false;
  window.addEventListener('scroll', function () {
    if (ticking) return;
    ticking = true;
    window.requestAnimationFrame(function () { ticking = false; sync(); });
  }, { passive: true });

  window.addEventListener('resize', function () {
    if (window.innerWidth > 1024 && rd && rd.classList.contains('open')) {
      setDrawer(false);
    }
    sync();
  });

  /* ---------------- 键盘 ---------------- */
  document.addEventListener('keydown', function (e) {
    if (e.metaKey || e.ctrlKey || e.altKey) return;

    if (e.key === 'Escape') {
      if (rd && rd.classList.contains('open')) { setDrawer(false); return; }
    }

    var tag = (e.target.tagName || '').toLowerCase();
    if (tag === 'input' || tag === 'textarea' || e.target.isContentEditable) return;
    var k = e.key.toLowerCase();
    if (k !== 'j' && k !== 'k') return;
    if (!links.length) return;

    var i = links.indexOf(cur);
    if (i < 0) i = 0;
    var n = k === 'j'
      ? Math.min(links.length - 1, i + 1)
      : Math.max(0, i - 1);
    if (n === i) return;
    e.preventDefault();
    jump(links[n].getAttribute('href').slice(1));
    mark(n, true);
  });

  /* ---------------- 插图放大 ---------------- */
  var box = document.getElementById('figBox');
  var boxImg = document.getElementById('figBoxImg');

  function closeBox() {
    if (!box) return;
    box.hidden = true;
    document.body.style.overflow = '';
  }
  if (box) {
    box.addEventListener('click', closeBox);
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !box.hidden) closeBox();
    });
  }
  document.addEventListener('click', function (e) {
    var fig = e.target.closest && e.target.closest('.fig');
    if (!fig || !box || !boxImg) return;
    boxImg.src = fig.getAttribute('data-src');
    boxImg.alt = fig.getAttribute('data-alt') || '';
    box.hidden = false;
    document.body.style.overflow = 'hidden';
  });
  document.addEventListener('keydown', function (e) {
    if ((e.key === 'Enter' || e.key === ' ') && e.target.classList &&
        e.target.classList.contains('fig')) {
      e.preventDefault();
      e.target.click();
    }
  });

  /* ---------------- 启动 ---------------- */
  function boot() {
    if (location.hash.length > 1) {
      var id = location.hash.slice(1);
      jump(id, true);
      for (var i = 0; i < links.length; i++) {
        if (links[i].getAttribute('href') === '#' + id) { mark(i, true); break; }
      }
    }
    sync();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
})();
