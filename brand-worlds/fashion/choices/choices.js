/* The Art of Becoming: one gold line draws each jewel. Loaded only when the section is near. */
import * as THREE from './three.module.min.js';

const V = (x, y, z) => new THREE.Vector3(x, y, z || 0);
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
const mix = (a, b, t) => a + (b - a) * t;

/* ---------- a stroke: an elliptical section swept along a line, able to grow ---------- */
const SEG = 260, RAD = 28;
class Stroke {
  constructor(def, mat) {
    this.d = def;
    const n = (SEG + 1) * RAD, idx = [];
    this.pos = new Float32Array(n * 3);
    for (let i = 0; i < SEG; i++) for (let j = 0; j < RAD; j++) {
      const a = i * RAD + j, b = i * RAD + (j + 1) % RAD, c = a + RAD, e = b + RAD;
      idx.push(a, b, c, b, e, c);
    }
    this.geo = new THREE.BufferGeometry();
    this.geo.setAttribute('position', new THREE.BufferAttribute(this.pos, 3));
    this.geo.setIndex(idx);
    this.mesh = new THREE.Mesh(this.geo, mat);
    this.mesh.frustumCulled = false;
    this.p = -1;
  }
  frame(t) {
    const e = .002, P = this.d.path, c = P(t);
    const T = P(Math.min(1, t + e)).sub(P(Math.max(0, t - e))).normalize();
    const N = (this.d.ref ? this.d.ref.clone() : V(0, 0, 1)).cross(T).normalize(), B = T.clone().cross(N);
    return { c, N, B };
  }
  surf(t, th, k = 1, lift = 0) {
    const { c, N, B } = this.frame(t), tw = this.d.twist(t);
    const X = N.clone().multiplyScalar(Math.cos(tw)).addScaledVector(B, Math.sin(tw));
    const Y = N.clone().multiplyScalar(-Math.sin(tw)).addScaledVector(B, Math.cos(tw));
    const w = this.d.w(t) * k, h = this.d.h(t) * k;
    return c.addScaledVector(X, Math.cos(th) * (w + lift)).addScaledVector(Y, Math.sin(th) * (h + lift));
  }
  grow(p) {
    p = clamp(p);
    if (p === this.p) return;
    this.p = p; this.mesh.visible = p > .002;
    if (!this.mesh.visible) return;
    const open = 1 - smooth(.9, 1, p);
    for (let i = 0; i <= SEG; i++) {
      const t = i / SEG * p, f = this.frame(t), tw = this.d.twist(t);
      const tip = this.d.even && p >= 1 ? 1 : mix(1, Math.sqrt(clamp((p - t) / .09)), open);
      const w = this.d.w(t) * tip, h = this.d.h(t) * tip, ct = Math.cos(tw), st = Math.sin(tw);
      for (let j = 0; j < RAD; j++) {
        const th = j / RAD * Math.PI * 2, a = Math.cos(th) * w, b = Math.sin(th) * h;
        const n = a * ct - b * st, q = a * st + b * ct, o = (i * RAD + j) * 3;
        this.pos[o] = f.c.x + f.N.x * n + f.B.x * q;
        this.pos[o + 1] = f.c.y + f.N.y * n + f.B.y * q;
        this.pos[o + 2] = f.c.z + f.N.z * n + f.B.z * q;
      }
    }
    this.geo.attributes.position.needsUpdate = true;
    this.geo.computeVertexNormals();
  }
  tip() { return this.d.path(clamp(this.p)); }
}

