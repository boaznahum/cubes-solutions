// The realistic cube: the real one of the photos, coloured plastic to the edge, without stickers or black border, a big round at the middle of
// each side and in the hole a screw. The numbers are those of the guide's pictures (look.js), drawn live with WebGL, so that turns look the same.
// One hidden canvas draws for every cube on the page: a phone allows only a few WebGL canvases.
import { PLACE, PLACES, SPIN, squares } from './cube.js';
import { LOOK } from './look.js';
import { PINK, RIM_WHITE } from '../../shared/marks.js';

const { round: R, gap: GAP, outer_edge: EDGE, inner_edge: INNER, cap: CAP, screw: SCREW, colours: C } = LOOK;
const PLASTIC = { Y: C.yellow, W: C.white, B: C.blue, G: C.green, R: C.red, O: C.orange, grey: C.grey, inside: LOOK.inside, screw: SCREW.colour, slot: '#4b4842', rim: LOOK.rim };
const MARK = { orange: PINK, cyan: '#00c3f5', line: '#1b1b19', edge: RIM_WHITE };
const THICK = .12, RIM = .009;                                                      // a floating face; the fine line round everything, so that white shows on a white page
export const C30 = Math.cos(Math.PI / 6), HALF = 1, OUT = 2.75 * HALF / 1.5;              // half the cube; the hidden faces float this far out: as far as at the 3x3, seen from the size of the cube
const linear = h => [1, 3, 5].map(i => { const v = parseInt(h.slice(i, i + 2), 16) / 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; });
const LIN = Object.fromEntries(Object.entries({ ...PLASTIC, ...MARK }).map(([k, v]) => [k, linear(v)]));

const VERTEX = `#version 300 es
in vec3 at, normal; uniform mat3 turn, spin; uniform vec3 place; uniform float grow; uniform vec4 view; out vec3 N, P, L, M;
void main() { vec3 p = turn * (place + spin * (at + normal * grow)); N = turn * spin * normal; P = p; L = at; M = normal;
  gl_Position = vec4((p.x - p.z) * ${C30} * view.x + view.z, (p.y - (p.x + p.z) * .5) * view.y + view.w, -(p.x + p.y + p.z) * .03, 1.); }`;
const PIXEL = `#version 300 es
precision highp float; in vec3 N, P, L, M; uniform mat3 sides; uniform vec4 colour; uniform float kind; out vec4 result;
const vec3 LAMP[3] = vec3[3](vec3(-2., 12., -2.), vec3(-3., 2., 12.), vec3(12., 2., -3.));
void main() {
  if (kind > 1.5) { result = vec4(pow(colour.rgb, vec3(1. / 2.2)) * colour.a, colour.a); return; }
  vec3 base = colour.rgb; float dark = 1.;
  if (kind > .5) {                                                                  // a piece: each side its own colour to the edge, dark further inside; the light gets less in the gaps and in the hole
    vec3 e = L - max(L.yzx, L.zxy), w = clamp(e / max(fwidth(e), 1e-5) + .5, 0., 1.); w /= max(w.x + w.y + w.z, 1e-5);
    float top = max(L.x, max(L.y, L.z)), deep = 1. - top;
    base = mix(colour.rgb, sides * w, smoothstep(-.5, .5, (top - ${1 - CAP}) / max(fwidth(top), 1e-5)));
    dark = mix(1., .16, clamp(-min(M.x, min(M.y, M.z)) * 1.4, 0., 1.) * (1. - exp(-deep * 14.)));
  }
  if (kind > .2) dark *= mix(.42, 1., smoothstep(${GAP / 2}, ${INNER}, min(L.x, min(L.y, L.z))));      // where two pieces meet: a soft line, darker than their colour
  vec3 n = normalize(N), eye = normalize(vec3(1.)), back = reflect(-eye, n), light = vec3(.9, .93, 1.) * .34, shine = vec3(0.);
  float edge = .055 + .5 * pow(1. - max(dot(n, eye), 0.), 5.);
  for (int i = 0; i < 3; i++) { vec3 to = LAMP[i] - P; float d = length(to); to /= d;
    light += .7 * max(dot(n, to), 0.) * 144. / (d * d + 12.);
    shine += smoothstep(.6, 1., dot(back, to)) * 1.7; }
  shine += vec3(.9, .93, 1.) * (.25 + .2 * back.y);
  vec3 c = (base * light + shine * edge) * dark;
  result = vec4(mix(c * 12.92, 1.055 * pow(max(c, 0.), vec3(1. / 2.4)) - .055, step(.0031308, c)), 1.) * colour.a; }`;

