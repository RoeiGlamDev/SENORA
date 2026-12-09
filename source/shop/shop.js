/* SENORA shop: behaviour. No libraries. The only requests are for this site's own pages and pictures.
   - language and currency
   - the journey on the home page: one scene at a time, clouds roll in between scenes as you scroll
   - cloud carousels: a few pieces per collection take turns on the podium
   - pages change behind a veil of cloud (no white flash, the clouds never stop)
   - cart (kept on this device), order by WhatsApp or WeChat, chat bubbles */
(function () {
  'use strict';
  var D = document, H = D.documentElement, W = window;
  var S = W.SENORA || { fx: 6.65, site: {}, items: {} };
  var C = W.Clouds || null;
  var Q = new URLSearchParams(location.search);
  var reduce = !!(W.matchMedia && W.matchMedia('(prefers-reduced-motion: reduce)').matches);
  var frozen = Q.has('still');
  var main = D.getElementById('main');
  var $ = function (s, r) { return (r || D).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || D).querySelectorAll(s)); };
  var clamp = function (v, a, b) { return v < a ? a : v > b ? b : v; };
  var ease = function (t) { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };
  var store = {
    get: function (k) { try { return W.localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { W.localStorage.setItem(k, v); } catch (e) {} }
  };
  var IC = {
    plus: '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>',
    minus: '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/></svg>'
  };

  /* ------------------------------------------------------------ words and money */
  function T(en, zh) { return '<span class="t" lang="en">' + en + '</span><span class="t" lang="zh-Hans">' + zh + '</span>'; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function commas(s) { return s.replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
  function usd(c) { return '$' + commas((c / S.fx).toFixed(2)); }
  function rmb(c) { return '¥' + (Math.abs(c - Math.round(c)) < .005 ? commas(String(Math.round(c))) : commas(c.toFixed(2))); }
  function money(c) { return '<span class="m" data-c="usd">' + usd(c) + '</span><span class="m" data-c="cny">' + rmb(c) + '</span>'; }
  function lang() { return H.getAttribute('data-lang') === 'zh' ? 'zh' : 'en'; }

  var curPicked = !!store.get('senora-cur') || Q.has('cur');
  function paintPrefs() {
    var l = lang(), c = H.getAttribute('data-cur');
    $$('[data-set-lang]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-set-lang') === l)); });
    $$('[data-set-cur]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-set-cur') === c)); });
    var t = main.getAttribute(l === 'zh' ? 'data-title-zh' : 'data-title-en'); if (t) D.title = t;
  }
  function flash() { H.classList.remove('switched'); void H.offsetWidth; H.classList.add('switched'); }
  function setLang(l) {
    H.setAttribute('data-lang', l); H.lang = l === 'zh' ? 'zh-Hans' : 'en'; store.set('senora-lang', l);
    if (!curPicked) H.setAttribute('data-cur', l === 'zh' ? 'cny' : 'usd');
    paintPrefs(); flash();
  }
  function setCur(c) { curPicked = true; H.setAttribute('data-cur', c); store.set('senora-cur', c); paintPrefs(); flash(); }

  /* ------------------------------------------------------------ clouds */
  var mistOK = false, soft = 0, navVeil = 0;
  (function () {
    if (!C) return;
    var o = { still: reduce || frozen, keep: Q.has('keep') };
    if (Q.get('t')) o.time = parseFloat(Q.get('t'));
    mistOK = !!C.init(D.getElementById('mist'), o);
    if (mistOK) H.classList.add('gl');
  })();
  function coverNow() { return mistOK ? C.now : soft; }

  /* small things drifting in each scene: spores, bubbles, snow, embers */
  var wx = { c: null, g: null, kind: '', parts: [], w: 0, h: 0, k: 1, shown: -1 };
  var WX = {
    spores: { n: 34, r: [1, 2.6], vy: [-16, -5], vx: 6, col: '255,248,206' },
    bubbles: { n: 18, r: [4, 13], vy: [-34, -14], vx: 8, col: '255,255,255' },
    snow: { n: 70, r: [1.2, 3.4], vy: [22, 62], vx: 14, col: '255,255,255' },
    embers: { n: 30, r: [1, 2.4], vy: [-40, -16], vx: 10, col: '255,196,104' }
  };
  function wxSize() {
    if (!wx.c) return;
    wx.k = Math.min(W.devicePixelRatio || 1, 1.5); wx.w = W.innerWidth; wx.h = W.innerHeight;
    wx.c.width = Math.round(wx.w * wx.k); wx.c.height = Math.round(wx.h * wx.k);
  }
  function wxSet(kind) {
    if (reduce || frozen) return;
    if (!wx.c) {
      wx.c = D.createElement('canvas'); wx.c.id = 'wx'; wx.c.setAttribute('aria-hidden', 'true');
      var m = D.getElementById('mist'); m.parentNode.insertBefore(wx.c, m.nextSibling);
      wx.g = wx.c.getContext('2d'); if (!wx.g) { wx.c = null; return; }
      wxSize();
    }
    if (kind === wx.kind) return;
    wx.kind = kind; wx.parts = [];
    var d = WX[kind]; if (!d) return;
    var n = Math.round(d.n * clamp(wx.w / 1200, .45, 1.2));
    for (var i = 0; i < n; i++) {
      wx.parts.push({ x: Math.random() * wx.w, y: Math.random() * wx.h, r: d.r[0] + Math.random() * (d.r[1] - d.r[0]),
        vy: d.vy[0] + Math.random() * (d.vy[1] - d.vy[0]), ph: Math.random() * 6.28, sp: .4 + Math.random() * .9, a: .35 + Math.random() * .6 });
    }
  }
  function wxDraw(dt, cv, now) {
    if (!wx.c) return;
    var op = wx.parts.length ? clamp(1 - cv * 3, 0, 1) : 0, r2 = Math.round(op * 50) / 50;
    if (r2 !== wx.shown) { wx.shown = r2; wx.c.style.opacity = String(r2); }
    var g = wx.g, d = WX[wx.kind]; g.setTransform(wx.k, 0, 0, wx.k, 0, 0); g.clearRect(0, 0, wx.w, wx.h);
    if (!d || op <= 0) return;
    var t = now / 1000;
    for (var i = 0; i < wx.parts.length; i++) {
      var p = wx.parts[i];
      p.y += p.vy * dt; p.x += Math.sin(t * p.sp + p.ph) * d.vx * dt;
      if (p.y < -20) { p.y = wx.h + 20; p.x = Math.random() * wx.w; } else if (p.y > wx.h + 20) { p.y = -20; p.x = Math.random() * wx.w; }
      if (p.x < -20) p.x = wx.w + 20; else if (p.x > wx.w + 20) p.x = -20;
      var a = p.a * (wx.kind === 'embers' || wx.kind === 'spores' ? .6 + .4 * Math.sin(t * 2.2 * p.sp + p.ph) : 1);
      if (wx.kind === 'bubbles') {
        g.beginPath(); g.arc(p.x, p.y, p.r, 0, 6.2832); g.fillStyle = 'rgba(' + d.col + ',' + (a * .12) + ')'; g.fill();
        g.lineWidth = 1; g.strokeStyle = 'rgba(' + d.col + ',' + (a * .75) + ')'; g.stroke();
        g.beginPath(); g.arc(p.x - p.r * .32, p.y - p.r * .34, p.r * .22, 0, 6.2832); g.fillStyle = 'rgba(' + d.col + ',' + (a * .8) + ')'; g.fill();
      } else {
        g.beginPath(); g.arc(p.x, p.y, p.r * 3, 0, 6.2832); g.fillStyle = 'rgba(' + d.col + ',' + (a * .14) + ')'; g.fill();
        g.beginPath(); g.arc(p.x, p.y, p.r, 0, 6.2832); g.fillStyle = 'rgba(' + d.col + ',' + a + ')'; g.fill();
      }
    }
  }

  /* ------------------------------------------------------------ cloud carousels */
  var ORDER = { 2: [0, 2], 3: [0, 2, 3], 4: [0, 1, 2, 3], 5: [0, 1, 2, 3, 4] };
  function puffAt(el, size) {
    if (!mistOK) return;
    var pods = $('.pods', el); if (!pods) return;
    var r = pods.getBoundingClientRect(), box = pods.parentNode.getBoundingClientRect();
    var k = parseFloat(getComputedStyle(el).getPropertyValue('--size')) || .4, ph = box.height * k;
    C.puff(r.left / W.innerWidth, 1 - (r.top - ph * .45) / W.innerHeight, size || clamp(ph * .8 / W.innerHeight, .16, .46));
  }
  function makeCarousel(el) {
    var pods = $$('.pod[data-i]', el), n = pods.length; if (n < 2) return null;
    var infos = $$('.si[data-i]', el), dots = $$('.dot', el), order = ORDER[n] || ORDER[5];
    var car = { i: 0, n: n, next: 0 };
    function paint() {
      pods.forEach(function (p, j) { p.setAttribute('data-slot', String(order[(j - car.i + n) % n])); p.tabIndex = -1; });
      infos.forEach(function (x, j) { x.classList.toggle('is-on', j === car.i); });
      dots.forEach(function (d, j) { if (j === car.i) d.setAttribute('aria-current', 'true'); else d.removeAttribute('aria-current'); });
    }
    car.go = function (i, user) {
      i = ((i % n) + n) % n; if (i === car.i) return;
      car.i = i; paint(); car.next = performance.now() + (user ? 9500 : 5600);
      puffAt(el);
    };
    car.step = function (d, user) { car.go(car.i + d, user); };
    paint();
    return car;
  }

  /* ------------------------------------------------------------ the journey (home) */
  var scenes = [], shown = null, vh = 0, heroFlag = null, hoverUI = false, cartOpen = false;
  var EDGE = .2;
  var MOOD = { hero: [1, .2], coll: [1.2, .07], lulu: [1.1, .03], kiosk: [1, .08], page: [.7, -.08] };
  function initScenes() {
    if (shown) shown.el.classList.remove('is-on');
    shown = null; heroFlag = null;
    scenes = $$('.scene', main).map(function (el, i) {
      var kind = el.classList.contains('scene--hero') ? 'hero' : el.classList.contains('scene--kiosk') ? 'kiosk' : el.classList.contains('scene--lulu') ? 'lulu' : 'coll';
      return { el: el, i: i, kind: kind, hero: kind === 'hero', wx: el.getAttribute('data-wx') || '', car: makeCarousel(el), v: {}, p: 0, off: null, top: 0, h: 1 };
    });
    D.body.classList.toggle('is-home', scenes.length > 0);
    if (!scenes.length) { D.body.classList.remove('at-hero'); wxSet(''); if (mistOK) C.setMood(MOOD.page[0], MOOD.page[1]); }
  }
  function measure() {
    vh = W.innerHeight;
    scenes.forEach(function (s) { s.top = s.el.offsetTop; s.h = Math.max(1, s.el.offsetHeight); });
  }
  function sceneAt(y) {
    var mid = y + vh / 2, pick = scenes[0];
    for (var i = 1; i < scenes.length; i++) if (scenes[i].top <= mid) pick = scenes[i];
    return pick;
  }
  function progress(s, y) { return s.i === 0 ? clamp(y / Math.max(1, s.h - vh / 2), 0, 1) : clamp((y + vh / 2 - s.top) / s.h, 0, 1); }
  function sceneCover(s) {
    var a = s.i === 0 ? 0 : 1 - s.p / EDGE, b = s.i === scenes.length - 1 ? 0 : 1 - (1 - s.p) / (s.hero ? .3 : EDGE);
    return clamp(Math.max(a, b), 0, 1);
  }
  function swap(to, now) {
    if (shown) shown.el.classList.remove('is-on');
    shown = to; to.v = {}; to.off = null; to.el.classList.add('is-on');
    wxSet(to.wx);
    if (mistOK) C.setMood(MOOD[to.kind][0], MOOD[to.kind][1]);
    if (to.car) to.car.next = now + 4200;
  }
  function setV(s, k, v) { if (s.v[k] !== v) { s.v[k] = v; s.el.style.setProperty(k, v); } }
  function paint(s, cv, now) {
    var p = s.p, uio = clamp(1 - cv * 2.4, 0, 1);
    setV(s, '--p', p.toFixed(4)); setV(s, '--cover', cv.toFixed(3));
    if (s.hero) { uio = Math.min(uio, 1 - ease((p - .04) / .22)); setV(s, '--lift', ease(p / .5).toFixed(4)); }
    setV(s, '--uio', uio.toFixed(3));
    var off = uio < .02; if (off !== s.off) { s.off = off; s.el.classList.toggle('ui-off', off); }
    var at = s.hero && p < .16; if (at !== heroFlag) { heroFlag = at; D.body.classList.toggle('at-hero', at); }
    if (s.car && !reduce && !frozen && cv < .1 && !hoverUI && !cartOpen && now > s.car.next) s.car.step(1, false);
  }

  var raf = 0, prevT = 0, lastWhite = '';
  function kick() { if (!raf) raf = requestAnimationFrame(frame); }
  function frame(now) {
    raf = 0;
    var dt = Math.min(.1, prevT ? (now - prevT) / 1000 : .016); prevT = now;
    var y = W.pageYOffset || 0, target = 0, s = shown;
    if (scenes.length) {
      var want = sceneAt(y);
      if (want !== s) {
        if (!s || coverNow() > .8) { swap(want, now); s = want; } else target = 1;
      }
      if (want === s) { s.p = progress(s, y); target = sceneCover(s); }
    }
    target = Math.max(target, navVeil);
    if (mistOK) { C.setCover(target); C.setShift(y / Math.max(1, vh)); }
    soft += (target - soft) * (1 - Math.exp(-dt * 8));
    if (!mistOK) { var w = clamp((soft - .42) / .42, 0, 1).toFixed(3); if (w !== lastWhite) { lastWhite = w; H.style.setProperty('--white', w); } }
    var cv = coverNow();
    if (s) paint(s, cv, now);
    wxDraw(dt, cv, now);
    if ((scenes.length || Math.abs(target - soft) > .004 || Math.abs(target - cv) > .004) && !D.hidden) kick(); else prevT = 0;
  }

  /* ------------------------------------------------------------ the kiosk's numbered spots */
  function initSpots() {
    var spots = $$('.spot', main), say = $('#spot-say', main); if (!spots.length || !say) return;
    var texts = $$('.spot-list .spot-text', main);
    function pick(i) {
      spots.forEach(function (b, j) { b.setAttribute('aria-pressed', String(j === i)); });
      say.innerHTML = texts[i] ? texts[i].innerHTML : '';
    }
    spots.forEach(function (b, i) {
      b.addEventListener('click', function () { pick(i); });
      b.addEventListener('mouseenter', function () { pick(i); });
    });
    pick(0);
  }

  /* ------------------------------------------------------------ cart */
  var cart = {};
  try { cart = JSON.parse(store.get('senora-cart') || '{}') || {}; } catch (e) { cart = {}; }
  Object.keys(cart).forEach(function (k) { var q = parseInt(cart[k], 10); if (!S.items[k] || !(q > 0)) delete cart[k]; else cart[k] = Math.min(99, q); });
  function saveCart() { store.set('senora-cart', JSON.stringify(cart)); }
  function cartCount() { return Object.keys(cart).reduce(function (n, k) { return n + cart[k]; }, 0); }
  function cartTotal() { return Object.keys(cart).reduce(function (n, k) { return n + cart[k] * S.items[k].cny; }, 0); }
  function paintCart() {
    var n = cartCount(), badge = D.getElementById('bag-n'), box = D.getElementById('cart-items'), tot = D.getElementById('cart-total');
    if (badge) { badge.textContent = String(n); badge.hidden = n === 0; }
    if (!box) return;
    var keys = Object.keys(cart);
    box.innerHTML = keys.length ? keys.map(function (k) {
      var it = S.items[k], pic = it.img ? '<img src="' + esc(it.img) + '" alt="">' : '<b lang="zh-Hans">' + esc(it.glyph || '') + '</b>';
      return '<div class="ci" data-k="' + k + '"><a class="ci-pic" href="p-' + k + '.html" tabindex="-1" aria-hidden="true">' + pic + '</a>' +
        '<div><p class="ci-name"><a href="p-' + k + '.html">' + T(esc(it.en), esc(it.zh)) + '</a></p>' +
        '<p class="ci-price">' + money(it.cny) + (it.per ? ' <span class="per">' + T(esc(it.per[0]), esc(it.per[1])) + '</span>' : '') + '</p>' +
        '<button type="button" class="ci-x" data-rm="' + k + '">' + T('Remove', '移除') + '</button></div>' +
        '<div class="qty"><button type="button" class="ibtn" data-cq="-1">' + IC.minus + '<span class="vh">' + T('Fewer', '减少') + '</span></button><output>' + cart[k] +
        '</output><button type="button" class="ibtn" data-cq="1">' + IC.plus + '<span class="vh">' + T('More', '增加') + '</span></button></div></div>';
    }).join('') : '<p class="cart-empty">' + T('Your cart is empty.', '购物车还是空的。') + '</p>';
    if (tot) tot.innerHTML = money(cartTotal());
    $$('[data-order]').forEach(function (b) { b.disabled = !keys.length; });
    var msg = D.getElementById('cart-msg'); if (msg) msg.innerHTML = '';
  }
  var toastT = 0;
  function toast(html) {
    var t = D.getElementById('toast');
    if (!t) { t = D.createElement('div'); t.id = 'toast'; t.className = 'toast'; t.setAttribute('role', 'status'); D.body.appendChild(t); }
    t.innerHTML = html; t.classList.remove('is-on'); void t.offsetWidth; t.classList.add('is-on');
    clearTimeout(toastT); toastT = setTimeout(function () { t.classList.remove('is-on'); }, 3200);
  }
  function addToCart(k, q) {
    if (!S.items[k]) return;
    cart[k] = Math.min(99, (cart[k] || 0) + (q || 1)); saveCart(); paintCart();
    var bag = $('.bagbtn');
    if (bag) {
      bag.classList.remove('bump'); void bag.offsetWidth; bag.classList.add('bump');
      if (mistOK && !reduce) { var r = bag.getBoundingClientRect(); C.puff((r.left + r.width / 2) / W.innerWidth, 1 - (r.top + r.height / 2) / W.innerHeight, .11); }
    }
  }
  var lastFocus = null;
  function openCart() {
    var d = D.getElementById('cart'), sc = D.getElementById('scrim'); if (!d) return;
    lastFocus = D.activeElement; closePops(); sc.hidden = false; d.hidden = false; cartOpen = true;
    var x = $('[data-close-cart]', d); if (x) x.focus();
  }
  function closeCart() {
    var d = D.getElementById('cart'), sc = D.getElementById('scrim'); if (!d || d.hidden) return;
    d.hidden = true; sc.hidden = true; cartOpen = false;
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }
  function orderText() {
    var zh = lang() === 'zh', out = [zh ? '你好 SENORA，我想订购：' : 'Hello SENORA, I would like to order:'];
    Object.keys(cart).forEach(function (k) {
      var it = S.items[k];
      out.push(cart[k] + ' × ' + (zh ? it.zh : it.en) + '  ' + rmb(it.cny) + (it.per ? (zh ? ' / 100克' : ' / 100 g') : ''));
    });
    out.push((zh ? '合计：' : 'Total: ') + rmb(cartTotal()) + ' (' + usd(cartTotal()) + ')');
    return out.join('\n');
  }
  function copyText(text) {
    function old() {
      try {
        var ta = D.createElement('textarea'); ta.value = text; ta.setAttribute('readonly', ''); ta.style.cssText = 'position:fixed;left:-99px;top:0;opacity:0';
        D.body.appendChild(ta); ta.select(); var ok = D.execCommand('copy'); D.body.removeChild(ta); return !!ok;
      } catch (e) { return false; }
    }
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(text).then(function () { return true; }, function () { return old(); });
    return Promise.resolve(old());
  }
  var waNum = String(S.site.whatsapp || '').replace(/\D/g, ''), wxId = String(S.site.wechat_id || ''), wxQr = String(S.site.wechat_qr || '');
  function order(how) {
    var msg = D.getElementById('cart-msg'), text = orderText();
    if (!Object.keys(cart).length) return;
    if (how === 'wa' && waNum) {
      W.open('https://wa.me/' + waNum + '?text=' + encodeURIComponent(text), '_blank', 'noopener');
      msg.innerHTML = T('WhatsApp is opening with your order filled in.', '正在打开 WhatsApp，订单内容已填好。');
      return;
    }
    copyText(text).then(function (ok) {
      var did = ok ? T('Your order is copied. ', '订单内容已复制。') : '';
      if (how === 'wa') msg.innerHTML = did + T('Our WhatsApp number is coming soon.', '我们的 WhatsApp 号码即将公布。');
      else if (wxId) msg.innerHTML = did + T('Add us on WeChat (' + esc(wxId) + ') and paste it there.', '加我们的微信（' + esc(wxId) + '），粘贴发送即可。');
      else msg.innerHTML = did + T('Our WeChat is coming soon.', '我们的微信即将公布。');
    });
  }

  /* ------------------------------------------------------------ chat bubbles */
  function paintBubbles() {
    var a = $('[data-wa-text]'), link = $('[data-wa-link]'), b = $('[data-wx-text]'), qr = $('[data-wx-qr]'), cp = $('[data-wx-copy]');
    if (a) a.innerHTML = waNum ? T('Chat with us on WhatsApp, in English or Chinese.', '在 WhatsApp 上找我们聊，中文英文都可以。') : T('Our WhatsApp number is coming soon.', '我们的 WhatsApp 号码即将公布。');
    if (link && waNum) { link.href = 'https://wa.me/' + waNum; link.hidden = false; }
    if (b) b.innerHTML = wxId ? T('Add us on WeChat: <b>' + esc(wxId) + '</b>', '加我们的微信：<b>' + esc(wxId) + '</b>') : T('Our WeChat is coming soon.', '我们的微信即将公布。');
    if (qr && wxQr) { qr.src = wxQr; qr.hidden = false; }
    if (cp && wxId) cp.hidden = false;
  }
  function closePops() {
    $$('.bub-pop').forEach(function (p) { p.hidden = true; });
    $$('.bub').forEach(function (b) { b.setAttribute('aria-expanded', 'false'); });
  }
  function closeMenu() {
    var nav = D.getElementById('nav'), mb = $('.menu-btn');
    if (nav) nav.classList.remove('menu-open'); if (mb) mb.setAttribute('aria-expanded', 'false');
  }

  /* ------------------------------------------------------------ pages change behind the clouds */
  var current = main.getAttribute('data-file') || 'index.html', pages = {}, navId = 0;
  function load(file) {
    if (!pages[file]) {
      pages[file] = fetch(file, { credentials: 'same-origin' }).then(function (r) { if (!r.ok) throw new Error(String(r.status)); return r.text(); })
        .then(function (t) { var doc = new DOMParser().parseFromString(t, 'text/html'); if (!doc.getElementById('main')) throw new Error('no main'); return doc; });
      pages[file].catch(function () { delete pages[file]; });
    }
    return pages[file];
  }
  function navH() { var n = D.getElementById('nav'); return n ? n.offsetHeight : 0; }
  function targetY(hash) {
    if (!hash || hash === 'top') return 0;
    var el = D.getElementById(hash); if (!el) return 0;
    for (var i = 0; i < scenes.length; i++) if (scenes[i].el === el) return i === 0 ? 0 : Math.round(scenes[i].top + scenes[i].h / 2 - vh / 2);
    return Math.max(0, Math.round(el.getBoundingClientRect().top + (W.pageYOffset || 0) - navH() - 8));
  }
  function remember() { try { var st = history.state || {}; history.replaceState({ file: st.file || current, hash: st.hash || '', y: W.pageYOffset || 0 }, ''); } catch (e) {} }
  function pushURL(file, hash) {
    var st = { file: file, hash: hash || '', y: 0 };
    try { history.pushState(st, '', file + (hash ? '#' + hash : '')); return; } catch (e) {}
    try { history.pushState(st, '', '#' + (file === 'index.html' ? (hash || 'top') : file.replace(/\.html$/, ''))); } catch (e2) {}
  }
  function initPage() {
    current = main.getAttribute('data-file') || 'index.html';
    paintPrefs(); initScenes(); measure(); initSpots();
    if (mistOK) C.sky($('canvas.sky', main));
    kick();
  }
  function navigate(file, hash, push, y) {
    closeMenu(); closePops(); closeCart();
    if (file === current) {
      if (push) { remember(); pushURL(file, hash); }
      W.scrollTo(0, y != null ? y : targetY(hash)); kick();
      return;
    }
    var id = ++navId, t0 = performance.now();
    if (push) remember();
    navVeil = 1; kick();
    load(file).then(function (doc) {
      setTimeout(function () {
        if (id !== navId) return;
        var m2 = doc.getElementById('main');
        main.innerHTML = m2.innerHTML;
        ['data-file', 'data-title-en', 'data-title-zh'].forEach(function (a) { main.setAttribute(a, m2.getAttribute(a) || ''); });
        if (push) pushURL(file, hash);
        initPage();
        W.scrollTo(0, y != null ? y : targetY(hash));
        main.setAttribute('tabindex', '-1'); try { main.focus({ preventScroll: true }); } catch (e) {}
        setTimeout(function () { if (id === navId) { navVeil = 0; kick(); } }, 120);
      }, Math.max(0, (reduce ? 0 : 380) - (performance.now() - t0)));
    }).catch(function () { location.href = file + (hash ? '#' + hash : ''); });
  }
  W.addEventListener('popstate', function (e) {
    var st = e.state, file, hash, h = location.hash.slice(1);
    if (st && st.file) { file = st.file; hash = st.hash; }
    else if (/^[pc]-[\w-]+$/.test(h)) { file = h + '.html'; hash = ''; }
    else { var m = /([\w-]+\.html)$/.exec(location.pathname); file = m ? m[1] : (/^[\w-]*$/.test(h) && D.getElementById(h) ? current : 'index.html'); hash = h; }
    navigate(file, hash, false, st && typeof st.y === 'number' ? st.y : null);
  });

  /* ------------------------------------------------------------ clicks, keys, touches */
  D.addEventListener('click', function (e) {
    var t = e.target, el;
    if ((el = t.closest('[data-set-lang]'))) { setLang(el.getAttribute('data-set-lang')); return; }
    if ((el = t.closest('[data-set-cur]'))) { setCur(el.getAttribute('data-set-cur')); return; }
    if ((el = t.closest('[data-open-cart]'))) { openCart(); return; }
    if (t.closest('[data-close-cart]') || t.id === 'scrim') { closeCart(); return; }
    if ((el = t.closest('.menu-btn'))) { var open = D.getElementById('nav').classList.toggle('menu-open'); el.setAttribute('aria-expanded', String(open)); return; }
    if ((el = t.closest('[data-step]'))) { if (shown && shown.car) shown.car.step(parseInt(el.getAttribute('data-step'), 10), true); return; }
    if ((el = t.closest('[data-go]'))) { if (shown && shown.car) shown.car.go(parseInt(el.getAttribute('data-go'), 10), true); return; }
    if ((el = t.closest('[data-q]'))) {
      var out = $('output', el.parentNode); out.textContent = String(clamp(parseInt(out.textContent, 10) + parseInt(el.getAttribute('data-q'), 10), 1, 20)); return;
    }
    if ((el = t.closest('[data-add]'))) {
      var qo = el.hasAttribute('data-with-qty') ? $('[data-qty] output', main) : null, q = qo ? parseInt(qo.textContent, 10) || 1 : 1, it = S.items[el.getAttribute('data-add')];
      addToCart(el.getAttribute('data-add'), q);
      if (it) toast(T('Added: ' + esc(it.en), '已加入：' + esc(it.zh)) + ' <button type="button" class="toast-go" data-open-cart>' + T('View cart', '查看购物车') + '</button>');
      return;
    }
    if ((el = t.closest('[data-buy]'))) {
      var k = el.getAttribute('data-buy'), qb = $('[data-qty] output', main);
      if (!cart[k]) addToCart(k, qb ? parseInt(qb.textContent, 10) || 1 : 1);
      openCart(); return;
    }
    if ((el = t.closest('[data-cq]'))) {
      var row = el.closest('.ci'), key = row && row.getAttribute('data-k'); if (!key) return;
      var nq = (cart[key] || 0) + parseInt(el.getAttribute('data-cq'), 10);
      if (nq < 1) delete cart[key]; else cart[key] = Math.min(99, nq);
      saveCart(); paintCart(); return;
    }
    if ((el = t.closest('[data-rm]'))) { delete cart[el.getAttribute('data-rm')]; saveCart(); paintCart(); return; }
    if ((el = t.closest('[data-order]'))) { order(el.getAttribute('data-order')); return; }
    if ((el = t.closest('.bub'))) {
      var pop = D.getElementById(el.getAttribute('data-pop')), was = pop && !pop.hidden; closePops();
      if (pop && !was) { pop.hidden = false; el.setAttribute('aria-expanded', 'true'); }
      return;
    }
    if ((el = t.closest('[data-wx-copy]'))) { copyText(wxId).then(function (ok) { if (ok) el.innerHTML = T('Copied', '已复制'); }); return; }
    if (!t.closest('.bubbles')) closePops();

    if (e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var a = t.closest('a[href]'); if (!a || a.target === '_blank') return;
    if (a.classList.contains('pod') && a.hasAttribute('data-i') && a.getAttribute('data-slot') !== '0') {
      e.preventDefault(); if (shown && shown.car) shown.car.go(parseInt(a.getAttribute('data-i'), 10), true); return;
    }
    var m = /^([\w-]+\.html)?(?:#([\w-]*))?$/.exec(a.getAttribute('href')); if (!m || (m[1] == null && m[2] == null)) return;
    e.preventDefault();
    navigate(m[1] || current, m[2] || '', true);
  });
  D.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { closeCart(); closePops(); closeMenu(); return; }
    if ((e.key === 'ArrowLeft' || e.key === 'ArrowRight') && shown && shown.car && !cartOpen && coverNow() < .3) {
      var ae = D.activeElement; if (ae && /^(INPUT|TEXTAREA|SELECT)$/.test(ae.tagName)) return;
      shown.car.step(e.key === 'ArrowRight' ? 1 : -1, true);
    }
    if (e.key === 'Tab' && cartOpen) {
      var f = $$('#cart button:not([disabled]), #cart a[href]').filter(function (x) { return x.offsetParent !== null; }); if (!f.length) return;
      if (e.shiftKey && D.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
      else if (!e.shiftKey && D.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
    }
  });
  var pre = 0;
  D.addEventListener('pointerover', function (e) {
    if (e.pointerType && e.pointerType !== 'mouse') return;
    hoverUI = !!e.target.closest('.panel, .pod');
    var a = e.target.closest('a[href]'); if (!a) return;
    var m = /^([\w-]+\.html)(#[\w-]*)?$/.exec(a.getAttribute('href')); if (!m || m[1] === current) return;
    clearTimeout(pre); pre = setTimeout(function () { load(m[1]).catch(function () {}); }, 90);
  });
  W.addEventListener('pointermove', function (e) {
    if (!mistOK || (e.pointerType && e.pointerType !== 'mouse')) return;
    C.setPointer(e.clientX / W.innerWidth, 1 - e.clientY / W.innerHeight, true);
  }, { passive: true });
  D.addEventListener('pointerleave', function () { if (mistOK) C.setPointer(.5, .5, false); hoverUI = false; });
  var tx0 = 0, ty0 = 0, tOn = false;
  W.addEventListener('touchstart', function (e) { tOn = e.touches.length === 1; if (tOn) { tx0 = e.touches[0].clientX; ty0 = e.touches[0].clientY; } }, { passive: true });
  W.addEventListener('touchend', function (e) {
    if (!tOn || !shown || !shown.car || cartOpen || coverNow() > .3) return; tOn = false;
    var c = e.changedTouches[0], dx = c.clientX - tx0, dy = c.clientY - ty0;
    if (Math.abs(dx) > 46 && Math.abs(dx) > Math.abs(dy) * 1.6) shown.car.step(dx < 0 ? 1 : -1, true);
  }, { passive: true });
  W.addEventListener('scroll', kick, { passive: true });
  W.addEventListener('resize', function () { measure(); wxSize(); kick(); });
  D.addEventListener('visibilitychange', function () { if (!D.hidden) kick(); });
  W.addEventListener('load', function () { measure(); kick(); });

  /* ------------------------------------------------------------ go */
  try { history.scrollRestoration = 'manual'; } catch (e) {}
  paintCart(); paintBubbles(); initPage();
  var h0 = location.hash.slice(1);
  if (/^[pc]-[\w-]+$/.test(h0) && current === 'index.html') navigate(h0 + '.html', '', false);
  else if (h0 && scenes.length) W.scrollTo(0, targetY(h0));
  if (mistOK && !reduce && !frozen && C.jump) { C.jump(1); navVeil = 1; setTimeout(function () { navVeil = 0; kick(); }, 260); }
})();
