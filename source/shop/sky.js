/* SENORA shop: the cloud sea in the hero.
   Two small WebGL canvases share one shader: a sky with two far cloud banks behind the kiosk,
   and one near bank of mist in front of it. Scrolling "dives" through the near bank into the forest.
   No libraries, no network. Falls back to two still pictures (img/sky-back.jpg, img/sky-front.webp). */
(function () {
  'use strict';
  var VERT = 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
  var FRAG = [
    'precision highp float;',
    'uniform vec2 uRes;uniform float uTime;uniform float uDive;uniform float uLayer;uniform vec2 uPtr;uniform float uPtrOn;uniform vec3 uField;',
    'float hash(vec2 p){p=fract(p*vec2(127.1,311.7));p+=dot(p,p+34.45);return fract(p.x*p.y);}',
    'float noise(vec2 p){vec2 i=floor(p),f=fract(p);vec2 u=f*f*(3.-2.*f);',
    ' return mix(mix(hash(i),hash(i+vec2(1.,0.)),u.x),mix(hash(i+vec2(0.,1.)),hash(i+vec2(1.,1.)),u.x),u.y);}',
    'float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*noise(p);p=mat2(1.6,1.2,-1.2,1.6)*p+7.3;a*=.5;}return s;}',
    /* one bank of cloud: x = how much cloud, y = how much light falls on it */
    'vec2 bank(vec2 q,float top,float scale,float drift,float seed,float soft,float amp){',
    ' vec2 p=vec2(q.x*scale+uTime*drift+seed,q.y*scale*1.55-seed);',
    ' float w=fbm(p*.5+vec2(uTime*.005,0.));',
    ' vec2 pp=p+1.9*vec2(w,w*.55)+seed;',
    ' float big=fbm(p*.42+seed*1.3);',
    ' float n=fbm(pp);',
    ' float h=(top-q.y)*2.1+((n-.5)*1.7+(big-.5)*1.5)*amp;',
    ' float d=smoothstep(0.,soft,h);',
    ' float n2=fbm(pp+vec2(-.09,.13));',
    ' float rim=1.-smoothstep(0.,soft*2.6,h);',
    ' float lit=clamp(.44+(n-n2)*5.+rim*.46-smoothstep(.1,.9,top-q.y)*.18,0.,1.);',
    ' return vec2(d,lit);}',
    'void main(){',
    ' vec2 uv=gl_FragCoord.xy/uRes;float asp=uRes.x/uRes.y;vec2 q=vec2(uv.x*asp,uv.y);',
    ' vec3 lit=vec3(1.,.988,.962),shade=vec3(.66,.78,.81),deep=vec3(.50,.67,.73);',
    ' if(uLayer<.5){',
    '  vec3 zen=vec3(.58,.79,.86),mid=vec3(.80,.90,.90),hor=vec3(1.,.94,.84);',
    '  vec3 col=mix(hor,mid,smoothstep(.22,.62,uv.y));col=mix(col,zen,smoothstep(.55,1.05,uv.y));',
    '  vec2 sd=(uv-vec2(.72,.6))*vec2(asp*.85,1.5);',
    '  col=mix(col,vec3(1.,.975,.9),exp(-dot(sd,sd)*2.6)*.62);',
    '  float cir=fbm(vec2(q.x*1.2+uTime*.004,uv.y*6.5)+3.);',
    '  col=mix(col,vec3(1.),smoothstep(.52,.8,cir)*.34*smoothstep(.5,.95,uv.y));',
    '  vec2 b1=bank(q,.56+uDive*.4,2.3,.005,11.,.2,1.);',
    '  vec3 c1=mix(mix(deep,lit,b1.y),hor,.2);',
    '  col=mix(col,c1,b1.x*.9);',
    '  vec2 b2=bank(q,.4+uDive*.55,1.45,.009,37.,.16,1.);',
    '  col=mix(col,mix(shade,lit,b2.y),b2.x);',
    '  gl_FragColor=vec4(col,1.);',
    ' }else{',
    '  vec2 b=bank(q,.27+uDive*1.3,1.15,.016,71.,.24,.62);',
    '  float wisp=fbm(vec2(q.x*.9+uTime*.028,uv.y*2.6)+19.);',
    '  wisp=smoothstep(.5,.86,wisp)*.26*smoothstep(.95,.3,uv.y);',
    '  float a=max(b.x*.97,wisp);',
    '  vec2 pd=(uv-uPtr)*vec2(asp,1.);',
    '  a*=1.-uPtrOn*.85*exp(-dot(pd,pd)*20.)*(1.-smoothstep(.2,.6,uDive));',
    '  float white=smoothstep(.42,.84,uDive);a=max(a,white);',
    '  vec3 col=mix(shade,lit,b.y);col=mix(col,lit,white*.7);',
    '  col=mix(col,uField,smoothstep(.74,1.,uDive));',
    '  gl_FragColor=vec4(col*a,a);',
    ' }}'
  ].join('\n');

  function layer(canvas, isFront, keep) {
    var gl = canvas.getContext('webgl', { alpha: isFront, premultipliedAlpha: true, antialias: false, depth: false, stencil: false, preserveDrawingBuffer: !!keep, powerPreference: 'low-power' });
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
    var u = {}; ['uRes', 'uTime', 'uDive', 'uLayer', 'uPtr', 'uPtrOn', 'uField'].forEach(function (n) { u[n] = gl.getUniformLocation(pr, n); });
    gl.uniform1f(u.uLayer, isFront ? 1 : 0); gl.uniform3f(u.uField, 15 / 255, 61 / 255, 46 / 255);
    return {
      canvas: canvas, gl: gl,
      size: function (w, h) { if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; gl.viewport(0, 0, w, h); } gl.uniform2f(u.uRes, w, h); },
      draw: function (t, dive, px, py, pon) { gl.uniform1f(u.uTime, t); gl.uniform1f(u.uDive, dive); gl.uniform2f(u.uPtr, px, py); gl.uniform1f(u.uPtrOn, pon); gl.drawArrays(gl.TRIANGLES, 0, 3); }
    };
  }

  var S = { ok: false, dive: 0, diveT: 0, px: .5, py: .5, pxT: .5, pyT: .5, pon: 0, ponT: 0, still: false };
  S.start = function (stage, opts) {
    opts = opts || {};
    var back = stage.querySelector('.sky-back canvas'), front = stage.querySelector('.sky-front canvas');
    if (!back || !front) return false;
    var A = layer(back, false, opts.keep), B = layer(front, true, opts.keep);
    if (!A || !B) return false;
    S.ok = true; S.still = !!opts.still; S.A = A; S.B = B;
    var visible = true, raf = 0, t0 = performance.now(), tFixed = opts.time || 0, quality = 1;
    function resize() {
      var r = stage.getBoundingClientRect(), dpr = Math.min(window.devicePixelRatio || 1, 2);
      var k = Math.max(.55, Math.min(1, .55 * dpr)) * (quality || 1), w = Math.round(r.width * k), h = Math.round(r.height * k);
      var cap = 1100000 / (w * h); if (cap < 1) { w = Math.round(w * Math.sqrt(cap)); h = Math.round(h * Math.sqrt(cap)); }
      if (opts.width) { w = opts.width; h = opts.height; }
      A.size(w, h); B.size(w, h);
    }
    var prev = 0, slow = 0;
    function frame(now) {
      raf = 0;
      var dt = Math.min(.1, prev ? (now - prev) / 1000 : .016); prev = now;
      /* smoothing is by time, not by frame, so a slow device still arrives on time */
      var k = 1 - Math.exp(-dt * 9), kp = 1 - Math.exp(-dt * 5);
      S.dive += (S.diveT - S.dive) * k; S.px += (S.pxT - S.px) * kp; S.py += (S.pyT - S.py) * kp; S.pon += (S.ponT - S.pon) * kp;
      var t = S.still ? tFixed : 40 + (now - t0) / 1000;
      A.draw(t, S.dive, S.px, S.py, S.pon); B.draw(t, S.dive, S.px, S.py, S.pon);
      /* if frames take too long, draw fewer pixels: clouds stay soft either way */
      if (!S.still && !opts.width) { slow = dt > .034 ? slow + 1 : Math.max(0, slow - 1); if (slow > 24 && quality > .4) { quality *= .78; slow = 0; resize(); } }
      if (!S.still && visible && !document.hidden) raf = requestAnimationFrame(frame); else prev = 0;
    }
    S.kick = function () { if (!raf) raf = requestAnimationFrame(frame); };
    S.render = function (t, dive) { S.dive = S.diveT = dive || 0; tFixed = t; resize(); A.draw(t, S.dive, .5, .5, 0); B.draw(t, S.dive, .5, .5, 0); };
    resize(); window.addEventListener('resize', function () { resize(); S.kick(); });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { visible = e[0].isIntersecting; if (visible) S.kick(); }).observe(stage);
    document.addEventListener('visibilitychange', function () { if (!document.hidden) S.kick(); });
    S.kick();
    return true;
  };
  S.setDive = function (p) { S.diveT = p; if (S.kick) { if (S.still) S.dive = p; S.kick(); } };
  S.setPointer = function (x, y, on) { S.pxT = x; S.pyT = y; S.ponT = on ? 1 : 0; };
  window.SenoraSky = S;
})();