// ---- the shape of a piece, as in tools/2x2/cube3d.py: how far a point is from its surface (below 0: inside). The piece is the one from 0 to 1 in each direction; the others are its mirror images.
/** Where two surfaces meet, an edge rounded by r. */
const joined = (a, b, r) => Math.min(Math.max(a, b), -r) + Math.hypot(Math.max(a + r, 0), Math.max(b + r, 0));
/** A side seen straight on: a square, the big round at the middle of the cube's side, small ones elsewhere. */
function outline(a, b) {
  const lo = GAP / 2, x = Math.max(a - 1, lo - a), y = Math.max(b - 1, lo - b), far = a > .5, up = b > .5, r = far && up ? EDGE : far || up ? INNER : R;
  return x + r > 0 && y + r > 0 ? Math.hypot(x + r, y + r) - r : Math.max(x, y);
}
const slab = (t, lo) => Math.max(t - 1, lo - t);
const piece = (x, y, z) => Math.max(joined(outline(x, y), slab(z, GAP / 2), INNER), joined(outline(y, z), slab(x, GAP / 2), INNER), joined(outline(x, z), slab(y, GAP / 2), INNER));
const plate = (x, y, z) => joined(outline(x, y), slab(z, 1 - THICK), INNER);
const FINE = [0, .006, .014, .024, .045, .08, .115, .15, .185, .22, .25, .28, .9, .925, .95, .97, .98, .99, 1], COARSE = [0, .012, .03, .08, .14, .2, .28, .9, .955, .985, 1];
/** The net of such a shape. It has no hollows, so each point is found on a straight line from its middle. low: where it begins in z. */
function net(far, line, low = 0) {
  const n = line.length;
  const mid = [.5, .5, (1 + low) / 2], half = [.5, .5, (1 - low) / 2], V = [], e = 1e-3;
  for (let a = 0; a < 3; a++) for (const s of [0, 1]) {
    const grid = line.map(u => line.map(v => {
      const way = [0, 0, 0]; way[a] = 2 * s - 1; way[(a + 1) % 3] = 2 * u - 1; way[(a + 2) % 3] = 2 * v - 1;
      let lo = 0, hi = 1.05;
      for (let i = 0; i < 18; i++) { const t = (lo + hi) / 2; if (far(...way.map((w, k) => mid[k] + w * half[k] * t)) < 0) lo = t; else hi = t; }
      const p = way.map((w, k) => mid[k] + w * half[k] * lo), m = [0, 1, 2].map(k => { const q = [...p], o = [...p]; q[k] += e; o[k] -= e; return far(...q) - far(...o); }), l = Math.hypot(...m) || 1;
      return [...p, ...m.map(v => v / l)];
    }));
    for (let i = 0; i < n - 1; i++) for (let j = 0; j < n - 1; j++) for (const [k, l] of [[i, j], [i + 1, j], [i + 1, j + 1], [i, j], [i + 1, j + 1], [i, j + 1]]) V.push(...grid[k][l]);
  }
  return V;
}
/** The outline of a square between two lines, d inside it (below 0: outside); it follows the big round. */
function frame(from, to, up) {
  const at = d => [[0, 0, R, 180], [1, 0, .05, 270], [1, 1, EDGE, 0], [0, 1, .05, 90]].flatMap(([a, b, r, t0]) => { const q = Math.max(r - d, .012), lo = d + q; return Array.from({ length: 13 }, (_, i) => { const t = (t0 + i * 7.5) * Math.PI / 180; return [(a ? 1 - lo : lo) + q * Math.cos(t), (b ? 1 - lo : lo) + q * Math.sin(t)]; }); });
  const V = [], a = at(from), b = at(to), n = a.length;
  for (let i = 0; i < n; i++) { const j = (i + 1) % n; for (const p of [a[i], b[i], b[j], a[i], b[j], a[j]]) V.push(...p, 1 + up, 0, 0, 1); }
  return V;
}
/** Round things about z: rows of [radius, height, normal outwards, normal up]. */
function lathe(rows) {
  const V = [], N = 40;
  for (let i = 0; i < N; i++) for (let k = 0; k < rows.length - 1; k++) for (const [r, d] of [[k, 0], [k + 1, 0], [k + 1, 1], [k, 0], [k + 1, 1], [k, 1]]) { const t = (i + d) * 2 * Math.PI / N, [w, h, o, u] = rows[r]; V.push(w * Math.cos(t), w * Math.sin(t), h, o * Math.cos(t), o * Math.sin(t), u); }
  return V;
}
const ball = r => lathe(Array.from({ length: 21 }, (_, i) => { const t = (i / 20 - .5) * Math.PI, c = Math.cos(t), s = Math.sin(t); return [r * c, r * s, c, s]; }));
const flat = (w, h, z) => [[-w, -h], [w, -h], [w, h], [-w, -h], [w, h], [-w, h]].flatMap(([x, y]) => [x / 2, y / 2, z, 0, 0, 1]);
const TOP = 1 - SCREW.depth, MESH = {
  piece: () => net(piece, FINE), rough: () => net(piece, COARSE), plate: () => net(plate, COARSE, 1 - THICK), frame: () => frame(-.026, .079, .012), line: () => frame(-.041, .094, .01),
  ball: () => ball(.6), post: () => lathe([[.2, .3, 1, 0], [.2, TOP - .03, 1, 0], [.2, TOP - .03, 0, 1], [0, TOP - .03, 0, 1]]), screw: () => lathe([[SCREW.radius, TOP - .1, 1, 0], [SCREW.radius, TOP, 1, 0], [SCREW.radius, TOP, 0, 1], [0, TOP, 0, 1]]),
  slot: () => [...flat(SCREW.cross * 2, SCREW.cross_width, TOP + .003), ...flat(SCREW.cross_width, SCREW.cross * 2, TOP + .003)], back: () => flat(1.88, 1.88, 0),
};
/** The matrix (column by column) that turns z to this direction. */
const facing = n => { const u = n[1] ? [1, 0, 0] : [0, 1, 0], v = [n[1] * u[2] - n[2] * u[1], n[2] * u[0] - n[0] * u[2], n[0] * u[1] - n[1] * u[0]]; return [...u, ...v, ...n]; };
const ONE = [1, 0, 0, 0, 1, 0, 0, 0, 1];
function rotation(axis, angle) { const m = [...ONE], i = (axis + 1) % 3, j = (axis + 2) % 3, c = Math.cos(angle), s = Math.sin(angle); m[i * 3 + i] = c; m[i * 3 + j] = s; m[j * 3 + i] = -s; m[j * 3 + j] = c; return m; }