/* ---------- light: a small photo studio, built from panels ---------- */
function studio(list, base) {
  const s = new THREE.Scene();
  s.add(new THREE.Mesh(new THREE.SphereGeometry(20, 32, 16), new THREE.MeshBasicMaterial({ color: base, side: THREE.BackSide })));
  list.forEach(([x, y, z, w, h, power, col]) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(col || 0xffffff).multiplyScalar(power), side: THREE.DoubleSide }));
    m.position.set(x, y, z); m.lookAt(0, 0, 0); s.add(m);
  });
  return s;
}
const goldRoom = () => studio([
  [-7, 5, 6, 5, 9, 7, 0xfff1de], [8, 2, 5, 1.6, 11, 9, 0xffffff], [0, 10, 1, 12, 5, 4, 0xfff6ea],
  [-9, -3, -2, 4, 8, 2.4, 0xffd2b0], [3, -9, 5, 9, 3, 1.6, 0xffc9a0], [2, 3, 11, 2, 2, 5, 0xffffff], [9, -4, -5, 5, 5, 2, 0xf2e2ff]
  , [0, 0, 13, 16, 7, .85, 0xffeedb], [-4, 3, 11, 3.2, 6, 3.4, 0xfff6ec], [5, -5, 9, 5, 2.4, 2.2, 0xffe6cc]
], 0x8a6f5c);
const gemRoom = () => {
  const L = [[-6, 6, 7, 5, 5, 5], [7, 5, 6, 3, 7, 5], [0, -8, 6, 8, 3, 2.2], [0, 9, -4, 9, 4, 3]];
  for (let i = 0; i < 46; i++) {
    const y = 1 - 2 * (i + .5) / 46, r = Math.sqrt(1 - y * y), a = i * 2.39996;
    L.push([Math.cos(a) * r * 11, y * 11, Math.sin(a) * r * 11, 1.3, 1.3, i % 3 ? 3 : 12, i % 5 ? 0xffffff : 0xffe6c8]);
  }
    L.push([0, 2, 12, 4, 4, .12], [-9, 1, 3, 3, 5, .1], [9, -2, 2, 3, 5, .12], [2, -11, 2, 5, 3, .15], [-3, -7, 8, 4, 4, .08], [6, 8, -3, 4, 4, .1], [-7, 8, -2, 4, 4, .1], [1, 6, 9, 3, 3, .06]);
  return studio(L, 0xc6c3c0);
};

/* ---------- the diamond: light is traced through real facet planes ---------- */
function gemGeometry() {
  const at = (a, r, y) => [Math.cos(a) * r, y, Math.sin(a) * r], q = Math.PI / 8, v = [];
  const T = i => at(i * 2 * q, .55, .33), M = i => at((2 * i + 1) * q, .78, .2), G = j => at(j * q, 1, .02), D = j => at(j * q, 1, -.03), C = [0, -.86, 0];
  const tri = (a, b, c) => {
    const A = V(...a), n = V(...b).sub(A).cross(V(...c).sub(A)), m = V((a[0] + b[0] + c[0]) / 3, (a[1] + b[1] + c[1]) / 3 + .1, (a[2] + b[2] + c[2]) / 3);
    n.dot(m) > 0 ? v.push(...a, ...b, ...c) : v.push(...a, ...c, ...b);
  };
  for (let i = 0; i < 8; i++) {
    tri([0, .33, 0], T(i), T(i + 1)); tri(T(i), M(i), T(i + 1));
    tri(T(i), M(i - 1), G(2 * i)); tri(T(i), G(2 * i), M(i));
    tri(M(i), G(2 * i), G(2 * i + 1)); tri(M(i), G(2 * i + 1), G(2 * i + 2));
  }
  for (let j = 0; j < 16; j++) { tri(G(j), D(j), G(j + 1)); tri(D(j), D(j + 1), G(j + 1)); tri(D(j), D(j + 1), C); }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.computeVertexNormals();
  return g;
}
function gemMaterial(cube) {
  const planes = [new THREE.Vector4(0, 1, 0, .33)], add = (a, e, up) => {
    const s = Math.sin(e), c = Math.cos(e);
    planes.push(new THREE.Vector4(Math.cos(a) * s, up * c, Math.sin(a) * s, s * .985 + c * .02));
  };
  for (let i = 0; i < 8; i++) add(i * Math.PI / 4, .6, 1);
  for (let i = 0; i < 8; i++) add(i * Math.PI / 4, .712, -1);
  for (let i = 0; i < 16; i++) add((i + .5) * Math.PI / 8, .738, -1);
  return new THREE.ShaderMaterial({
    uniforms: { env: { value: cube }, pl: { value: planes }, power: { value: 1 }, spin: { value: 0 } },
    vertexShader: `
      varying vec3 vP; flat varying vec3 vN, vEye, m0, m1, m2;
      void main(){
        mat4 m = modelMatrix;
        #ifdef USE_INSTANCING
          m = m * instanceMatrix;
        #endif
        vP = position; vN = normal;
        vEye = (inverse(m) * vec4(cameraPosition, 1.)).xyz;
        m0 = normalize(m[0].xyz); m1 = normalize(m[1].xyz); m2 = normalize(m[2].xyz);
        gl_Position = projectionMatrix * viewMatrix * m * vec4(position, 1.);
      }`,
    fragmentShader: `
      uniform samplerCube env; uniform vec4 pl[33]; uniform float power, spin;
      varying vec3 vP; flat varying vec3 vN, vEye, m0, m1, m2;
      vec3 sky(vec3 d){
        d = m0*d.x + m1*d.y + m2*d.z; float c = cos(spin), s = sin(spin);
        return textureCube(env, vec3(c*d.x + s*d.z, d.y, c*d.z - s*d.x)).rgb;
      }
      vec3 trace(vec3 o, vec3 d, float ior){
        for (int b = 0; b < 6; b++){
          float best = 1e3; vec3 n = vec3(0.);
          for (int i = 0; i < 33; i++){
            float k = dot(pl[i].xyz, d);
            if (k > 1e-4){ float t = (pl[i].w - dot(pl[i].xyz, o)) / k; if (t < best && t > -.05){ best = t; n = pl[i].xyz; } }
          }
          o += d * max(best, 0.);
          vec3 r = refract(d, -n, ior);
          if (dot(r, r) > .01 && b > 0) return sky(r);
          d = reflect(d, n); o -= n * 1e-3;
        }
        return sky(d) * .6;
      }
      void main(){
        vec3 n = normalize(vN), d = normalize(vP - vEye);
        float f = .17 + .83 * pow(1. - clamp(dot(-d, n), 0., 1.), 5.);
        vec3 c;
        c.r = trace(vP, refract(d, n, 1./2.39), 2.39).r;
        c.g = trace(vP, refract(d, n, 1./2.42), 2.42).g;
        c.b = trace(vP, refract(d, n, 1./2.46), 2.46).b;
        gl_FragColor = vec4((mix(c, sky(reflect(d, n)), f)) * power, 1.);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }`
  });
}

