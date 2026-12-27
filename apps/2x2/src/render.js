// The realistic cube: black cubies with round edges, stickers a little inside them, soft light on every face that is seen. Measures, colours
// and lamps are those of the guide's pictures (tools/2x2/real3d_guide.py), drawn live with WebGL, so that turns look the same.
// One hidden canvas draws for every cube on the page: a phone allows only a few WebGL canvases.
import { CELLS, PLACE, SPIN } from './cube.js';

const PLASTIC = { Y: '#f2e01c', W: '#f1f1ee', B: '#2350c8', G: '#46b84a', R: '#c8202e', O: '#fb8a1c', grey: '#a9a7a1', body: '#070708' };
const MARK = { orange: '#ff8a10', cyan: '#00c3f5' };
const CUBIE = .485, STICKER = .39, CORNER = .07, ROUND = .08;
export const C30 = Math.cos(Math.PI / 6), HALF = 1, OUT = 2.75 * HALF / 1.5;              // half the cube; the hidden faces float this far out: as far as at the 3x3, seen from the size of the cube
const linear = h => [1, 3, 5].map(i => { const v = parseInt(h.slice(i, i + 2), 16) / 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; });
const LIN = Object.fromEntries(Object.entries({ ...PLASTIC, ...MARK }).map(([k, v]) => [k, linear(v)]));

const VERTEX = `#version 300 es
in vec3 at, normal; uniform mat3 turn, spin; uniform vec3 place, size; uniform vec4 view; out vec3 N, P;
void main() { vec3 p = turn * (place + spin * (at * size)); N = turn * spin * normal; P = p;
  gl_Position = vec4((p.x - p.z) * ${C30} * view.x + view.z, (p.y - (p.x + p.z) * .5) * view.y + view.w, -(p.x + p.y + p.z) * .03, 1.); }`;
const PIXEL = `#version 300 es
precision highp float; in vec3 N, P; uniform vec4 colour; uniform float plain; out vec4 result;
const vec3 LAMP[3] = vec3[3](vec3(-2., 12., -2.), vec3(-3., 2., 12.), vec3(12., 2., -3.));
void main() {
  if (plain > .5) { result = vec4(pow(colour.rgb, vec3(1. / 2.2)) * colour.a, colour.a); return; }
  vec3 n = normalize(N), eye = normalize(vec3(1.)), back = reflect(-eye, n), light = vec3(.9, .93, 1.) * .34, shine = vec3(0.);
  float edge = .045 + .75 * pow(1. - max(dot(n, eye), 0.), 5.);
  for (int i = 0; i < 3; i++) { vec3 to = LAMP[i] - P; float d = length(to); to /= d;
    light += .84 * max(dot(n, to), 0.) * 144. / (d * d + 12.);
    shine += smoothstep(.74, .985, dot(back, to)) * 2.6; }
  shine += vec3(.9, .93, 1.) * (.25 + .2 * back.y);
  vec3 c = colour.rgb * light + shine * edge;
  result = vec4(mix(c * 12.92, 1.055 * pow(max(c, 0.), vec3(1. / 2.4)) - .055, step(.0031308, c)), 1.) * colour.a; }`;

