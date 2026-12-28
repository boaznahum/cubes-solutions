// The realistic cube (#78): black cubies with round edges, raised tiles, soft light on every face that is seen. Measures and colours are those of the guide's realistic pictures
// (tools/bandaged-5x5/real3d_guide.py; only the tiles stand out less, so that a white one keeps its black edge on a white page), drawn live with WebGL, so that turns look the same. (After apps/beginner-3x3/src/render.js.)
// One hidden canvas draws for every cube on the page: a phone allows only a few WebGL canvases.
import { CELLS, PLACE, SPIN } from './cube.js';
import { PINK } from '../../shared/marks.js';

const PLASTIC = { Y: '#ece22e', W: '#f1f1ee', B: '#4d9fe0', G: '#22a045', R: '#c01f35', O: '#f97a14' }, BODY = '#0a0a0b', GREY = [150, 149, 143];
const MARK = { white: '#ffffff', red: '#e8112d', purple: '#a020f0', cyan: '#00b8e6', orange: PINK };
export const C30 = Math.cos(Math.PI / 6), OUT = 4.6;               // the hidden faces float this far out
const linear = c => { const v = c / 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }, rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const LIN = Object.fromEntries(Object.entries({ ...PLASTIC, body: BODY }).map(([k, h]) => [k, rgb(h).map(linear)])), FLAT = Object.fromEntries(Object.entries(MARK).map(([k, h]) => [k, rgb(h).map(c => c / 255)]));      // FLAT: without light
/** A colour that doesn't matter now: mixed with grey, still to be recognized. */
for (const [k, h] of Object.entries(PLASTIC)) LIN[k + 'pale'] = rgb(h).map((c, i) => linear(c * .3 + GREY[i] * .7));
LIN.grey = GREY.map(linear);                                       // a square that nobody has entered yet

const VERTEX = `#version 300 es
in vec3 at, normal; uniform mat3 turn, spin; uniform vec3 place; uniform vec4 view; out vec3 N, P;
void main() { vec3 p = turn * (place + spin * at); N = turn * spin * normal; P = p * .6;
  gl_Position = vec4((p.x - p.z) * ${C30} * view.x + view.z, (p.y - (p.x + p.z) * .5) * view.y + view.w, -(p.x + p.y + p.z) * .03, 1.); }`;
const PIXEL = `#version 300 es
precision highp float; in vec3 N, P; uniform vec4 colour; uniform float plain; out vec4 result;
const vec3 LAMP[3] = vec3[3](vec3(-2., 12., -2.), vec3(-3., 2., 12.), vec3(12., 2., -3.));
void main() {
  if (plain > .5) { result = vec4(colour.rgb * colour.a, colour.a); return; }
  vec3 n = normalize(N), eye = normalize(vec3(1.)), back = reflect(-eye, n), light = vec3(.9, .93, 1.) * .34, shine = vec3(0.);
  float edge = .045 + .75 * pow(1. - max(dot(n, eye), 0.), 5.);
  for (int i = 0; i < 3; i++) { vec3 to = LAMP[i] - P; float d = length(to); to /= d;
    light += .72 * max(dot(n, to), 0.) * 144. / (d * d + 12.);
    shine += smoothstep(.74, .985, dot(back, to)) * 2.6; }
  shine += vec3(.9, .93, 1.) * (.25 + .2 * back.y);
  vec3 c = colour.rgb * light + shine * edge;
  result = vec4(mix(c * 12.92, 1.055 * pow(max(c, 0.), vec3(1. / 2.4)) - .055, step(.0031308, c)), 1.) * colour.a; }`;

