// The realistic Skewb: coloured pieces with round edges and dark gaps between them, soft light on every face that is seen; drawn live with WebGL.
// It is held as in the guide's pictures: the front is the big face, the top and the right are seen too. The three hidden faces float beside it.
// One hidden canvas draws for every Skewb on the page: a phone allows only a few WebGL canvases.
import { AXIS, CELLS, CORNERS, FACES, PLACE, SPIN, inTurn, placeOf, spun } from './cube.js';

const PLASTIC = { Y: '#f4df10', W: '#e3e4e0', B: '#2f7fd6', G: '#2fa84f', R: '#cf2430', O: '#fb7f14', grey: '#a5a39d', body: '#0b0b0d' };
const MARK = { orange: '#ff8a10', cyan: '#00c3f5' };
const R0 = .062, GAP = .012;                                    // the Skewb goes from -1 to 1
const linear = h => [1, 3, 5].map(i => { const v = parseInt(h.slice(i, i + 2), 16) / 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; });
const LIN = Object.fromEntries(Object.entries({ ...PLASTIC, ...MARK }).map(([k, v]) => [k, linear(v)]));
const dot = (a, b) => a.reduce((s, v, i) => s + v * b[i], 0), cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], unit = v => { const l = Math.hypot(...v) || 1; return v.map(x => x / l); };

/** Where we look from: the directions to the right, up, and to the eye. As in guides/skewb/figures.py. */
function camera(pitch, yaw = 28) {
  const [y, p] = [yaw, pitch].map(v => v * Math.PI / 180), eye = [Math.sin(y) * Math.cos(p), Math.sin(p), Math.cos(y) * Math.cos(p)], right = unit([eye[2], 0, -eye[0]]);
  return { right, up: cross(eye, right), eye };
}
const CAM = camera(22), LOW = camera(44);                          // the floating bottom lies more open than the Skewb itself, or it would be a thin strip
/** Where the middle of each floating face is on the picture. */
export const FLOAT = { L: [-2.13, .42], B: [2.42, 1.02], D: [0, -2.62] };
/** A point in space -> on the picture; of a floating face, if its letter is given. */
export const onPicture = (p, face) => { const c = face === 'D' ? LOW : CAM, m = face ? FLOAT[face] : [0, 0], q = face ? p.map((v, i) => (AXIS[face][i] ? 0 : v)) : p; return [m[0] + dot(c.right, q), m[1] + dot(c.up, q)]; };

const VERTEX = `#version 300 es
in vec3 at, normal; uniform mat3 turn, spin, cam; uniform vec3 place; uniform vec4 view; uniform vec2 shift; out vec3 N, P;
void main() { vec3 p = turn * (place + spin * at); N = turn * spin * normal; P = p; vec3 q = p * cam;
  gl_Position = vec4((q.x + shift.x) * view.x + view.z, (q.y + shift.y) * view.y + view.w, -q.z * .1, 1.); }`;
const PIXEL = `#version 300 es
precision highp float; in vec3 N, P; uniform vec4 colour; uniform float plain; uniform vec3 eye; out vec4 result;
const vec3 LAMP[3] = vec3[3](vec3(-3., 9., 1.), vec3(-3., 3., 9.), vec3(9., 3., 3.));
void main() {
  if (plain > .5) { result = vec4(pow(colour.rgb, vec3(1. / 2.2)) * colour.a, colour.a); return; }
  vec3 n = normalize(N), back = reflect(-eye, n), light = vec3(.9, .93, 1.) * .3, shine = vec3(0.);
  float edge = .04 + .7 * pow(1. - max(dot(n, eye), 0.), 5.);
  for (int i = 0; i < 3; i++) { vec3 to = LAMP[i] - P; float d = length(to); to /= d;
    light += .62 * max(dot(n, to), 0.) * 90. / (d * d + 12.);
    shine += smoothstep(.8, .99, dot(back, to)) * 2.2; }
  shine += vec3(.9, .93, 1.) * (.22 + .18 * back.y);
  vec3 c = (colour.rgb * light + shine * edge) * mix(.2, 1., smoothstep(0., .42, dot(n, eye)));      // a dark rim: a white piece must be seen on a white page
  result = vec4(mix(c * 12.92, 1.055 * pow(max(c, 0.), vec3(1. / 2.4)) - .055, step(.0031308, c)), 1.) * colour.a; }`;