/* ---------- the jewels ---------- */
const rad = Math.PI / 180;
const spline = pts => { const c = new THREE.CatmullRomCurve3(pts.map(p => V(...p)), false, 'centripetal'); return t => c.getPointAt(t); };
/* the bracelet is one closed line: two turns that cross at the front and meet at the back */
const loop = t => { const a = (-90 + 720 * t) * rad, k = (a - Math.PI / 2) / 2, r = 1.62 + .1 * Math.cos(k); return V(Math.cos(a) * r, .34 * Math.sin(k), Math.sin(a) * r); };
const front = t => .5 + .5 * Math.sin((-90 + 720 * t) * rad);
const JEWELS = {
  release: {
    y: .02, scale: 1.08, time: 5.4,
    strokes: [{
      at: [0, .92], path: spline([[.4, 1.16, -.42], [.38, 1.52, -.34], [.2, 1.8, -.16], [-.06, 1.78, .02], [-.28, 1.46, .12], [-.6, .8, .16], [-.74, .02, .1], [-.42, -.62, .04], [.12, -.72, 0], [.5, -.36, .02], [.74, .06, .1]]),
      w: t => .026 + .22 * smooth(.3, .56, t) * (1 - smooth(.6, .95, t)), h: t => .026 + .045 * smooth(.3, .5, t) * (1 - smooth(.65, .97, t)),
      twist: t => .2 + 2.2 * smooth(.62, .92, t)
    }],
    gem: { r: .25, from: .9 }, swing: { at: V(.74, .06, .1), len: 1.02 },
    name: { s: 0, t: [.53, .69], rev: false, flip: true }
  },
  love: {
    y: -.12, scale: 1.12, time: 5.2, rot: [.36, -.34, 0],
    strokes: [{
      at: [0, 1],
      path: spline([[-.27, .76, .12], [-.33, 1.0, .1], [-.54, 1.18, .06], [-.82, 1.14, .02], [-1.09, .78, 0], [-1.14, .26, 0], [-.98, -.32, 0], [-.58, -.8, 0], [0, -1, 0], [.58, -.8, 0], [.98, -.32, 0], [1.14, .26, 0], [1.09, .78, 0], [.82, 1.14, -.02], [.52, 1.17, -.06], [.36, .98, -.16]]),
      w: t => .03 + .16 * smooth(0, .22, t) * (1 - .55 * smooth(.8, 1, t)), h: t => .022 + .05 * smooth(0, .14, t), twist: t => Math.PI / 2 - .5 * (1 - smooth(0, .25, t)) + .5 * smooth(.75, 1, t)
    }],
    gem: { r: .27, pos: V(.17, .82, .06), from: .94, tilt: -.3 },
    name: { s: 0, t: [.39, .61], rev: false }
  },
  trust: {
    y: -.05, scale: .94, time: 6, rot: [.5, 0, 0],
    strokes: [{ at: [0, 1], ref: V(0, 1, 0), path: loop, w: t => .085 + .11 * front(t), h: t => .045 + .012 * front(t), twist: () => Math.PI / 2, even: true }],
    gem: { r: .23, pos: V(0, .06, 1.8), from: .94, tilt: -.3 },
    name: { s: 0, t: [.27, .322], rev: true, flip: true }
  },
  become: {
    y: -.35, scale: 1, time: 6.2,
    strokes: [{
      at: [0, 1],
      path: t => { const a = (-34 - 309 * t) * rad, r = 1.42 - .1 * smooth(.8, 1, t) + .05 * Math.sin(t * Math.PI * 2); return V(Math.cos(a) * r * .98, Math.sin(a) * r, .16 * Math.sin(t * Math.PI * 2.2)); },
      w: t => .02 + .29 * smooth(0, .3, t) * (1 - smooth(.42, .86, t)) + .055 * smooth(.3, .8, t),
      h: t => .016 + .075 * smooth(0, .2, t) * (1 - .35 * smooth(.6, 1, t)),
      twist: t => .35 + 2.5 * smooth(.3, .72, t)
    }],
    gem: { r: .25, pos: V(1.2, .1, .12), from: .95 },
    hang: [V(-.12, 1.52, 0)], bail: V(-.08, 1.6, 0),
    pave: { s: 0, t: [.6, .86], n: 15, r: .058 },
    name: { s: 0, t: [.13, .33], rev: true }
  },
  believe: {
    y: -.1, scale: 1.02, time: 5.6,
    strokes: [
      { at: [0, .5], path: t => V(.26 * Math.sin(t * 4.4 + .5) * (1 - t) - .02, mix(-1.95, .22, t), .1 * Math.sin(t * 5)), w: t => .012 + .075 * smooth(0, .7, t), h: t => .012 + .07 * smooth(0, .7, t), twist: () => 0 },
      leaf([.02, -.72], [-.95, -.55], [-1.18, .28], [-1.3, 1.08], [.36, .74], .25),
      leaf([.0, -.42], [.72, -.3], [.98, .42], [1.22, 1.3], [.46, .82], .21),
      petal(-1, .56, -.02, .7), petal(1, .56, -.02, .72), petal(-1, .3, -.24, .76), petal(1, .3, -.24, .78), petal(-1, .4, .16, .8, .55), petal(1, .4, .16, .8, .55)
    ],
    gem: { r: .3, pos: V(0, .74, .04), from: .9, tilt: -.32, bare: true },
    hang: [V(-1.3, 1.08, .1), V(1.22, 1.3, .1)],
    name: { s: 1, t: [.3, .74], rev: true }
  }
};
function bez(a, b, c, d) {
  const A = V(...a), B = V(...b), C = V(...c), D = V(...d), k = new THREE.CubicBezierCurve3(A, B, C, D);
  return t => k.getPoint(t);
}
function leaf(a, b, c, d, at, w) {
  const side = Math.sign(d[0]), f = bez([...a, 0], [...b, .28], [...c, .3], [...d, .1]);
  return { at, path: f, w: t => .018 + w * Math.pow(Math.sin(Math.PI * Math.pow(t, .8)), 1.25), h: t => .016 + .03 * Math.sin(Math.PI * t), twist: t => side * mix(.55, -.35, t) };
}
function petal(side, out, z, start, len = 1) {
  const f = bez([0, .2, 0], [side * out, .22, z], [side * out * 1.12, .72 * len + .1, z], [side * out * .42, 1.24 * len + (1 - len) * .3, z * .7]);
  return { at: [start, Math.min(1, start + .2)], path: f, w: t => .012 + .1 * Math.pow(Math.sin(Math.PI * Math.pow(t, .85)), 1.1), h: t => .012 + .018 * Math.sin(Math.PI * t), twist: () => side * (z < 0 ? .5 : .95) };
}