/** A box with round edges: h = half its size on each axis, r = the radius. */
function box(h, r) {
  const V = [], rows = h.map(x => { const l = [0, 1, 2].map(i => -x + r * i / 2); return [...l, ...l.map(v => -v).reverse()]; });
  const put = p => { const inner = p.map((v, i) => Math.max(-h[i] + r, Math.min(h[i] - r, v))), d = p.map((v, i) => v - inner[i]), l = Math.hypot(...d) || 1; V.push(...inner.map((v, i) => v + d[i] / l * r), ...d.map(v => v / l)); };
  for (let a = 0; a < 3; a++) for (const s of [-1, 1]) for (let i = 0; i < 5; i++) for (let j = 0; j < 5; j++) {
    const q = (u, v) => { const p = [0, 0, 0]; p[a] = s * h[a]; p[(a + 1) % 3] = rows[(a + 1) % 3][u]; p[(a + 2) % 3] = rows[(a + 2) % 3][v]; return p; };
    for (const [u, v] of [[i, j], [i + 1, j], [i + 1, j + 1], [i, j], [i + 1, j + 1], [i, j + 1]]) put(q(u, v));
  }
  return V;
}
/** The frame round a tile, for the outlines: from `inner` to `outer` further out than the tile's own half sizes. */
function frame([x, y], inner, outer) {
  const ring = (d, corner) => [[1, 1, 0], [-1, 1, 90], [-1, -1, 180], [1, -1, 270]].flatMap(([i, j, a]) => [0, 1, 2, 3, 4].map(k => { const t = (a + k * 22.5) * Math.PI / 180; return [i * (x + d - corner) + corner * Math.cos(t), j * (y + d - corner) + corner * Math.sin(t)]; }));
  const V = [], a = ring(inner, .03), b = ring(outer, .12), n = a.length;
  for (let i = 0; i < n; i++) { const j = (i + 1) % n; for (const p of [a[i], b[i], b[j], a[i], b[j], a[j]]) V.push(p[0], p[1], 0, 0, 0, 1); }
  return V;
}
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const ONE = [1, 0, 0, 0, 1, 0, 0, 0, 1];
function rotation(axis, angle) { const m = [...ONE], i = (axis + 1) % 3, j = (axis + 2) % 3, c = Math.cos(angle), s = Math.sin(angle); m[i * 3 + i] = c; m[i * 3 + j] = s; m[j * 3 + i] = -s; m[j * 3 + j] = c; return m; }

