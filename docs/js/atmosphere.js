/* Harshblade: code-made atmosphere.
   1. Ash drifting up through the opening, as if a fire burns just out of frame.
   2. A WebGL pyre fire for the Unpyred scene: domain-warped noise for the
      flame body, coloured by temperature (deep red, orange, yellow, white-hot),
      with rising embers and the warm light it throws.
   Both pause when off screen, and hold one still frame under reduced motion. */
(() => {
  const still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function whenVisible(el, cb) {
    if (!("IntersectionObserver" in window)) { cb(true); return; }
    new IntersectionObserver((es) => es.forEach((e) => cb(e.isIntersecting)), { rootMargin: "100px" }).observe(el);
  }

  /* ---------------- Ash ---------------- */
  const ash = document.getElementById("ash");
  if (ash) {
    const ctx = ash.getContext("2d");
    let w = 0, h = 0, dpr = 1, parts = [], on = false, raf = 0, last = 0;
    const count = () => (window.innerWidth < 700 ? 45 : 95);

    function size() {
      dpr = Math.min(window.devicePixelRatio || 1, 1.5);
      w = ash.clientWidth; h = ash.clientHeight;
      ash.width = Math.round(w * dpr); ash.height = Math.round(h * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    function spawn(fresh) {
      const ember = Math.random() < 0.07;
      return {
        x: Math.random() * w,
        y: fresh ? Math.random() * h : h + 10,
        r: ember ? 0.7 + Math.random() * 0.8 : 0.5 + Math.random() * 1.5,
        vy: -(0.006 + Math.random() * 0.018),
        sway: 0.2 + Math.random() * 0.6,
        phase: Math.random() * 6.28,
        ember,
        a: ember ? 0.55 + Math.random() * 0.35 : 0.08 + Math.random() * 0.3,
      };
    }
    function reset() { size(); parts = Array.from({ length: count() }, () => spawn(true)); }

    function draw(ts) {
      const dt = Math.min(50, ts - (last || ts)); last = ts;
      ctx.clearRect(0, 0, w, h);
      for (const p of parts) {
        p.y += p.vy * dt;
        p.x += Math.sin(p.phase + ts * 0.0004 * p.sway) * 0.12;
        if (p.y < -10) Object.assign(p, spawn(false));
        const fade = Math.min(1, (h - p.y) / (h * 0.25)) * Math.min(1, p.y / (h * 0.3));
        if (p.ember) {
          const flick = 0.7 + 0.3 * Math.sin(ts * 0.006 + p.phase);
          ctx.fillStyle = `rgba(255,${140 + Math.round(60 * flick)},70,${p.a * fade * flick})`;
          ctx.shadowColor = "rgba(255,110,40,0.8)"; ctx.shadowBlur = 6;
        } else {
          ctx.fillStyle = `rgba(206,198,188,${p.a * fade})`;
          ctx.shadowBlur = 0;
        }
        ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 6.283); ctx.fill();
      }
      ctx.shadowBlur = 0;
      if (on && !still) raf = requestAnimationFrame(draw);
    }

    reset();
    window.addEventListener("resize", reset);
    whenVisible(ash, (v) => {
      on = v;
      cancelAnimationFrame(raf);
      if (v) { last = 0; raf = requestAnimationFrame(draw); }
    });
    if (still) requestAnimationFrame(draw);
  }

  /* ---------------- Pyre fire (WebGL) ---------------- */
  const pyre = document.getElementById("pyre");
  if (!pyre) return;
  const gl = pyre.getContext("webgl", { antialias: false, premultipliedAlpha: false });
  if (!gl) { pyre.classList.add("no-gl"); return; }

  const vert = `attribute vec2 p; void main(){ gl_Position = vec4(p, 0.0, 1.0); }`;
  const frag = `
precision highp float;
uniform vec2 uRes;
uniform float uTime;

float hash(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
float noise(vec2 p){
  vec2 i = floor(p), f = fract(p);
  vec2 u = f * f * (3.0 - 2.0 * f);
  return mix(mix(hash(i), hash(i + vec2(1.0, 0.0)), u.x), mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), u.x), u.y);
}
float fbm(vec2 p){
  float v = 0.0, a = 0.5;
  mat2 m = mat2(1.6, 1.2, -1.2, 1.6);
  for (int i = 0; i < 6; i++) { v += a * noise(p); p = m * p; a *= 0.5; }
  return v;
}
// Temperature to colour: what hot matter actually glows like.
vec3 ramp(float x){
  x = clamp(x, 0.0, 1.0);
  vec3 c = vec3(0.0);
  c = mix(c, vec3(0.40, 0.04, 0.01), smoothstep(0.00, 0.22, x));
  c = mix(c, vec3(0.86, 0.20, 0.03), smoothstep(0.18, 0.45, x));
  c = mix(c, vec3(1.00, 0.52, 0.12), smoothstep(0.40, 0.68, x));
  c = mix(c, vec3(1.00, 0.84, 0.52), smoothstep(0.64, 0.88, x));
  c = mix(c, vec3(1.00, 0.97, 0.90), smoothstep(0.86, 1.00, x));
  return c;
}
void main(){
  vec2 uv = gl_FragCoord.xy / uRes;
  float asp = uRes.x / uRes.y;
  float x = (uv.x - 0.5) * asp;
  float y = uv.y;
  float base = 0.2;
  float halfw = min(0.32 * asp, 0.58);
  // An uneven bed: the pile is not a ruler line.
  float bedLine = base + (fbm(vec2(x * 2.5, 3.7)) - 0.5) * 0.05;
  float h = y - bedLine;

  // The flame body: as wide as the pyre at its bed, narrowing as it climbs.
  float taper = halfw * (1.0 - clamp(h * 1.1, 0.0, 0.9));
  float env = 1.0 - smoothstep(taper * 0.3, taper, abs(x));
  float vfall = pow(1.0 - smoothstep(0.0, 0.62, h), 1.2);

  // Tongues: noise stretched upward, warped by a slower noise, scrolling up.
  vec2 q = vec2(x * 4.6, h * 2.5 - uTime * 1.75);
  float warp = fbm(q * 0.55 + vec2(0.0, -uTime * 0.35));
  float n = fbm(q + vec2(warp * 2.0, warp * 0.8));
  n = smoothstep(0.22, 0.82, n);
  // Noise bites harder the higher the flame climbs, so tongues split apart.
  float heat = env * vfall * 1.22 - (1.0 - n) * (0.8 + max(h, 0.0) * 1.3);
  heat = clamp(heat, 0.0, 1.0);
  float a = smoothstep(0.03, 0.075, heat) * smoothstep(-0.02, 0.025, h);
  vec3 flame = ramp(heat * 0.92) * a;

  // The pyre bed: charcoal, with cracks glowing through it.
  float bedw = 1.0 - smoothstep(halfw * 0.75, halfw * 1.05, abs(x));
  float bedMask = bedw * smoothstep(0.045, 0.0, abs(h + 0.012));
  float cracks = pow(fbm(vec2(x * 16.0, y * 34.0 + uTime * 0.15)), 3.5) * 2.6;
  vec3 bedCol = vec3(0.03, 0.022, 0.017) + ramp(cracks * 0.75) * 0.85;

  // The pyre: stacked logs below the bed, dark wood with their top edges lit by the fire.
  float depth = bedLine - y;                       // 0 at the bed, growing downward
  float rowH = 0.026;
  float row = floor(depth / rowH);
  float v = fract(depth / rowH);
  float stackW = halfw * (1.02 - row * 0.035);
  float logLen = 0.16;
  float lx = (x + stackW) / logLen + mod(row, 2.0) * 0.5;
  float seg = fract(lx);
  float inStack = step(0.0, depth) * step(row, 3.0) * (1.0 - smoothstep(stackW - 0.01, stackW, abs(x)));
  float logShape = smoothstep(1.0, 0.7, abs(v - 0.5) * 2.0) * smoothstep(0.0, 0.06, seg) * smoothstep(1.0, 0.94, seg);
  float logs = inStack * logShape;
  float rim = smoothstep(0.45, 0.0, v) * (1.0 - row * 0.28) * (1.0 - smoothstep(0.0, stackW, abs(x)) * 0.6);
  vec3 wood = vec3(0.022, 0.016, 0.012) + vec3(0.55, 0.16, 0.04) * rim * 0.55
            + ramp(pow(fbm(vec2(x * 22.0, y * 60.0)), 4.0) * 2.2 * (1.0 - row * 0.3)) * 0.35;

  // Embers drifting up out of it.
  vec2 eg = vec2(x * 15.0, y * 9.0 - uTime * 1.05);
  vec2 cell = floor(eg);
  vec2 fr = fract(eg) - 0.5;
  float r = hash(cell);
  vec2 off = vec2(hash(cell + 3.1) - 0.5, hash(cell + 7.7) - 0.5) * 0.6;
  float d = length(fr - off + vec2(sin(uTime * 1.7 + r * 6.0) * 0.18, 0.0));
  float ember = step(0.94, r) * smoothstep(0.07, 0.0, d)
              * smoothstep(0.9, 0.12, y)
              * (1.0 - smoothstep(halfw * 0.3, halfw * 1.6, abs(x)));

  // The light it throws: a warm bed glow and a wide halo in the air.
  float bed = bedw * smoothstep(0.1, 0.0, abs(h)) * 0.6 * (1.0 - logs);
  float halo = exp(-length(vec2(x * 0.8, (y - 0.12) * 1.3)) * 3.0);

  vec3 bg = vec3(0.043, 0.039, 0.035);
  vec3 ground = mix(bg, bedCol, bedMask);
  ground = mix(ground, wood, logs);
  vec3 col = ground + flame
           + vec3(1.0, 0.58, 0.22) * ember * 1.3
           + vec3(0.50, 0.13, 0.03) * bed * 0.5
           + vec3(0.42, 0.12, 0.03) * halo * 0.22;
  gl_FragColor = vec4(col, 1.0);
}`;

  function shader(type, src) {
    const s = gl.createShader(type);
    gl.shaderSource(s, src); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) { console.warn(gl.getShaderInfoLog(s)); return null; }
    return s;
  }
  const vs = shader(gl.VERTEX_SHADER, vert), fs = shader(gl.FRAGMENT_SHADER, frag);
  if (!vs || !fs) { pyre.classList.add("no-gl"); return; }
  const prog = gl.createProgram();
  gl.attachShader(prog, vs); gl.attachShader(prog, fs); gl.linkProgram(prog);
  gl.useProgram(prog);
  const buf = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, buf);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
  const loc = gl.getAttribLocation(prog, "p");
  gl.enableVertexAttribArray(loc);
  gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
  const uRes = gl.getUniformLocation(prog, "uRes"), uTime = gl.getUniformLocation(prog, "uTime");

  // Render below screen resolution: fire is soft by nature, and phones stay cool.
  let scale = window.innerWidth < 700 ? Math.min(window.devicePixelRatio || 1, 1.5) * 0.75 : 1, on = false, raf = 0, t0 = performance.now(), slow = 0;
  function fit() {
    pyre.width = Math.max(2, Math.round(pyre.clientWidth * scale));
    pyre.height = Math.max(2, Math.round(pyre.clientHeight * scale));
    gl.viewport(0, 0, pyre.width, pyre.height);
    gl.uniform2f(uRes, pyre.width, pyre.height);
  }
  let lastFrame = 0;
  function render(ts) {
    const t = still ? 4.0 : (ts - t0) / 1000;
    gl.uniform1f(uTime, t);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    // If frames run long, drop the render scale once.
    if (lastFrame && ts - lastFrame > 40) { if (++slow > 30 && scale > 0.5) { scale = Math.max(0.5, scale * 0.7); slow = 0; fit(); } } else slow = 0;
    lastFrame = ts;
    if (on && !still) raf = requestAnimationFrame(render);
  }
  fit();
  window.addEventListener("resize", fit);
  whenVisible(pyre, (v) => {
    on = v;
    cancelAnimationFrame(raf);
    if (v) { lastFrame = 0; raf = requestAnimationFrame(render); }
  });
  if (still) requestAnimationFrame(render);
})();