/** A piece with round edges, from its planes {n, d, out}: triangles for the outer face 0 alone (cap), and for its cut faces (body). Each face has its half of every round edge. */
function rounded(planes, ROUND = R0) {
  const P = planes.map(p => ({ ...p, n: unit(p.n) })), spots = [];
  for (let i = 0; i < P.length; i++) for (let j = 0; j < i; j++) for (let k = 0; k < j; k++) {
    const [a, b, c] = [P[i], P[j], P[k]], det = dot(a.n, cross(b.n, c.n)); if (Math.abs(det) < 1e-6) continue;
    const l = [cross(b.n, c.n), cross(c.n, a.n), cross(a.n, b.n)], h = [a, b, c].map(p => p.d - ROUND), v = [0, 1, 2].map(x => l.reduce((s, q, m) => s + q[x] * h[m], 0) / det);
    if (P.some(p => dot(p.n, v) > p.d - ROUND + 1e-6) || spots.some(s => Math.hypot(...s.v.map((x, m) => x - v[m])) < 1e-5)) continue;
    spots.push({ v, on: P.flatMap((p, m) => (Math.abs(dot(p.n, v) - p.d + ROUND) < 1e-5 ? [m] : [])) });
  }
  const cap = [], body = [], K = 4;
  P.forEach((p, i) => {
    if (p.out && i) return;
    const V = p.out ? cap : body, put = (v, n) => { const u = unit(n); V.push(...v.map((x, m) => x + u[m] * ROUND), ...u); }, u = unit(cross(p.n, Math.abs(p.n[0]) < .9 ? [1, 0, 0] : [0, 1, 0])), w = cross(p.n, u);
    const mine = spots.filter(s => s.on.includes(i)), mid = [0, 1, 2].map(x => mine.reduce((s, q) => s + q.v[x], 0) / mine.length), turn = s => { const q = s.v.map((x, m) => x - mid[m]); return Math.atan2(dot(q, w), dot(q, u)); };
    mine.sort((a, b) => turn(a) - turn(b));
    const half = j => unit(p.n.map((x, m) => x + P[j].n[m])), mix = (a, b, t) => a.map((x, m) => x + (b[m] - x) * t), next = mine.map((a, k) => { const b = mine[(k + 1) % mine.length]; return a.on.find(j => j !== i && b.on.includes(j)); });
    mine.forEach((a, k) => {
      const b = mine[(k + 1) % mine.length], to = half(next[k]), from = half(next[(k + mine.length - 1) % mine.length]), top = unit(a.on.reduce((s, j) => s.map((x, m) => x + P[j].n[m]), [0, 0, 0]));
      put(mid, p.n); put(a.v, p.n); put(b.v, p.n);
      for (let t = 0; t < K; t++) { const n0 = mix(p.n, to, t / K), n1 = mix(p.n, to, (t + 1) / K); for (const [v, n] of [[a.v, n0], [a.v, n1], [b.v, n1], [a.v, n0], [b.v, n1], [b.v, n0]]) put(v, n); }
      const g = (s, t) => mix(mix(p.n, from, s), mix(to, top, s), t);
      for (let s = 0; s < K; s++) for (let t = 0; t < K; t++) for (const [x, y] of [[s, t], [s + 1, t], [s + 1, t + 1], [s, t], [s + 1, t + 1], [s, t + 1]]) put(a.v, g(x / K, y / K));
    });
  });
  return { cap, body, planes };
}
// The two kinds of pieces, held with their coloured face to the right (x). A corner is at (1, 1, 1).
const cut = n => ({ n, d: -GAP });
const CORNER = rounded([{ n: [1, 0, 0], d: 1, out: true }, { n: [0, 1, 0], d: 1, out: true }, { n: [0, 0, 1], d: 1, out: true }, cut([-1, -1, 1]), cut([-1, 1, -1]), cut([1, -1, -1])]);
// inside each piece a dark one with sharp edges and no gaps: nothing is seen through the gaps
const dark = piece => rounded(piece.planes.map(p => ({ n: p.n, d: p.out ? .9 : 0 })), .004).body;
const CENTRE = rounded([{ n: [1, 0, 0], d: 1, out: true }, cut([-1, 1, 1]), cut([-1, 1, -1]), cut([-1, -1, 1]), cut([-1, -1, -1])]);
const TRIANGLE = [[1, 1], [0, 1], [1, 0]], DIAMOND = [[1, 0], [0, 1], [-1, 0], [0, -1]];
/** The outline of a square of this shape: a band with round corners, a little above it. */
function frame(shape, wide = .05, in_ = .05) {
  const V = [], X = 1.006, mid = [0, 1].map(i => shape.reduce((s, p) => s + p[i], 0) / shape.length), n = shape.length, put = (y, z) => V.push(X, y, z, 1, 0, 0);
  const lines = shape.map((a, k) => { const b = shape[(k + 1) % n], d = unit([b[0] - a[0], b[1] - a[1]]); let s = [-d[1], d[0]]; if (dot(s, [mid[0] - a[0], mid[1] - a[1]]) < 0) s = s.map(v => -v); return { d, s, c: dot(s, a) + in_ }; });
  const path = lines.map((l, k) => { const o = lines[(k + n - 1) % n], det = l.s[0] * o.s[1] - l.s[1] * o.s[0]; return [(l.c * o.s[1] - o.c * l.s[1]) / det, (l.s[0] * o.c - o.s[0] * l.c) / det]; });
  path.forEach((a, k) => {
    const b = path[(k + 1) % n], { s } = lines[k], q = [[a, 1], [b, 1], [b, -1], [a, 1], [b, -1], [a, -1]]; for (const [p, w] of q) put(p[0] + s[0] * wide * w, p[1] + s[1] * wide * w);
    for (let t = 0; t < 16; t++) { put(...a); for (const m of [t, t + 1]) put(a[0] + wide * Math.cos(m * Math.PI / 8), a[1] + wide * Math.sin(m * Math.PI / 8)); }
  });
  return V;
}
const plate = () => { const V = []; for (const [y, z] of [[-1, -1], [1, -1], [1, 1], [-1, -1], [1, 1], [-1, 1]]) V.push(.93, y * 1.03, z * 1.03, 1, 0, 0); return V; };