let shared = null;
class Scene {
  constructor() {
    this.el = document.createElement('canvas');
    const g = this.g = this.el.getContext('webgl2', { antialias: true, alpha: true, preserveDrawingBuffer: true });
    if (!g) throw new Error('no WebGL');
    this.el.addEventListener('webglcontextlost', () => document.dispatchEvent(new Event('picturelost')));
    const p = this.program = g.createProgram();
    for (const [t, s] of [[g.VERTEX_SHADER, VERTEX], [g.FRAGMENT_SHADER, PIXEL]]) { const x = g.createShader(t); g.shaderSource(x, s); g.compileShader(x); if (!g.getShaderParameter(x, g.COMPILE_STATUS)) throw new Error(g.getShaderInfoLog(x)); g.attachShader(p, x); }
    g.linkProgram(p); g.useProgram(p);
    this.u = Object.fromEntries(['turn', 'spin', 'place', 'view', 'colour', 'plain'].map(n => [n, g.getUniformLocation(p, n)]));
    this.mesh = {}; g.enable(g.DEPTH_TEST); g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA);
  }
  /** A shape is made when it is needed the first time. */
  shape(name, make) {
    if (this.mesh[name]) return this.mesh[name];
    const { g } = this, v = make(), a = g.createVertexArray(); g.bindVertexArray(a); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array(v), g.STATIC_DRAW);
    for (const [k, at] of [['at', 0], ['normal', 12]]) { const l = g.getAttribLocation(this.program, k); g.enableVertexAttribArray(l); g.vertexAttribPointer(l, 3, g.FLOAT, false, 24, at); }
    return (this.mesh[name] = [a, v.length / 6]);
  }
  put([a, n], colour, place, { spin = ONE, turn = ONE, alpha = 1, plain = 0 } = {}) {
    const { g, u } = this;
    g.uniformMatrix3fv(u.turn, false, turn); g.uniformMatrix3fv(u.spin, false, spin); g.uniform3fv(u.place, place);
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
/** One for the whole page. A phone may take it away while the page is in the background: then a new one. Null: it has none, or gives none at this moment (plain.js draws then). */
export function scene() {
  if (shared === false || shared && !shared.g.isContextLost()) return shared || null;
  const had = shared !== null; try { shared = new Scene(); } catch { if (!had) shared = false; return null; }
  return shared || null;
}

const PLACES = [...new Set(CELLS.map(id => PLACE[id].join()))].map(p => p.split(',').map(Number)), hidden = id => SPIN[id].some(v => v < 0);
/** A tile from the square a to b (or one square): its middle, its half sizes, its two directions. The tiles at the edge of a face are a little wider. */
function tile(a, b) {
  const n = SPIN[a], [p, q] = [PLACE[a], PLACE[b]], long = [0, 1, 2].find(i => p[i] !== q[i]), ax = long ?? [0, 1, 2].find(i => !n[i]), u = [0, 0, 0]; u[ax] = 1;
  const half = v => { const i = v.findIndex(x => x); return i === long ? .86 : Math.abs(p[i]) === 2 ? .4 : .36; };
  return { n, middle: p.map((v, i) => (v + q[i]) / 2), u, half: m => [half(u), half(cross(m, u))] };
}
const facing = (n, u) => [...u, ...cross(n, u), ...n], away = (p, n, k) => p.map((v, i) => v + n[i] * k);
function sticker(S, colour, a, b, out, how) {
  const t = tile(a, b), n = out ? t.n.map(v => -v) : t.n, h = t.half(n), thick = .0385;
  S.put(S.shape(`tile ${h} ${thick}`, () => box([...h, thick], .035)), colour, away(t.middle, t.n, out ? .5 + OUT - .0185 : .4885), { spin: facing(n, t.u), ...how });
}
/** The outline of a mark on one tile: white, and its colour on it. The orange one is on top. */
function outline(S, m, [a, b], out, how) {
  const t = tile(a, b), n = out ? t.n.map(v => -v) : t.n, h = t.half(n), spin = facing(n, t.u), high = .012 + .002 * ['red', 'purple', 'cyan', 'orange'].indexOf(m.colour), at = k => away(t.middle, t.n, out ? .5 + OUT - .057 - k : .527 + k);
  S.put(S.shape(`rim ${h}`, () => frame(h, -.1, .2)), FLAT.white, at(high - .001), { spin, plain: 1, alpha: m.alpha ?? 1, ...how });
  S.put(S.shape(`frame ${h}`, () => frame(h, -.04, .15)), FLAT[m.colour], at(high), { spin, plain: 1, alpha: m.alpha ?? 1, ...how });
}
/** The cube itself. tiles: [[a, b, its colour ('W', 'Wpale')]]; pairs: the two squares of each long tile, one block under it; marks: [{tiles: [[a, b]], colour, alpha, still}], still: it doesn't go with the layer; t: {axis, layers, angle} while a layer turns. */
export function solid(S, tiles, pairs, marks, t) {
  const spin = t && rotation(t.axis, t.angle), turnOf = p => (t && t.layers.includes(p[t.axis]) ? spin : ONE), axis = t ? t.axis : 1;
  const seen = (n, turn) => [0, 1, 2].reduce((s, i) => s + n[0] * turn[i] + n[1] * turn[3 + i] + n[2] * turn[6 + i], 0) > 1e-6;
  // the tiles first, then what is behind them: less to paint
  for (const [a, b, colour] of tiles) { const turn = turnOf(PLACE[a]); if (seen(SPIN[a], turn)) sticker(S, LIN[colour], a, b, false, { turn }); }
  const joined = new Set(pairs.flatMap(([a, b]) => [PLACE[a].join(), PLACE[b].join()])), seenAt = p => t || p.some(v => v === 2);
  for (const p of PLACES) if (seenAt(p) && !joined.has(p.join())) S.put(S.shape('cubie', () => box([.492, .492, .492], .07)), LIN.body, p, { turn: turnOf(p) });
  for (const [a, b] of pairs) { const [p, q] = [PLACE[a], PLACE[b]], i = [0, 1, 2].find(i => p[i] !== q[i]), h = [.492, .492, .492]; h[i] = .992; if (seenAt(p) || seenAt(q)) S.put(S.shape('block' + i, () => box(h, .07)), LIN.body, p.map((v, k) => (v + q[k]) / 2), { turn: turnOf(p) }); }
  for (let l = -2; l < 3; l++) { const h = [2.45, 2.45, 2.45], p = [0, 0, 0]; h[axis] = .49; p[axis] = l; S.put(S.shape('slab' + axis, () => box(h, .05)), LIN.body, p, { turn: turnOf(p) }); }
  for (const m of marks) for (const pair of m.tiles) { const turn = m.still ? ONE : turnOf(PLACE[pair[0]]); if (seen(SPIN[pair[0]], turn)) outline(S, m, pair, false, { turn }); }
}
/** The three hidden faces: plates that float beside the cube, seen from inside, as if through the cube. */
export function floating(S, tiles, marks) {
  for (const [a, b, colour] of tiles) if (hidden(a)) sticker(S, LIN[colour], a, b, true);
  for (const n of [[-1, 0, 0], [0, 0, -1], [0, -1, 0]]) S.put(S.shape('plate', () => box([2.5, 2.5, .06], .05)), LIN.body, n.map(v => v * (2.5 + OUT + .06)), { spin: facing(n.map(v => -v), n[1] ? [1, 0, 0] : [0, 1, 0]) });
  for (const m of marks) for (const pair of m.tiles) if (hidden(pair[0])) outline(S, m, pair, true);
}
