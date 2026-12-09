/* SENORA shop: the clouds.
   One shader, two layers:
     sky  (behind the hero picture)   a dawn sky with two far banks of cloud
     mist (over every page, fixed)    drifting wisps, a low bank, a puff on demand, and a full white-out
                                       that rolls in whenever the page moves from one scene to the next.
   No libraries, no network. Without WebGL the page falls back to still pictures and a plain white veil. */
(function () {
  'use strict';
  var VERT = 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
  var FRAG = [
    'precision highp float;',
    'uniform vec2 uRes;uniform float uTime;uniform float uCover;uniform float uLayer;uniform vec2 uPtr;uniform float uPtrOn;',
    'uniform float uAmb;uniform float uLow;uniform float uPuff;uniform float uPuffS;uniform vec2 uPuffPos;uniform float uShift;',
    'float hash(vec2 p){p=fract(p*vec2(127.1,311.7));p+=dot(p,p+34.45);return fract(p.x*p.y);}',
    'float noise(vec2 p){vec2 i=floor(p),f=fract(p);vec2 u=f*f*(3.-2.*f);',
    ' return mix(mix(hash(i),hash(i+vec2(1.,0.)),u.x),mix(hash(i+vec2(0.,1.)),hash(i+vec2(1.,1.)),u.x),u.y);}',
    'float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*noise(p);p=mat2(1.6,1.2,-1.2,1.6)*p+7.3;a*=.5;}return s;}',
    /* one bank of cloud: x = how much cloud, y = how much light falls on it */
    'vec2 bank(vec2 q,float top,float scale,float drift,float seed,float soft,float amp){',
    ' vec2 p=vec2(q.x*scale+uTime*drift+seed,q.y*scale*1.55-seed+uShift*(uLayer<.5?.2:.8));',
    ' float w=fbm(p*.5+vec2(uTime*.005,0.));',
    ' vec2 pp=p+1.9*vec2(w,w*.55)+seed;',
    ' float big=fbm(p*.42+seed*1.3);',
    ' float n=fbm(pp);',
    ' float h=(top-q.y)*2.1+((n-.5)*1.7+(big-.5)*1.5)*amp;',
    ' float d=smoothstep(0.,soft,h);',
    ' float n2=fbm(pp+vec2(-.09,.13));',
    ' float rim=1.-smoothstep(0.,soft*2.6,h);',
    ' float lit=clamp(.46+(n-n2)*5.+rim*.46-smoothstep(.1,.9,top-q.y)*.16,0.,1.);',
    ' return vec2(d,lit);}',
    'void main(){',
    ' vec2 uv=gl_FragCoord.xy/uRes;float asp=uRes.x/uRes.y;vec2 q=vec2(uv.x*asp,uv.y);',
    ' vec3 lit=vec3(1.,.992,.972),shade=vec3(.74,.84,.9),deep=vec3(.58,.74,.84);',
    ' if(uLayer<.5){',
    '  vec3 zen=vec3(.52,.76,.9),mid=vec3(.76,.89,.95),hor=vec3(1.,.95,.86);',
    '  vec3 col=mix(hor,mid,smoothstep(.2,.6,uv.y));col=mix(col,zen,smoothstep(.55,1.05,uv.y));',
    '  vec2 sd=(uv-vec2(.56,.62))*vec2(asp*.8,1.4);',
    '  col=mix(col,vec3(1.,.98,.9),exp(-dot(sd,sd)*2.4)*.7);',
    '  float cir=fbm(vec2(q.x*1.2+uTime*.004,uv.y*6.5)+3.);',
    '  col=mix(col,vec3(1.),smoothstep(.52,.8,cir)*.34*smoothstep(.5,.95,uv.y));',
    '  vec2 b1=bank(q,.62+uCover*.4,2.3,.005,11.,.2,1.);',
    '  col=mix(col,mix(mix(deep,lit,b1.y),hor,.2),b1.x*.9);',
    '  vec2 b2=bank(q,.44+uCover*.55,1.45,.009,37.,.16,1.);',
    '  col=mix(col,mix(shade,lit,b2.y),b2.x);',
    '  gl_FragColor=vec4(col,1.);',
    ' }else{',
    '  vec2 b=bank(q,uLow+uCover*1.4,1.15,.016,71.,.24,.62);',
    '  float wisp=fbm(vec2(q.x*.9+uTime*.03,uv.y*2.6+uShift*1.5)+19.);',
    '  wisp=smoothstep(.5,.86,wisp)*.4*smoothstep(1.,.25,uv.y)*uAmb;',
    '  float wisp2=fbm(vec2(q.x*.55-uTime*.018,uv.y*1.7+uShift*.9)+41.);',
    '  wisp2=smoothstep(.56,.9,wisp2)*.3*uAmb;',
    '  float a=max(b.x*.97,max(wisp,wisp2));',
    '  vec2 pd=(uv-uPtr)*vec2(asp,1.);',
    '  a*=1.-uPtrOn*.85*exp(-dot(pd,pd)*20.)*(1.-smoothstep(.15,.5,uCover));',
    '  vec2 pp=(uv-uPuffPos)*vec2(asp,1.);float pr=uPuff*uPuffS;',
    '  float pn=fbm(q*3.2+vec2(uTime*.25,-uTime*.1)+5.);',
    '  float pf=(1.-smoothstep(pr*.35,pr,length(pp)+(pn-.5)*.2))*smoothstep(0.,.12,uPuff);',
    '  a=max(a,pf*.97);',
    '  float white=smoothstep(.42,.84,uCover);a=max(a,white);',
    '  vec3 col=mix(shade,lit,b.y);col=mix(col,lit,max(white*.75,pf*.7));',
    '  gl_FragColor=vec4(col*a,a);',
    ' }}'
  ].join('\n');

  function layer(canvas, isFront, keep) {
    var gl = canvas.getContext('webgl', { alpha: true, premultipliedAlpha: true, antialias: false, depth: false, stencil: false, preserveDrawingBuffer: !!keep, powerPreference: 'low-power' });
    if (!gl) return null;
    function sh(type, src) { var s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); return gl.getShaderParameter(s, gl.COMPILE_STATUS) ? s : null; }
    var vs = sh(gl.VERTEX_SHADER, VERT), fs = sh(gl.FRAGMENT_SHADER, FRAG);
    if (!vs || !fs) return null;
    var pr = gl.createProgram(); gl.attachShader(pr, vs); gl.attachShader(pr, fs); gl.linkProgram(pr);
    if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) return null;
    gl.useProgram(pr);
    var buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    var loc = gl.getAttribLocation(pr, 'a'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
    var u = {}; ['uRes', 'uTime', 'uCover', 'uLayer', 'uPtr', 'uPtrOn', 'uAmb', 'uLow', 'uPuff', 'uPuffS', 'uPuffPos', 'uShift'].forEach(function (n) { u[n] = gl.getUniformLocation(pr, n); });
    gl.uniform1f(u.uLayer, isFront ? 1 : 0);
    return {
      canvas: canvas,
      size: function (w, h) { if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; gl.viewport(0, 0, w, h); } gl.uniform2f(u.uRes, w, h); },
      draw: function (s) {
        gl.uniform1f(u.uTime, s.t); gl.uniform1f(u.uCover, s.cover); gl.uniform2f(u.uPtr, s.px, s.py); gl.uniform1f(u.uPtrOn, s.pon);
        gl.uniform1f(u.uAmb, s.amb); gl.uniform1f(u.uLow, s.low); gl.uniform1f(u.uPuff, s.puff); gl.uniform1f(u.uPuffS, s.puffS); gl.uniform1f(u.uShift, s.shift); gl.uniform2f(u.uPuffPos, s.puffX, s.puffY);
        gl.drawArrays(gl.TRIANGLES, 0, 3);
      }
    };
  }

  var C = { ok: false, now: 0 };
  var st = { t: 0, cover: 0, px: .5, py: .5, pon: 0, amb: 1, low: .1, puff: 0, puffS: .5, puffX: .5, puffY: .5, shift: 0 };
  var tg = { scene: 0, veil: 0, px: .5, py: .5, pon: 0, amb: 1, low: .1, shift: 0 };
  var mist = null, sky = null, skyCanvas = null, raf = 0, prev = 0, t0 = 0, slow = 0, quality = 1, puffAt = -1, still = false, tFixed = 52, keep = false, fixedSize = null;

  function sizeOne(L) {
    if (!L) return;
    if (fixedSize) { L.size(fixedSize[0], fixedSize[1]); return; }
    var r = L.canvas.getBoundingClientRect(); if (!r.width) return;
    var dpr = Math.min(window.devicePixelRatio || 1, 2), k = Math.max(.5, Math.min(1, .5 * dpr)) * quality;
    var w = Math.round(r.width * k), h = Math.round(r.height * k), cap = 1000000 / (w * h);
    if (cap < 1) { w = Math.round(w * Math.sqrt(cap)); h = Math.round(h * Math.sqrt(cap)); }
    L.size(Math.max(2, w), Math.max(2, h));
  }
  function resize() { sizeOne(mist); sizeOne(sky); }
  function frame(now) {
    raf = 0;
    var dt = Math.min(.1, prev ? (now - prev) / 1000 : .016); prev = now;
    var k = 1 - Math.exp(-dt * 8), kp = 1 - Math.exp(-dt * 5), want = Math.max(tg.scene, tg.veil);
    st.cover += (want - st.cover) * k; st.px += (tg.px - st.px) * kp; st.py += (tg.py - st.py) * kp; st.pon += (tg.pon - st.pon) * kp;
    st.amb += (tg.amb - st.amb) * kp; st.low += (tg.low - st.low) * kp; st.shift += (tg.shift - st.shift) * k;
    if (puffAt >= 0) { var e = (now - puffAt) / 1000; st.puff = e < .38 ? e / .38 : e < .6 ? 1 : Math.max(0, 1 - (e - .6) / .75); if (e > 1.4) { puffAt = -1; st.puff = 0; } }
    st.t = still ? tFixed : 40 + (now - t0) / 1000; C.now = st.cover;
    if (mist) mist.draw(st);
    if (sky && skyCanvas && skyCanvas.isConnected) sky.draw(st);
    if (!still && !fixedSize) { slow = dt > .034 ? slow + 1 : Math.max(0, slow - 1); if (slow > 24 && quality > .4) { quality *= .78; slow = 0; resize(); } }
    if (!still && !document.hidden) raf = requestAnimationFrame(frame); else prev = 0;
  }
  function kick() { if (!raf && C.ok) raf = requestAnimationFrame(frame); }

  C.init = function (canvas, opts) {
    opts = opts || {}; still = !!opts.still; keep = !!opts.keep; fixedSize = opts.size || null; if (opts.time) tFixed = opts.time;
    mist = layer(canvas, true, keep); if (!mist) return false;
    C.ok = true; t0 = performance.now(); resize();
    window.addEventListener('resize', function () { resize(); kick(); });
    document.addEventListener('visibilitychange', function () { if (!document.hidden) kick(); });
    kick(); return true;
  };
  /* the hero's sky canvas comes and goes with the home page */
  C.sky = function (canvas) {
    if (!C.ok) return false;
    if (!canvas) { sky = null; skyCanvas = null; return true; }
    if (canvas === skyCanvas) return true;
    var L = layer(canvas, false, keep); if (!L) return false;
    sky = L; skyCanvas = canvas; sizeOne(sky); kick(); return true;
  };
  C.setCover = function (v) { tg.scene = v; if (still) st.cover = Math.max(tg.scene, tg.veil); kick(); };
  C.jump = function (v) { st.cover = v; C.now = v; };
  C.setVeil = function (v) { tg.veil = v; kick(); };
  /* how far the page has scrolled, in screens: the clouds slide with it */
  C.setShift = function (v) { tg.shift = v; if (still) st.shift = v; };
  C.setMood = function (amb, low) { tg.amb = amb; tg.low = low; kick(); };
  C.setPointer = function (x, y, on) { tg.px = x; tg.py = y; tg.pon = on ? 1 : 0; };
  C.puff = function (x, y, size) { if (!C.ok || still) return; st.puffX = x; st.puffY = y; st.puffS = size || .5; puffAt = performance.now(); kick(); };
  C.still = function (t, cover) { tFixed = t; st.cover = cover || 0; st.amb = tg.amb; st.low = tg.low; resize(); st.t = t; if (mist) mist.draw(st); if (sky) sky.draw(st); };
  window.Clouds = C;
})();