/** A box from -1 to 1 whose edges are round: h = half its size, r = the radius. Positions are already in units of the cubie. */
function box(h, r) {
  const V = [], line = [0, 1, 2, 3, 4].map(i => -1 + (i / 4) * (r / Math.max(...h))), rows = [...line, ...line.map(v => -v).reverse()];
  const put = q => { const p = q.map((v, i) => v * h[i]), inner = p.map((v, i) => Math.max(-h[i] + r, Math.min(h[i] - r, v))), d = p.map((v, i) => v - inner[i]), l = Math.hypot(...d) || 1; V.push(...inner.map((v, i) => v + d[i] / l * r), ...d.map(v => v / l)); };
  for (let a = 0; a < 3; a++) for (const s of [-1, 1]) for (let i = 0; i < rows.length - 1; i++) for (let j = 0; j < rows.length - 1; j++) {
    const q = (u, v) => { const p = [0, 0, 0]; p[a] = s; p[(a + 1) % 3] = rows[u]; p[(a + 2) % 3] = rows[v]; return p; };
    for (const [u, v] of [[i, j], [i + 1, j], [i + 1, j + 1], [i, j], [i + 1, j + 1], [i, j + 1]]) put(q(u, v));
  }
  return V;
}
const ringAt = (half, corner) => [[1, 1, 0], [-1, 1, 90], [-1, -1, 180], [1, -1, 270]].flatMap(([x, y, a]) => [...Array(7).keys()].map(k => { const t = (a + k * 15) * Math.PI / 180; return [x * (half - corner) + corner * Math.cos(t), y * (half - corner) + corner * Math.sin(t), Math.cos(t), Math.sin(t)]; }));
/** A sticker that lies on z = 0 and looks to z: flat, its rim a little round. */
function sticker() {
  const V = [], top = ringAt(STICKER - .012, CORNER - .012), rim = ringAt(STICKER, CORNER), n = top.length, H = .014;
  for (let i = 0; i < n; i++) {
    const a = top[i], b = top[(i + 1) % n], c = rim[i], d = rim[(i + 1) % n];
    V.push(0, 0, H, 0, 0, 1, a[0], a[1], H, 0, 0, 1, b[0], b[1], H, 0, 0, 1);
    const T = p => [p[0], p[1], H, p[2] * .3, p[3] * .3, .95], L = p => [p[0], p[1], -.02, p[2] * .9, p[3] * .9, .4];
    for (const p of [T(a), L(c), L(d), T(a), L(d), T(b)]) V.push(...p);
  }
  return V;
}
/** The frame round a sticker, for the outlines. */
function frame(inner, outer) {
  const V = [], a = ringAt(inner, .06), b = ringAt(outer, .07), n = a.length;
  for (let i = 0; i < n; i++) { const j = (i + 1) % n; for (const p of [a[i], b[i], b[j], a[i], b[j], a[j]]) V.push(p[0], p[1], .032, 0, 0, 1); }
  return V;
}
/** The matrix (column by column) that turns z to this direction. */
const facing = n => { const u = n[1] ? [1, 0, 0] : [0, 1, 0], v = [n[1] * u[2] - n[2] * u[1], n[2] * u[0] - n[0] * u[2], n[0] * u[1] - n[1] * u[0]]; return [...u, ...v, ...n]; };
const ONE = [1, 0, 0, 0, 1, 0, 0, 0, 1];
function rotation(axis, angle) { const m = [...ONE], i = (axis + 1) % 3, j = (axis + 2) % 3, c = Math.cos(angle), s = Math.sin(angle); m[i * 3 + i] = c; m[i * 3 + j] = s; m[j * 3 + i] = -s; m[j * 3 + j] = c; return m; }