/** The matrix (column by column) that brings a piece from its first place to the place of this square. */
const POSE = Object.fromEntries(CELLS.map(id => {
  const n = SPIN[id], rest = id.length === 1 ? null : PLACE[id].map((v, i) => v - n[i]);
  let u = rest ? rest.map((v, i) => (i === rest.findIndex(x => x) ? v : 0)) : n[1] ? [1, 0, 0] : [0, 1, 0], v = rest ? rest.map((x, i) => x - u[i]) : cross(n, u);
  if (dot(cross(n, u), v) < 0) [u, v] = [v, u];
  return [id, [n, u, v]];
}));
const ONE = [1, 0, 0, 0, 1, 0, 0, 0, 1], matrix = id => POSE[id].flat(), smaller = (m, id) => m.map((v, i) => (AXIS[id[0]][i % 3] ? v : v * .82)), inside = id => [POSE[id][0].map(v => -v), ...POSE[id].slice(1)].flat();
const HIDDEN = ['L', 'B', 'D'];

let shared = null;
class Scene {
  constructor() {
    this.el = document.createElement('canvas');
    this.el.addEventListener('webglcontextlost', () => document.dispatchEvent(new Event('picturelost')));
    const g = this.g = this.el.getContext('webgl2', { antialias: true, alpha: true, preserveDrawingBuffer: true });
    if (!g) throw new Error("This browser can't draw the Skewb (no WebGL).");
    const p = g.createProgram();
    for (const [t, s] of [[g.VERTEX_SHADER, VERTEX], [g.FRAGMENT_SHADER, PIXEL]]) { const x = g.createShader(t); g.shaderSource(x, s); g.compileShader(x); if (!g.getShaderParameter(x, g.COMPILE_STATUS)) throw new Error(g.getShaderInfoLog(x)); g.attachShader(p, x); }
    g.linkProgram(p); g.useProgram(p);
    this.u = Object.fromEntries(['turn', 'spin', 'cam', 'place', 'view', 'shift', 'colour', 'plain', 'eye'].map(n => [n, g.getUniformLocation(p, n)]));
    this.mesh = {};
    for (const [n, v] of Object.entries({ corner: CORNER.cap, cornerBody: CORNER.body, centre: CENTRE.cap, centreBody: CENTRE.body, cornerFrame: frame(TRIANGLE), centreFrame: frame(DIAMOND), cornerCore: dark(CORNER), centreCore: dark(CENTRE), plate: plate() })) {
      const a = g.createVertexArray(); g.bindVertexArray(a); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array(v), g.STATIC_DRAW);
      for (const [k, at] of [['at', 0], ['normal', 12]]) { const l = g.getAttribLocation(p, k); g.enableVertexAttribArray(l); g.vertexAttribPointer(l, 3, g.FLOAT, false, 24, at); }
      this.mesh[n] = [a, v.length / 6];
    }
    g.enable(g.DEPTH_TEST); g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA);
  }
  put(mesh, colour, { spin = ONE, turn = ONE, place = [0, 0, 0], alpha = 1, plain = 0 } = {}) {
    const { g, u } = this, [a, n] = this.mesh[mesh];
    g.uniformMatrix3fv(u.turn, false, turn); g.uniformMatrix3fv(u.spin, false, spin); g.uniform3fv(u.place, place);
    g.uniform4f(u.colour, ...colour, alpha); g.uniform1f(u.plain, plain); g.bindVertexArray(a); g.drawArrays(g.TRIANGLES, 0, n);
  }
  /** Which way we look, and where its middle is on the picture. */
  look(c, at = [0, 0]) { const { g, u } = this; g.uniformMatrix3fv(u.cam, false, [...c.right, ...c.up, ...c.eye]); g.uniform3fv(u.eye, c.eye); g.uniform2f(u.shift, ...at); }
  /** s: pixels for one unit; [ox, oy]: where the middle of the Skewb is. */
  start(w, h, s, ox, oy) {
    const { g } = this;
    if (this.el.width < w || this.el.height < h) { this.el.width = Math.max(w, this.el.width); this.el.height = Math.max(h, this.el.height); }
    g.viewport(0, this.el.height - h, w, h); g.clearColor(0, 0, 0, 0); g.clear(g.COLOR_BUFFER_BIT | g.DEPTH_BUFFER_BIT);
    g.uniform4f(this.u.view, 2 * s / w, 2 * s / h, 2 * ox / w - 1, 1 - 2 * oy / h);
  }
}
/** One for the whole page. A phone may take it away while the page is in the background: then a new one (issue 100). Null: there is none now, ask again later. A browser that never had one: an error. */
export function scene() {
  if (shared && !shared.g.isContextLost()) return shared;
  try { return shared = new Scene(); } catch (e) { if (!shared) throw e; return null; }
}
const kind = id => (id.length === 1 ? 'centre' : 'corner');
/** The Skewb itself. shown(id) = the letter of its colour or 'grey'; marks: [{ids, colour, alpha, still}], still: it doesn't go with the turn; t: {move: spec(), f} while a move goes on. */
export function solid(S, shown, marks, t) {
  const turned = t ? [0, 1, 2].flatMap(i => spun(t.move, [0, 1, 2].map(j => +(i === j)), t.f)) : ONE, turnOf = id => (t && inTurn(t.move, placeOf(id)) ? turned : ONE);
  S.look(CAM);
  for (const at of [...CORNERS, ...FACES]) { const id = at.length === 1 ? at : at[0] + at; for (const m of ['Core', 'Body']) S.put(kind(id) + m, LIN.body, { spin: matrix(id), turn: turnOf(id) }); }
  for (const id of CELLS) S.put(kind(id), LIN[shown(id)], { spin: matrix(id), turn: turnOf(id) });
  for (const m of marks) for (const id of m.ids) if (t || !HIDDEN.includes(id[0])) S.put(kind(id) + 'Frame', LIN[m.colour], { spin: m.inner ? smaller(matrix(id), id) : matrix(id), turn: m.still ? ONE : turnOf(id), alpha: m.alpha ?? 1, plain: 1 });
}
/** The three hidden faces float beside the Skewb, seen from inside, as if through it. */
export function floating(S, shown, marks) {
  for (const f of HIDDEN) {
    const place = AXIS[f].map(v => v * 1), mine = CELLS.filter(id => id[0] === f);                        // the face goes through the middle, so that its place on the picture is FLOAT
    S.look(f === 'D' ? LOW : CAM, FLOAT[f]);
    S.put('plate', LIN.body, { spin: inside(f), place });
    for (const id of mine) S.put(kind(id), LIN[shown(id)], { spin: inside(id), place });
    for (const m of marks) for (const id of m.ids) if (id[0] === f) S.put(kind(id) + 'Frame', LIN[m.colour], { spin: inside(id), place, alpha: m.alpha ?? 1, plain: 1 });
  }
}