let shared = null;
const NET = {}, BLACK = Array(9).fill(0);                                           // the nets stay when the phone takes the picture away
class Scene {
  constructor() {
    this.el = document.createElement('canvas');
    this.el.addEventListener('webglcontextlost', () => document.dispatchEvent(new Event('picturelost')));
    const g = this.g = this.el.getContext('webgl2', { antialias: true, alpha: true, preserveDrawingBuffer: true });
    if (!g) throw new Error("This browser can't draw the cube (no WebGL).");
    const p = g.createProgram();
    for (const [t, s] of [[g.VERTEX_SHADER, VERTEX], [g.FRAGMENT_SHADER, PIXEL]]) { const x = g.createShader(t); g.shaderSource(x, s); g.compileShader(x); if (!g.getShaderParameter(x, g.COMPILE_STATUS)) throw new Error(g.getShaderInfoLog(x)); g.attachShader(p, x); }
    g.linkProgram(p); g.useProgram(p);
    this.u = Object.fromEntries(['turn', 'spin', 'place', 'grow', 'view', 'sides', 'colour', 'kind'].map(n => [n, g.getUniformLocation(p, n)]));
    this.mesh = {};
    for (const [n, make] of Object.entries(MESH)) {
      const v = NET[n] ??= new Float32Array(make()), a = g.createVertexArray(); g.bindVertexArray(a); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, v, g.STATIC_DRAW);
      for (const [k, at] of [['at', 0], ['normal', 12]]) { const l = g.getAttribLocation(p, k); g.enableVertexAttribArray(l); g.vertexAttribPointer(l, 3, g.FLOAT, false, 24, at); }
      this.mesh[n] = [a, v.length / 6];
    }
    g.enable(g.DEPTH_TEST); g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA);
  }
  /** sides: the colours of the three sides of a piece; plain: a colour without light. While `rim` is on, everything is drawn a little bigger in the colour of the rim, behind all that follows. */
  put(mesh, colour, { place = [0, 0, 0], spin = ONE, turn = ONE, sides = null, gaps = false, alpha = 1, plain = false } = {}) {
    const { g, u, rim } = this, [a, n] = this.mesh[mesh];
    g.uniformMatrix3fv(u.turn, false, turn); g.uniformMatrix3fv(u.spin, false, spin); g.uniform3fv(u.place, place); g.uniform1f(u.grow, rim);
    g.uniformMatrix3fv(u.sides, false, sides || BLACK); g.uniform4f(u.colour, ...(rim ? LIN.rim : colour), alpha); g.uniform1f(u.kind, rim || plain ? 2 : sides ? 1 : gaps ? .3 : 0); g.bindVertexArray(a); g.drawArrays(g.TRIANGLES, 0, n);
  }
  /** Draws the bodies twice: first the rim, then themselves. */
  rimmed(draw) {
    const { g } = this;
    this.rim = Math.max(RIM, 1.1 / this.s); g.disable(g.DEPTH_TEST); draw(true); g.enable(g.DEPTH_TEST);
    this.rim = 0; draw(false);
  }
  /** s: pixels for one unit; [ox, oy]: where the middle of the cube is. */
  start(w, h, s, ox, oy) {
    const { g } = this; this.s = s; this.rim = 0;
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

/** The piece from 0 to 1 is mirrored to its place; for a square, z of the net is the way that it looks. */
const mirrored = id => { const n = SPIN[id], k = n.findIndex(Boolean), m = Array(9).fill(0); [(k + 1) % 3, (k + 2) % 3, k].forEach((axis, i) => { m[i * 3 + axis] = Math.sign(PLACE[id][axis]); }); return m; };
const AXES = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], near = p => PLACE[squares(p)[0]].reduce((a, b) => a + b);
const WHERE = Object.fromEntries([...PLACES].sort((a, b) => near(b) - near(a)).map(p => [p, squares(p)]));      // the nearest first: what is behind it needs no light