let shared = null;
class Scene {
  constructor() {
    this.el = document.createElement('canvas');
    this.el.addEventListener('webglcontextlost', () => document.dispatchEvent(new Event('picturelost')));
    const g = this.g = this.el.getContext('webgl2', { antialias: true, alpha: true, preserveDrawingBuffer: true });
    if (!g) throw new Error("This browser can't draw the cube (no WebGL).");
    const p = g.createProgram();
    for (const [t, s] of [[g.VERTEX_SHADER, VERTEX], [g.FRAGMENT_SHADER, PIXEL]]) { const x = g.createShader(t); g.shaderSource(x, s); g.compileShader(x); if (!g.getShaderParameter(x, g.COMPILE_STATUS)) throw new Error(g.getShaderInfoLog(x)); g.attachShader(p, x); }
    g.linkProgram(p); g.useProgram(p);
    this.u = Object.fromEntries(['turn', 'spin', 'place', 'size', 'view', 'colour', 'plain'].map(n => [n, g.getUniformLocation(p, n)]));
    this.mesh = {};
    const h = CUBIE;
    for (const [n, v] of Object.entries({ cubie: box([h, h, h], ROUND), slab0: box([.5, HALF - .05, HALF - .05], .05), slab1: box([HALF - .05, .5, HALF - .05], .05), slab2: box([HALF - .05, HALF - .05, .5], .05), plate: box([HALF, HALF, .07], .06), sticker: sticker(), frame: frame(.4, .505) })) {
      const a = g.createVertexArray(); g.bindVertexArray(a); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array(v), g.STATIC_DRAW);
      for (const [k, at] of [['at', 0], ['normal', 12]]) { const l = g.getAttribLocation(p, k); g.enableVertexAttribArray(l); g.vertexAttribPointer(l, 3, g.FLOAT, false, 24, at); }
      this.mesh[n] = [a, v.length / 6];
    }
    g.enable(g.DEPTH_TEST); g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA);
  }
  put(mesh, colour, place, { spin = ONE, turn = ONE, alpha = 1, plain = 0 } = {}) {
    const { g, u } = this, [a, n] = this.mesh[mesh];
    g.uniformMatrix3fv(u.turn, false, turn); g.uniformMatrix3fv(u.spin, false, spin); g.uniform3fv(u.place, place); g.uniform3f(u.size, 1, 1, 1);
    g.uniform4f(u.colour, ...colour, alpha); g.uniform1f(u.plain, plain); g.bindVertexArray(a); g.drawArrays(g.TRIANGLES, 0, n);
  }
  /** s: pixels for one unit; [ox, oy]: where the middle of the cube is. */
  start(w, h, s, ox, oy) {
    const { g } = this;
    if (this.el.width < w || this.el.height < h) { this.el.width = Math.max(w, this.el.width); this.el.height = Math.max(h, this.el.height); }
    g.viewport(0, this.el.height - h, w, h); g.clearColor(0, 0, 0, 0); g.clear(g.COLOR_BUFFER_BIT | g.DEPTH_BUFFER_BIT);
    g.uniform4f(this.u.view, 2 * s / w, 2 * s / h, 2 * ox / w - 1, 1 - 2 * oy / h);
  }
}
/** One for the whole page. A phone may take it away while the page is in the background: then a new one (Boaz, issue 100). Null: there is none now, ask again later. A browser that never had one: an error. */
export function scene() {
  if (shared && !shared.g.isContextLost()) return shared;
  try { return shared = new Scene(); } catch (e) { if (!shared) throw e; return null; }
}

/** The cube itself. shown(id) = the letter of its colour or 'grey'; marks: [{ids, colour, alpha, still}], still: it doesn't go with the layer; t: {axis, layers, angle} while a layer turns. */
export function solid(S, shown, marks, t) {
  const turnOf = p => (t && t.layers.includes(p[t.axis]) ? rotation(t.axis, t.angle) : ONE), axis = t ? t.axis : 1;
  for (const l of [-.5, .5]) { const p = [0, 0, 0]; p[axis] = l * .9; const q = [0, 0, 0]; q[axis] = l; S.put('slab' + axis, LIN.body, p, { turn: turnOf(q) }); }
  for (const p of new Set(CELLS.map(id => PLACE[id].join()))) { const at = p.split(',').map(Number); S.put('cubie', LIN.body, at, { turn: turnOf(at) }); }
  for (const id of CELLS) S.put('sticker', LIN[shown(id)], PLACE[id].map((v, i) => v + SPIN[id][i] * CUBIE), { spin: facing(SPIN[id]), turn: turnOf(PLACE[id]) });
  for (const m of marks) for (const id of m.ids) S.put('frame', LIN[m.colour], PLACE[id].map((v, i) => v + SPIN[id][i] * CUBIE), { spin: facing(SPIN[id]), turn: m.still ? ONE : turnOf(PLACE[id]), alpha: m.alpha ?? 1, plain: 1 });
}
/** The three hidden faces: plates that float beside the cube, seen from inside, as if through the cube. */
export function floating(S, shown, marks) {
  for (const n of [[-1, 0, 0], [0, 0, -1], [0, -1, 0]]) S.put('plate', LIN.body, n.map(v => v * (HALF + OUT)), { spin: facing(n.map(v => -v)) });
  const hidden = id => SPIN[id].some(v => v < 0), at = (id, k) => PLACE[id].map((v, i) => (SPIN[id][i] ? SPIN[id][i] * (HALF + OUT - k) : v)), spin = id => facing(SPIN[id].map(v => -v));
  for (const id of CELLS) if (hidden(id)) S.put('sticker', LIN[shown(id)], at(id, .07), { spin: spin(id) });
  for (const m of marks) for (const id of m.ids) if (hidden(id)) S.put('frame', LIN[m.colour], at(id, .07), { spin: spin(id), alpha: m.alpha ?? 1, plain: 1 });
}
