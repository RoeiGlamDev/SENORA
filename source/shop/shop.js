/* SENORA shop: language and currency, the nav, the collection doors, the catalogue and the piece view.
   No libraries. Every string on the page is already in the HTML in both languages; this file only decides which one shows. */
(function () {
  'use strict';
  var d = document, root = d.documentElement;
  function $(s, c) { return (c || d).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); }
  var reduce = !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  var hoverless = !!(window.matchMedia && matchMedia('(hover: none)').matches);
  var store = {
    get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) { } }
  };
  function clamp(v, a, b) { return Math.min(b, Math.max(a, v)); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function T(en, zh) { return '<span class="t" lang="en">' + esc(en) + '</span><span class="t" lang="zh-Hans">' + esc(zh) + '</span>'; }

  var DATA = JSON.parse($('#catalog-data').textContent), FX = DATA.fx, ITEMS = DATA.items, BY = {};
  ITEMS.forEach(function (it, i) { it.i = i; BY[it.k] = it; });
  function usd(cny) { return '$' + (cny / FX).toFixed(2); }
  function rmb(cny) { return '¥' + cny; }
  function money(cny) { return '<span class="m" data-c="usd">' + usd(cny) + '</span><span class="m" data-c="cny">' + rmb(cny) + '</span>'; }
  function moneyOther(cny) { return '<span class="m" data-c="usd">' + rmb(cny) + '</span><span class="m" data-c="cny">' + usd(cny) + '</span>'; }

  /* ---------------------------------------------------------------- language and currency */
  function sync() {
    var l = root.getAttribute('data-lang'), c = root.getAttribute('data-cur');
    $$('[data-set-lang]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-set-lang') === l)); });
    $$('[data-set-cur]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-set-cur') === c)); });
    $$('[data-alt-en]').forEach(function (im) { im.alt = im.getAttribute(l === 'zh' ? 'data-alt-zh' : 'data-alt-en'); });
    d.title = l === 'zh' ? 'SENORA，来自一片小森林的手工皂与沐浴用品' : 'SENORA, handmade soap and bath from a small forest';
  }
  function setLang(l, byUser) {
    root.setAttribute('data-lang', l); root.lang = l === 'zh' ? 'zh-Hans' : 'en';
    if (byUser) { root.classList.add('switched'); store.set('senora-lang', l); if (!store.get('senora-cur')) root.setAttribute('data-cur', l === 'zh' ? 'cny' : 'usd'); }
    sync();
  }
  function setCur(c, byUser) {
    root.setAttribute('data-cur', c);
    if (byUser) { root.classList.add('switched'); store.set('senora-cur', c); }
    sync();
  }
  d.addEventListener('click', function (e) {
    var b = e.target.closest('[data-set-lang],[data-set-cur],[data-set-view]'); if (!b) return;
    if (b.hasAttribute('data-set-lang')) setLang(b.getAttribute('data-set-lang'), true);
    else if (b.hasAttribute('data-set-cur')) setCur(b.getAttribute('data-set-cur'), true);
    else setView(b.getAttribute('data-set-view'), true);
  });
  sync();

  /* ---------------------------------------------------------------- catalogue view: pictures or price list */
  var cat = $('#catalogue');
  function setView(v, byUser) {
    if (!cat) return;
    var anchor = byUser ? currentColl() : null, top = anchor ? anchor.getBoundingClientRect().top : 0;
    cat.setAttribute('data-view', v);
    if (typeof layoutAll === 'function') layoutAll();
    $$('[data-set-view]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-set-view') === v)); });
    if (byUser) { store.set('senora-view', v); if (anchor) window.scrollBy(0, anchor.getBoundingClientRect().top - top); }
  }
  if (store.get('senora-view') === 'list') setView('list');

  /* Justified rows: every picture keeps its own shape, each row fills the width, and row heights stay near one target.
     Without this script the CSS still makes rows; they are only less even. */
  var lists = $$('.plates, .giftrow');
  function layout(list) {
    var items = $$(':scope > li', list), isList = list.classList.contains('plates') && cat.getAttribute('data-view') === 'list';
    if (isList) { items.forEach(function (el) { el.style.flex = ''; }); list.classList.remove('laid'); return; }
    var cs = getComputedStyle(list), W = list.clientWidth, gap = parseFloat(cs.columnGap) || 20, target = parseFloat(cs.getPropertyValue('--row')) || 270;
    var rows = [], row = [], sum = 0, open = false;
    items.forEach(function (el) {
      var ar = parseFloat(el.style.getPropertyValue('--ar')) || 1.4;
      row.push({ el: el, ar: ar }); sum += ar; open = true;
      var h = (W - gap * (row.length - 1)) / sum;
      if (h > target) return;
      if (row.length > 1) {
        var h2 = (W - gap * (row.length - 2)) / (sum - ar);
        if (Math.abs(h2 - target) < Math.abs(h - target) && h2 < target * 1.5) { row.pop(); rows.push(row); row = [{ el: el, ar: ar }]; sum = ar; return; }
      }
      rows.push(row); row = []; sum = 0; open = false;
    });
    if (row.length) rows.push(row);
    rows.forEach(function (r, i) {
      var s = r.reduce(function (a, o) { return a + o.ar; }, 0), h = (W - gap * (r.length - 1)) / s;
      if (i === rows.length - 1 && open && h > target * 1.2) h = target * 1.08;        /* a short last row is not stretched */
      r.forEach(function (o) { o.el.style.flex = '0 0 ' + (Math.floor(o.ar * h * 100) / 100 - .05).toFixed(2) + 'px'; });
    });
    list.classList.add('laid');
  }
  function layoutAll() { lists.forEach(layout); }
  layoutAll();
  if ('ResizeObserver' in window) { var lw = 0; new ResizeObserver(function () { var w = d.body.clientWidth; if (w !== lw) { lw = w; layoutAll(); } }).observe(d.body); }
  else window.addEventListener('resize', layoutAll);

  /* ---------------------------------------------------------------- nav: tone, show and hide, menu */
  var nav = $('#nav'), hero = $('#hero'), stage = $('.hero-stage'), viewbar = $('#viewbar');
  var tones = $$('main > section, #catalogue > section, .foot').map(function (el) {
    var m = /tone-(\w+)/.exec(el.className); return { el: el, tone: m ? m[1] : 'sky' };
  });
  var colls = $$('#catalogue > section'), jumps = $$('.jump a');
  var lastY = window.pageYOffset, heroP = 0, ticking = false;
  function currentColl() {
    var line = (nav.classList.contains('is-hidden') ? 0 : nav.offsetHeight) + (viewbar ? viewbar.offsetHeight : 0) + 8, cur = null;
    colls.forEach(function (s) { var r = s.getBoundingClientRect(); if (r.top <= line && r.bottom > line) cur = s; });
    return cur;
  }
  function onScroll() {
    ticking = false;
    var y = window.pageYOffset, vh = window.innerHeight, heroEnd = hero.offsetHeight - vh;
    heroP = root.classList.contains('dive') ? clamp(y / Math.max(1, heroEnd), 0, 1) : 0;
    if (stage) stage.style.setProperty('--p', heroP.toFixed(4));
    if (window.SenoraSky && SenoraSky.ok) SenoraSky.setDive(heroP);
    var inHero = y < hero.offsetHeight - nav.offsetHeight / 2;
    var tone = 'sky';
    if (inHero) tone = heroP > .8 ? 'forest' : 'sky';
    else for (var i = 0; i < tones.length; i++) { var r = tones[i].el.getBoundingClientRect(); if (r.top <= nav.offsetHeight / 2 && r.bottom > nav.offsetHeight / 2) { tone = tones[i].tone; break; } }
    nav.setAttribute('data-tone', tone);
    nav.classList.toggle('is-solid', !inHero);
    var down = y > lastY + 4, up = y < lastY - 4;
    if (!nav.classList.contains('menu-open')) {
      if (down && !inHero) nav.classList.add('is-hidden'); else if (up || inHero) nav.classList.remove('is-hidden');
    }
    root.classList.toggle('nav-shown', !nav.classList.contains('is-hidden'));
    lastY = y;
    var cur = currentColl();
    if (viewbar) viewbar.setAttribute('data-tone', cur ? /tone-(\w+)/.exec(cur.className)[1] : 'forest');
    if (viewbar) viewbar.classList.toggle('is-stuck', viewbar.parentNode.getBoundingClientRect().top <= 0);
    jumps.forEach(function (a) { a.setAttribute('aria-current', String(!!cur && a.getAttribute('href') === '#' + cur.id)); });
  }
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  window.addEventListener('resize', onScroll);
  var menuBtn = $('.menu-btn');
  function menu(open) { nav.classList.toggle('menu-open', open); menuBtn.setAttribute('aria-expanded', String(open)); }
  if (menuBtn) {
    menuBtn.addEventListener('click', function () { menu(!nav.classList.contains('menu-open')); });
    $$('.nav-links a').forEach(function (a) { a.addEventListener('click', function () { menu(false); }); });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape') menu(false); });
  }

  /* ---------------------------------------------------------------- hero: the cloud sea */
  (function () {
    if (!stage || !window.SenoraSky) return;
    var q = new URLSearchParams(location.search), capture = q.get('capture');
    var ok = SenoraSky.start(stage, capture ? { still: true, keep: true, time: 52, width: 1600, height: 1000 } : { still: reduce, time: 52 });
    if (!ok) return;
    hero.classList.add('gl');
    if (capture || reduce) return;
    root.classList.add('dive');
    stage.addEventListener('pointermove', function (e) {
      var r = stage.getBoundingClientRect(); SenoraSky.setPointer((e.clientX - r.left) / r.width, 1 - (e.clientY - r.top) / r.height, true);
    });
    stage.addEventListener('pointerleave', function () { SenoraSky.setPointer(.5, .5, false); });
  })();
  onScroll();

  /* ---------------------------------------------------------------- the one reveal */
  (function () {
    var els = $$('.rv');
    if (reduce || !('IntersectionObserver' in window)) { els.forEach(function (el) { el.classList.add('in'); }); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: .06 });
    els.forEach(function (el) { io.observe(el); });
  })();

  /* ---------------------------------------------------------------- doors: clear the mist, and each season's weather */
  var KIND = {
    spores: { n: 46, make: function (w, h) { return { x: Math.random() * w, y: Math.random() * h, r: .8 + Math.random() * 1.6, v: -(8 + Math.random() * 16), ph: Math.random() * 6.28, sw: 8 + Math.random() * 18 }; }, rgb: '246,228,168' },
    bubbles: { n: 20, make: function (w, h) { return { x: Math.random() * w, y: Math.random() * h, r: 4 + Math.random() * 11, v: -(14 + Math.random() * 22), ph: Math.random() * 6.28, sw: 6 + Math.random() * 12 }; }, rgb: '255,255,255' },
    snow: { n: 70, make: function (w, h) { return { x: Math.random() * w, y: Math.random() * h, r: .8 + Math.random() * 2, v: 18 + Math.random() * 30, ph: Math.random() * 6.28, sw: 10 + Math.random() * 20 }; }, rgb: '255,255,255' },
    embers: { n: 40, make: function (w, h) { return { x: Math.random() * w, y: Math.random() * h, r: .8 + Math.random() * 1.5, v: -(20 + Math.random() * 34), ph: Math.random() * 6.28, sw: 6 + Math.random() * 14 }; }, rgb: '244,196,96' }
  };
  function Weather(canvas) {
    var kind = KIND[canvas.getAttribute('data-wx')] || KIND.spores, ctx = canvas.getContext('2d'), w = 0, h = 0, ps = [], raf = 0, last = 0, until = 0, name = canvas.getAttribute('data-wx');
    function size() {
      var r = canvas.getBoundingClientRect(), dpr = Math.min(window.devicePixelRatio || 1, 2);
      w = r.width; h = r.height; canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr); ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ps = []; for (var i = 0; i < kind.n; i++) ps.push(kind.make(w, h));
    }
    function frame(now) {
      raf = 0; var dt = Math.min(.05, (now - last) / 1000 || 0); last = now;
      ctx.clearRect(0, 0, w, h);
      for (var i = 0; i < ps.length; i++) {
        var p = ps[i]; p.y += p.v * dt; p.ph += dt * .9; var x = p.x + Math.sin(p.ph) * p.sw;
        if (p.y < -20) { p.y = h + 20; p.x = Math.random() * w; } else if (p.y > h + 20) { p.y = -20; p.x = Math.random() * w; }
        var a = .35 + .5 * (.5 + .5 * Math.sin(p.ph * 1.7 + i));
        if (name === 'bubbles') {
          ctx.beginPath(); ctx.arc(x, p.y, p.r, 0, 6.2832); ctx.strokeStyle = 'rgba(' + kind.rgb + ',' + (a * .8).toFixed(3) + ')'; ctx.lineWidth = 1; ctx.stroke();
          ctx.beginPath(); ctx.arc(x - p.r * .35, p.y - p.r * .35, p.r * .22, 0, 6.2832); ctx.fillStyle = 'rgba(' + kind.rgb + ',' + (a * .7).toFixed(3) + ')'; ctx.fill();
        } else {
          ctx.beginPath(); ctx.arc(x, p.y, p.r, 0, 6.2832); ctx.fillStyle = 'rgba(' + kind.rgb + ',' + a.toFixed(3) + ')'; ctx.fill();
        }
      }
      if (now < until) raf = requestAnimationFrame(frame);
    }
    return {
      play: function () { if (reduce) return; if (!w) size(); until = Infinity; if (!raf) { last = performance.now(); raf = requestAnimationFrame(frame); } },
      stop: function () { until = performance.now() + 900; },
      resize: function () { if (w) size(); }
    };
  }
  $$('.door').forEach(function (door) {
    var cv = $('.door-wx', door), wx = cv ? Weather(cv) : null, tx = 0, ty = 0, cx = 0, cy = 0, raf = 0, inside = false;
    function follow() {
      raf = 0; cx += (tx - cx) * .16; cy += (ty - cy) * .16;
      door.style.setProperty('--mx', cx.toFixed(1) + 'px'); door.style.setProperty('--my', cy.toFixed(1) + 'px');
      if (inside && (Math.abs(tx - cx) > .3 || Math.abs(ty - cy) > .3)) raf = requestAnimationFrame(follow);
    }
    door.addEventListener('pointerenter', function (e) {
      if (e.pointerType === 'touch') return;
      var r = door.getBoundingClientRect(); cx = tx = e.clientX - r.left; cy = ty = e.clientY - r.top; inside = true; follow(); if (wx) wx.play();
    });
    door.addEventListener('pointermove', function (e) {
      if (e.pointerType === 'touch') return;
      var r = door.getBoundingClientRect(); tx = e.clientX - r.left; ty = e.clientY - r.top; if (!raf) raf = requestAnimationFrame(follow);
    });
    door.addEventListener('pointerleave', function () { inside = false; if (wx && !door.classList.contains('is-near')) wx.stop(); });
    door.addEventListener('focus', function () { if (wx) wx.play(); });
    door.addEventListener('blur', function () { if (wx) wx.stop(); });
    window.addEventListener('resize', function () { if (wx) wx.resize(); });
    door._wx = wx;
  });
  if (hoverless && 'IntersectionObserver' in window) {
    var dio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        var on = en.intersectionRatio > .7; en.target.classList.toggle('is-near', on);
        if (en.target._wx) { if (on) en.target._wx.play(); else en.target._wx.stop(); }
      });
    }, { threshold: [0, .7, 1] });
    $$('.door').forEach(function (el) { dio.observe(el); });
  }

  /* ---------------------------------------------------------------- the piece view */
  var qv = $('#qv'), qpic = $('#qv-pic'), cur = null, fromEl = null;
  var NOTE = {
    food: ['This is soap, not food.', '这是香皂，不是食物，不可食用。'],
    figure: ['There is a small figure inside. Not for young children.', '里面有小摆件，请勿让幼儿使用。'],
    candle: ['It only looks like a candle. There is no wick and nothing to light.', '只是长得像蜡烛，没有烛芯，不能点燃。'],
    nopic: ['The picture is still to come.', '图片稍后更新。']
  };
  function fill(it) {
    cur = it;
    var ar = it.w ? it.w / it.h : 1.2;
    qv.className = 'qv tone-' + it.tone + (ar >= 1.75 ? ' qv--wide' : ar < 1.25 ? ' qv--tall' : '');
    qpic.style.setProperty('--qar', ar.toFixed(3));
    qpic.innerHTML = it.src
      ? '<img src="' + it.src + '" width="' + it.w + '" height="' + it.h + '" alt="">'
      : '<span class="plate-img plate-glyph" aria-hidden="true"><b lang="zh-Hans">' + esc(it.glyph) + '</b></span>';
    $('#qv-coll').innerHTML = T(it.cen, it.czh);
    $('#qv-name').innerHTML = T(it.en, it.zh);
    $('#qv-alt').innerHTML = T(it.zh, it.en);
    var per = it.per ? ' <span class="per">' + T(it.per[0], it.per[1]) + '</span>' : '';
    $('#qv-price').innerHTML = '<span class="big">' + money(it.cny) + '</span>' + per + '<span class="other">' + moneyOther(it.cny) + '</span>';
    $('#qv-line').innerHTML = T(it.den, it.dzh);
    $('#qv-facts').innerHTML =
      '<div><dt>' + T('Kind', '品类') + '</dt><dd>' + T(it.ken, it.kzh) + '</dd></div>' +
      '<div><dt>' + T('On shelf', '在架时间') + '</dt><dd>' + T(it.wen, it.wzh) + '</dd></div>';
    var notes = (it.f || []).filter(function (f) { return NOTE[f]; }).map(function (f) { return '<li>' + T(NOTE[f][0], NOTE[f][1]) + '</li>'; });
    if ((it.f || []).indexOf('free299') >= 0) notes.push('<li><span class="t" lang="en">Free when you spend ' + money(299) + '.</span><span class="t" lang="zh-Hans">消费满' + money(299) + '即送。</span></li>');
    $('#qv-notes').innerHTML = notes.join('');
    $('#qv-count').textContent = (it.i + 1) + ' / ' + ITEMS.length;
    try { history.replaceState(null, '', '#p-' + it.k); } catch (e) { }
  }
  function openPiece(k, el) {
    var it = BY[k]; if (!it || !qv) return;
    fromEl = el || null;
    var img = el ? $('.plate-img', el) : null;
    function show() { fill(it); if (!qv.open) qv.showModal(); }
    if (d.startViewTransition && img && !reduce && !qv.open) {
      img.style.viewTransitionName = 'qv-pic';
      var vt = d.startViewTransition(function () { img.style.viewTransitionName = ''; show(); qpic.style.viewTransitionName = 'qv-pic'; });
      vt.finished.then(function () { qpic.style.viewTransitionName = ''; }, function () { qpic.style.viewTransitionName = ''; });
    } else show();
  }
  function step(n) {
    if (!cur) return; var it = ITEMS[(cur.i + n + ITEMS.length) % ITEMS.length];
    fill(it); qpic.classList.remove('swap'); void qpic.offsetWidth; qpic.classList.add('swap');
  }
  function closePiece() { if (qv.open) qv.close(); }
  if (qv) {
    d.addEventListener('click', function (e) {
      var b = e.target.closest('[data-p]'); if (b) { e.preventDefault(); openPiece(b.getAttribute('data-p'), b); }
    });
    $('#qv-prev').addEventListener('click', function () { step(-1); });
    $('#qv-next').addEventListener('click', function () { step(1); });
    $('#qv-close').addEventListener('click', closePiece);
    qv.addEventListener('click', function (e) { if (e.target === qv) closePiece(); });
    qv.addEventListener('keydown', function (e) { if (e.key === 'ArrowLeft') step(-1); else if (e.key === 'ArrowRight') step(1); });
    qv.addEventListener('close', function () {
      try { history.replaceState(null, '', location.pathname + location.search); } catch (e) { }
      if (fromEl && fromEl.focus) fromEl.focus({ preventScroll: true });
    });
    var m = /^#p-([\w-]+)$/.exec(location.hash);
    if (m && BY[m[1]]) { var b0 = $('[data-p="' + m[1] + '"]'); if (b0) b0.scrollIntoView({ block: 'center' }); openPiece(m[1], null); }
  }

  /* ---------------------------------------------------------------- kiosk: numbered spots */
  (function () {
    var say = $('#spot-say'), spots = $$('.spot'), list = $$('.spot-list li'); if (!say) return;
    function pick(i) {
      spots.forEach(function (s, j) { s.setAttribute('aria-pressed', String(i === j)); });
      list.forEach(function (li, j) { li.classList.toggle('is-on', i === j); });
      say.innerHTML = i < 0 ? '' : list[i] ? $('.spot-text', list[i]).innerHTML : '';
    }
    spots.forEach(function (s, i) {
      s.addEventListener('click', function () { pick(i); });
      s.addEventListener('pointerenter', function (e) { if (e.pointerType !== 'touch') pick(i); });
    });
  })();
})();