const outlined = (S, m, id, how) => { for (const [mesh, colour] of [['line', m.colour === 'orange' ? 'edge' : 'line'], ['frame', m.colour]]) S.put(mesh, LIN[colour], { ...how, alpha: m.alpha ?? 1, plain: true }); };

/** The cube itself. shown(id) = the letter of its colour or 'grey'; marks: [{ids, colour, alpha, still}], still: it doesn't go with the layer;
 *  t: {axis, layers, angle} while a layer turns; core: the place (UFR ...) of the corner that the middle is fixed to: the middle turns with it. */
export function solid(S, shown, marks, t, core) {
  const turnOf = id => (t && t.layers.includes(PLACE[id][t.axis]) ? rotation(t.axis, t.angle) : ONE);
  S.rimmed(rim => { for (const ids of Object.values(WHERE)) {
    const side = PLACE[ids[0]].map(Math.sign), sides = Array(9).fill(0);
    if (!rim) for (const id of ids) sides.splice(3 * SPIN[id].findIndex(Boolean), 3, ...LIN[shown(id)]);
    S.put(rim ? 'rough' : 'piece', LIN.inside, { spin: [side[0], 0, 0, 0, side[1], 0, 0, 0, side[2]], turn: turnOf(ids[0]), sides });
  } });
  const turn = core ? turnOf(WHERE[core][0]) : ONE;
  S.put('ball', LIN.inside, { turn });
  for (const n of AXES) for (const [mesh, colour] of [['post', 'inside'], ['screw', 'screw'], ['slot', 'slot']]) S.put(mesh, LIN[colour], { spin: facing(n), turn });
  for (const m of marks) for (const id of m.ids) outlined(S, m, id, { spin: mirrored(id), turn: m.still ? ONE : turnOf(id) });
}
const FACE = HALF + OUT - .07, hidden = id => SPIN[id].some(v => v < 0);
/** Where a square of a floating face is. The plate looks to the cube, and its thickness goes away from it: z of the net is turned round. */
const afloat = id => { const spin = mirrored(id).map((v, i) => (i > 5 ? -v : v)); return { spin, place: SPIN[id].map(v => v * (FACE + 1)) }; };
/** The three hidden faces: plates that float beside the cube, seen from inside, as if through the cube. */
export function floating(S, shown) {
  S.rimmed(() => { for (const id of Object.values(WHERE).flat()) if (hidden(id)) S.put('plate', LIN[shown(id)], { ...afloat(id), gaps: true }); });
  for (const n of AXES) if (n.some(v => v < 0)) S.put('back', LIN.inside, { place: n.map(v => v * (FACE + THICK * .9)), spin: facing(n.map(v => -v)) });
}
/** The outlines on them. */
export function outlines(S, marks) { for (const m of marks) for (const id of m.ids) if (hidden(id)) outlined(S, m, id, afloat(id)); }