export function mount(canvas, { reduce, onProgress, onVoid, onMark }) {
  const R = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
  R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.02;
  const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(28, 1, .1, 60);
  const pm = new THREE.PMREMGenerator(R);
  scene.environment = pm.fromScene(goldRoom(), .012).texture;
  const cubeRT = new THREE.WebGLCubeRenderTarget(256, { type: THREE.HalfFloatType });
  new THREE.CubeCamera(.1, 40, cubeRT).update(R, gemRoom());

  const gold = new THREE.MeshStandardMaterial({ color: 0xf0c47e, metalness: 1, roughness: .2 });
  const gemMat = gemMaterial(cubeRT.texture), gemGeo = gemGeometry();
  const linkGeo = new THREE.TorusGeometry(.036, .0115, 8, 18);

  const pivot = new THREE.Group(); scene.add(pivot);
  const seed = new THREE.Mesh(new THREE.SphereGeometry(.11, 40, 28), gold); pivot.add(seed);

  /* soft glint, drawn once */
  const gc = document.createElement('canvas'); gc.width = gc.height = 128;
  const g2 = gc.getContext('2d'), gr = g2.createRadialGradient(64, 64, 0, 64, 64, 64);
  gr.addColorStop(0, 'rgba(255,250,240,1)'); gr.addColorStop(.12, 'rgba(255,238,214,.5)'); gr.addColorStop(1, 'rgba(255,230,200,0)');
  g2.fillStyle = gr; g2.fillRect(0, 0, 128, 128);
  const glint = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(gc), blending: THREE.AdditiveBlending, depthTest: false, transparent: true, opacity: 0 }));
  pivot.add(glint);

  const built = {};
  function build(key) {
    if (built[key]) return built[key];
    const J = JEWELS[key], g = new THREE.Group(), strokes = J.strokes.map(d => { const s = new Stroke(d, gold); g.add(s.mesh); return s; });
    const gem = new THREE.Group(), stone = new THREE.Mesh(gemGeo, gemMat);
    stone.rotation.x = Math.PI / 2; gem.add(stone);
    if (!J.gem.bare) {
      const cup = new THREE.Mesh(new THREE.LatheGeometry([[.5, -.62], [1.02, -.2], [1.14, .02], [1.13, .13], [1.06, .17], [.98, .12], [.97, -.02]].map(p => new THREE.Vector2(...p)), 72), gold.clone());
      cup.material.side = THREE.DoubleSide; cup.rotation.x = Math.PI / 2; gem.add(cup);
    }
    gem.rotation.x = J.gem.tilt || 0;
    let pend = null;
    if (J.swing) { pend = new THREE.Group(); pend.position.copy(J.swing.at); gem.position.y = -J.swing.len; pend.add(gem); g.add(pend); J.gem.pos = J.swing.at.clone().add(V(0, -J.swing.len, 0)); }
    else { gem.position.copy(J.gem.pos); g.add(gem); }
    if (J.rot) g.rotation.set(...J.rot);

    /* chain */
    const links = [], hang = J.hang || [];
    const up = !hang.length ? [] : J.hang.length === 1 ? [[J.hang[0], -1], [J.hang[0], 1]] : [[J.hang[0], -1], [J.hang[1], 1]];
    up.forEach(([h, s]) => {
      const end = V(h.x + s * (J.hang.length === 1 ? 1.5 : .75), h.y + 3.4, -.5), n = Math.ceil(h.distanceTo(end) / .058);
      for (let i = 0; i < n; i++) {
        const k = i / n, p = h.clone().lerp(end, k); p.x -= s * .16 * Math.sin(Math.PI * k);
        links.push([p, end.clone().sub(h).normalize(), i % 2, k]);
      }
    });
    if (J.swing) { const n = Math.floor((J.swing.len - J.gem.r * 1.1) / .058); for (let i = 0; i < n; i++) links.push([V(0, -.03 - i * .058, 0), V(0, -1, 0), i % 2]); }
    const chain = new THREE.InstancedMesh(linkGeo, gold, Math.max(1, links.length)); chain.frustumCulled = false; (pend || g).add(chain);
    const m = new THREE.Matrix4(), q = new THREE.Quaternion(), q2 = new THREE.Quaternion();
    links.forEach(([p, d, odd], i) => {
      q.setFromUnitVectors(V(0, 1, 0), d); q2.setFromAxisAngle(V(0, 1, 0), odd ? 1.2 : -.35); q.multiply(q2);
      chain.setMatrixAt(i, m.compose(p, q, V(.8, 1.28, 1)));
    });
    let bail = null;
    if (J.bail) { bail = new THREE.Mesh(new THREE.TorusGeometry(.15, .058, 20, 48), gold); bail.position.copy(J.bail); bail.rotation.y = 1.15; bail.scale.set(1, 1.15, 1.5); g.add(bail); }

    /* small stones set into the gold */
    let pave = null;
    if (J.pave) {
      const P = J.pave, st = strokes[P.s];
      pave = new THREE.InstancedMesh(gemGeo, gemMat, P.n); pave.frustumCulled = false; pave.userData.t = [];
      for (let i = 0; i < P.n; i++) {
        const t = mix(P.t[0], P.t[1], (i + .5) / P.n);
        let th = 0, z = -9;
        for (let a = 0; a < 48; a++) { const s = st.surf(t, a / 48 * 6.2832); if (s.z > z) { z = s.z; th = a / 48 * 6.2832; } }
        const s = st.surf(t, th), n = V(0, 0, 1).lerp(s.clone().sub(st.d.path(t)).normalize(), .4).normalize();
        q.setFromUnitVectors(V(0, 1, 0), n);
        const r = P.r * (.62 + .38 * Math.sin(Math.PI * (i + .5) / P.n));
        pave.setMatrixAt(i, m.compose(s, q, V(r, r, r))); pave.userData.t.push(t);
      }
      g.add(pave);
    }

    /* the engraving follows the surface of the gold */
    const N = J.name, st = strokes[N.s], cv = document.createElement('canvas'); cv.width = 1024; cv.height = 192;
    const tex = new THREE.CanvasTexture(cv); tex.anisotropy = 8;
    const U = 60, W = 8, vp = [], uv = [], ix = [], eye = V(0, 0, 1).applyQuaternion(g.quaternion.clone().invert());
    for (let i = 0; i <= U; i++) {
      const t = mix(N.t[0], N.t[1], i / U), f = st.frame(t), tw = st.d.twist(t);
      const Y = f.N.clone().multiplyScalar(-Math.sin(tw)).addScaledVector(f.B, Math.cos(tw));
      const face = Y.dot(eye) >= 0 ? 1 : -1, wd = (N.flip ? -1 : 1) * (J.rot ? 1 : Math.cos(tw)) * face;
      for (let j = 0; j <= W; j++) {
        const x = mix(-.62, .62, j / W), th = face > 0 ? Math.acos(x) : -Math.acos(x), s = st.surf(t, th, 1, .004);
        vp.push(s.x, s.y, s.z); uv.push(N.rev ? 1 - i / U : i / U, wd * face > 0 ? 1 - j / W : j / W);
        if (i < U && j < W) { const a = i * (W + 1) + j; ix.push(a, a + 1, a + W + 1, a + 1, a + W + 2, a + W + 1); }
      }
    }
    const eg = new THREE.BufferGeometry(); eg.setAttribute('position', new THREE.Float32BufferAttribute(vp, 3)); eg.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); eg.setIndex(ix);
    const eng = new THREE.Mesh(eg, new THREE.MeshBasicMaterial({ map: tex, color: 0x4a2a10, transparent: true, side: THREE.DoubleSide, depthWrite: false, opacity: .88 }));
    eng.visible = false; g.add(eng);

    g.position.y = J.y; g.scale.setScalar(J.scale); g.visible = false; pivot.add(g);
    return built[key] = { J, g, strokes, gem, chain, pend, links: links.length, bail, pave, eng, cv, tex };
  }

  function pose(b, p, bare) {
    b.g.visible = p > 0;
    b.strokes.forEach(s => s.grow((p - s.d.at[0]) / (s.d.at[1] - s.d.at[0])));
    const e = smooth(b.J.gem.from, 1, p); b.gem.visible = e > .01; b.gem.scale.setScalar(b.J.gem.r * Math.max(.01, e));
    const c = bare && !b.pend ? 0 : smooth(.82, 1, p); b.chain.count = Math.round(b.links * c); if (b.bail) { b.bail.visible = c > .02; b.bail.scale.set(c, 1.15 * c, 1.5 * c); }
    if (b.pave) b.pave.count = b.pave.userData.t.filter(t => t < p - .06 * (1 - p) - (p < 1 ? .03 : 0)).length;
    b.eng.visible = p >= 1 && !!b.named && !bare;
  }

  function engrave(text) {
    name = text; if (!cur) return;
    const b = built[cur], c = b.cv.getContext('2d'); b.named = !!text;
    c.clearRect(0, 0, 1024, 192); c.fillStyle = '#fff'; c.textAlign = 'center'; c.textBaseline = 'middle';
    let s = 150; do { c.font = '600 ' + s + 'px "Frank Ruhl Libre","Cormorant Garamond",serif'; s -= 6; } while (c.measureText(text).width > 960 && s > 40);
    c.fillText(text, 512, 104); b.tex.needsUpdate = true; pose(b, prog); wake();
  }

  let cur = null, next = null, prog = 0, name = '', on = false, raf = 0, last = 0, clock = 0, flash = 0, yaw = 0, vyaw = 0, drag = null, pitch = 0;
  const v = V(0, 0, 0);

  /* the ending: five jewels gather, let go of their shape, and one line signs the mark */
  const ORDER = ['release', 'believe', 'become', 'love', 'trust'];
  const SPOT = { release: [-1.12, 1.18], believe: [1.12, 1.16], become: [0, .12], love: [-1.12, -1.02], trust: [1.12, -1.02] };
  let fin = -1, mark = null, dot = null;
  function home(b) { b.g.position.set(0, b.J.y, 0); b.g.scale.setScalar(b.J.scale); }
  function endFinale() { fin = -1; ORDER.forEach(k => { if (built[k]) { home(built[k]); pose(built[k], 0); } }); if (mark) { mark.mesh.visible = false; dot.visible = false; } onMark(false); }
  function finale() {
    if (fin >= 0) endFinale();
    if (cur) pose(built[cur], 0);
    cur = null; next = null; prog = 0; yaw = vyaw = 0; flash = 0;
    if (!mark) {
      mark = new Stroke({ path: t => { const a = (-34 - 306 * t) * rad, r = 1.12; return V(Math.cos(a) * r, Math.sin(a) * r + .42, 0); }, w: t => .012 + .1 * Math.pow(Math.sin(Math.PI * Math.pow(t, .82)), 1.2) + .012 * t, h: t => .012 + .03 * Math.sin(Math.PI * t), twist: () => 0 }, gold);
      pivot.add(mark.mesh);
      dot = new THREE.Mesh(gemGeo, gemMat); dot.rotation.x = Math.PI / 2; dot.position.set(1.06, .53, .04); pivot.add(dot);
    }
    mark.grow(0); dot.visible = false; onMark(false);
    fin = 0; if (reduce) { fin = 99; mark.grow(1); dot.visible = true; dot.scale.setScalar(.15); onMark(true); }
    wake();
  }
  function playFinale(dt) {
    if (fin > 12) return;
    fin += dt;
    ORDER.forEach((k, i) => {
      const s = .12 + i * .3, out = 4.3 + i * .22, inn = smooth(s, s + .8, fin), q = 1 - clamp((fin - out) / .75);
      if (inn <= 0) return;
      const b = build(k);
      if (q <= 0) { b.g.visible = false; return; }
      if (b.shown !== q || !b.g.visible) { pose(b, q, true); b.shown = q; }
      const go = smooth(out + .1, out + .85, fin), P = SPOT[k];
      b.g.position.set(P[0] * (1 - go), (P[1] + b.J.y * .36) * (1 - go) + .42 * go, 0); b.g.scale.setScalar(b.J.scale * .37 * (.7 + .3 * inn) * Math.max(.01, inn));
    });
    const m = clamp((fin - 6) / 2.4); mark.grow(m * m * (3 - 2 * m));
    const d = smooth(8.2, 8.9, fin); dot.visible = d > .01; dot.scale.setScalar(.15 * Math.max(.01, d));
    if (fin > 8.4 && fin - dt <= 8.4) { flash = 1; onMark(true); }
  }

  function choose(key) {
    if (fin >= 0) endFinale();
    if (key === cur && !next) { if (prog >= 1) { prog = 0; } wake(); return; }
    build(key);
    if (cur && !reduce) next = key; else { if (cur) pose(built[cur], 0); start(key); }
    wake();
  }
  function start(key) { cur = key; next = null; prog = reduce ? 1 : 0; yaw = 0; vyaw = 0; engrave(name); pose(built[key], prog); onProgress(key, prog); }

  function size() {
    const w = canvas.clientWidth, h = canvas.clientHeight; if (!w || !h) return;
    R.setPixelRatio(Math.min(devicePixelRatio || 1, 2)); R.setSize(w, h, false);
    cam.aspect = w / h; cam.position.set(0, .1, Math.max(9.2, 7.7 / Math.min(1, w / h) * .98)); cam.lookAt(0, .1, 0); cam.updateProjectionMatrix(); wake();
  }

  function draw(now) {
    raf = 0; const dt = Math.min(.05, (now - last) / 1000 || .016); last = now; clock += dt; const idle = reduce ? 0 : 1;
    if (fin >= 0) playFinale(dt);
    if (cur) {
      const b = built[cur];
      if (b.pend) b.pend.rotation.z = -yaw * .35 + idle * (.07 * Math.sin(clock * 1.7) + .5 * Math.pow(flash, 1.5) * Math.sin(clock * 5));
      if (next) { prog = Math.max(0, prog - dt / .85); pose(b, prog); if (prog <= 0) start(next); }
      else if (prog < 1) {
        const was = prog; prog = Math.min(1, prog + dt / b.J.time * (.55 + .9 * Math.sin(Math.PI * clamp(prog + .12))));
        pose(b, prog); if (was < b.J.gem.from + .03 && prog >= b.J.gem.from + .03) flash = 1;
        onProgress(cur, prog);
      }
    }
    if (!drag) { yaw += vyaw; vyaw *= .93; yaw *= .985; pitch *= .95; }
    pivot.rotation.y = yaw + idle * .2 * Math.sin(clock * .55); pivot.rotation.x = pitch + idle * .03 * Math.sin(clock * .8);
    scene.environmentRotation.y = idle * .5 * Math.sin(clock * .23); gemMat.uniforms.spin.value = clock * .12 * idle;

    /* the drop of gold: waits, then leads the line */
    const lead = cur ? built[cur] : null;
    if (fin >= 0) { const k = smooth(4.6, 5.8, fin) * (1 - smooth(6, 6.5, fin)); seed.visible = k > .01; seed.scale.setScalar(Math.max(.01, k)); seed.position.set(0, .42, 0); if (fin > 6) seed.position.lerpVectors(V(0, .42, 0), mark.d.path(0), smooth(5.8, 6.1, fin)); }
    else if (!lead || prog < .02) { const k = lead ? 1 - prog / .02 : 1; seed.visible = true; seed.scale.setScalar(k * (1 + idle * .1 * Math.sin(clock * 2.2))); if (lead) seed.position.copy(lead.J.strokes[0].path(0)).applyQuaternion(lead.g.quaternion).multiplyScalar(lead.J.scale).add(V(0, lead.J.y, 0)); else seed.position.set(0, -.1, 0); }
    else seed.visible = false;

    flash = Math.max(0, flash - dt / 1.5);
    if (lead && prog > .02 && prog < 1 && !next) { glint.position.copy(lead.strokes[0].tip()).applyQuaternion(lead.g.quaternion).multiplyScalar(lead.J.scale).add(V(0, lead.J.y, .1)); }
    if (lead && prog >= lead.J.gem.from) { glint.position.copy(lead.J.gem.pos).applyQuaternion(lead.g.quaternion).multiplyScalar(lead.J.scale).add(V(0, lead.J.y, .3)); }
    if (!lead) glint.position.set(0, -.1, .1);
    if (fin >= 0) glint.position.copy(dot.position).setZ(.3);
    const tipGlow = fin >= 0 ? 0 : lead ? (prog < lead.J.strokes[0].at[1] * .98 && !next ? .5 : 0) : .45 + .15 * Math.sin(clock * 2.2);
    glint.material.opacity = Math.max(tipGlow, Math.sin(Math.PI * Math.pow(flash, 1.6)) * .95); glint.scale.setScalar(.42 + flash * 2.6);

    if (cur === 'become') {
      pivot.updateMatrixWorld(); v.set(-.02, 0, 0).applyMatrix4(built.become.g.matrixWorld);
      const e = v.clone().add(V(1, 0, 0)).project(cam).x - v.clone().project(cam).x; v.project(cam);
      onVoid((v.x + 1) / 2, (1 - v.y) / 2, e / 2, prog >= 1 && !next && Math.abs(yaw) < .45);
    } else onVoid(0, 0, 0, false);

    R.render(scene, cam);
    if (on && !reduce) wake();
  }
  function wake() { if (!raf && (on || reduce)) raf = requestAnimationFrame(draw); }

  canvas.addEventListener('pointerdown', e => { drag = [e.clientX, e.clientY, yaw]; canvas.setPointerCapture(e.pointerId); });
  canvas.addEventListener('pointermove', e => { if (!drag) return; const y = drag[2] + (e.clientX - drag[0]) * .009; vyaw = y - yaw; yaw = y; if (e.pointerType === 'mouse') pitch = clamp((e.clientY - drag[1]) * .003, -.5, .5); wake(); });
  ['pointerup', 'pointercancel'].forEach(n => canvas.addEventListener(n, () => { drag = null; }));
  new ResizeObserver(size).observe(canvas); size();
  new IntersectionObserver(es => { on = es[0].isIntersecting && !document.hidden; last = performance.now(); wake(); }, { threshold: .02 }).observe(canvas);
  document.addEventListener('visibilitychange', () => { if (!document.hidden) { const r = canvas.getBoundingClientRect(); on = r.bottom > 0 && r.top < innerHeight; last = performance.now(); wake(); } else on = false; });

  /* for stills and checks */
  const still = (key, p, y = 0) => { if (fin >= 0) endFinale(); if (cur && cur !== key) pose(built[cur], 0); build(key); cur = key; next = null; prog = p; yaw = y; engrave(name); pose(built[key], p); onProgress(key, p); wake(); };
  const at = s => { if (fin < 0) finale(); fin = s - .001; if (s > 8.4) onMark(true); wake(); };
  const snap = (key) => { if (key === 'all') at(12.5); else still(key, 1); clock = 0; draw(performance.now()); return canvas.toDataURL('image/png'); };
  return { choose, engrave, finale, still, snap, at };
}
