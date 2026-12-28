// The realistic Skewb, after a real stickerless one: coloured plastic with thin seams, a small hole in the middle of every edge, soft light on every face that is seen; drawn live with WebGL. Its shape and colours are those of the guide's pictures: tools/skewb/real3d.py.
// It is held as in the guide's pictures: the front is the big face, the top and the right are seen too. The three hidden faces float beside it.
// One hidden canvas draws for every Skewb on the page: a phone allows only a few WebGL canvases.
import { AXIS, CELLS, CORNERS, FACES, PLACE, SPIN, inTurn, placeOf, spun } from './cube.js';
import { PINK, RIM_WHITE } from '../../shared/marks.js';

const PLASTIC = { Y: '#f1e806', W: '#f0eee7', B: '#4fa3d2', G: '#74cc1c', R: '#cb1c34', O: '#f56c08', grey: '#a9a7a1', body: '#17171a', back: '#3b3b40' };
const MARK = { orange: PINK, cyan: '#00c3f5', edge: RIM_WHITE };
const SEAM = .003, TIP = .2, ACUTE = .075, EDGE = .042, LIP = .008, DEEP = .42;      // the Skewb goes from -1 to 1. Half a seam; the radius of a centre's four ends, of a corner's two sharp ends, of the Skewb's own edges, of an edge along a seam; where the coloured walls end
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
in vec3 at, normal; in float shade, far; uniform mat3 turn, spin, cam; uniform vec3 place, cut; uniform float open; out float lit, seam; uniform vec4 view; uniform vec2 shift; out vec3 N, P;
void main() { seam = far; vec3 home = place + spin * at, p = turn * home; lit = mix(shade, 1., open * step(abs(dot(home, cut)), .06)); N = turn * spin * normal; P = p; vec3 q = p * cam;
  gl_Position = vec4((q.x + shift.x) * view.x + view.z, (q.y + shift.y) * view.y + view.w, -q.z * .1, 1.); }`;
const PIXEL = `#version 300 es
precision highp float; in vec3 N, P; in float lit, seam; uniform vec4 colour; uniform float plain; uniform vec3 eye; out vec4 result;
const vec3 LAMP[3] = vec3[3](vec3(-3., 9., 1.), vec3(-3., 3., 9.), vec3(9., 3., 3.));
void main() {
  if (plain > .5) { result = vec4(pow(colour.rgb, vec3(1. / 2.2)) * colour.a, colour.a); return; }
  if (dot(N, eye) < .01) discard;      // seen from the edge or from behind: such a wall would shine through the face before it, as a dotted line
  vec3 n = normalize(N), back = reflect(-eye, n), light = vec3(.9, .93, 1.) * .3, shine = vec3(0.);
  float edge = .04 + .7 * pow(1. - max(dot(n, eye), 0.), 5.);
  for (int i = 0; i < 3; i++) { vec3 to = LAMP[i] - P; float d = length(to); to /= d;
    light += .62 * max(dot(n, to), 0.) * 90. / (d * d + 12.);
    shine += smoothstep(.8, .99, dot(back, to)) * 2.2; }
  shine += vec3(.9, .93, 1.) * (.22 + .18 * back.y);
  vec3 c = (colour.rgb * light + shine * edge) * mix(.2, 1., smoothstep(0., .42, dot(n, eye)));      // a dark rim: a white piece must be seen on a white page
  c = min(c * .92, vec3(.9)) * lit * mix(.42, 1., smoothstep(.3, 1.3, seam / max(fwidth(seam), 1e-5) + step(.0399, seam) * 9.));      // a thin line along every seam, as wide on a small picture as on a big one
  result = vec4(mix(c * 12.92, 1.055 * pow(max(c, 0.), vec3(1. / 2.4)) - .055, step(.0031308, c)), 1.) * colour.a; }`;

const TRIANGLE = [[1, 1], [0, 1], [1, 0]], DIAMOND = [[1, 0], [0, 1], [-1, 0], [0, -1]];
/** An outline (anticlockwise) with round corners: points {x, y, nx, ny, e, f, part}, on the edge e, or on the round corner a part of the way from e to f. */
function outline(shape, radii, steps) {
  const n = shape.length;
  return shape.flatMap((p, i) => {
    const a = shape[(i + n - 1) % n], b = shape[(i + 1) % n], r = radii[i], d1 = Math.atan2(p[1] - a[1], p[0] - a[0]) - Math.PI / 2, d2 = Math.atan2(b[1] - p[1], b[0] - p[0]) - Math.PI / 2;
    const turn = (d2 - d1 + 4 * Math.PI) % (2 * Math.PI), half = d1 + turn / 2, away = r / Math.cos(turn / 2), c = [p[0] - away * Math.cos(half), p[1] - away * Math.sin(half)];
    return Array.from({ length: steps + 1 }, (_, k) => { const t = d1 + turn * k / steps, nx = Math.cos(t), ny = Math.sin(t); return { x: c[0] + r * nx, y: c[1] + r * ny, nx, ny, e: (i + n - 1) % n, f: i, part: k / steps }; });
  });
}
const w1 = 1 - SEAM * Math.SQRT2, w0 = SEAM * Math.SQRT2;
// the two kinds of fields, held with the coloured face to the right (x); a corner's is at (1, 1, 1). rim: which edges are edges of the whole Skewb
const RING = { corner: [outline([[1, 1], [w0, 1], [1, w0]], [EDGE, ACUTE, ACUTE], 8), [true, false, true]], centre: [outline([[w1, 0], [0, w1], [-w1, 0], [0, -w1]], Array(4).fill(TIP), 12), Array(4).fill(false)] };
/** One coloured field: its flat face, its round edges, and the walls that go in to the middle of the Skewb. Eight numbers for a point: where, its normal, how much light comes there (little in a seam), how far the seam is (.04: far). flat: a face beside the Skewb, with a line round it too. */
function field(kind, walls) {
  const [ring, rim] = RING[kind], V = [], n = ring.length, K = 4, levels = [];
  for (let k = 0; k <= K; k++) levels.push(ring.map(({ x, y, nx, ny, e, f, part }) => {
    const by = g => g(rim[e]) + (g(rim[f]) - g(rim[e])) * part, rad = by(r => (r ? EDGE : LIP)), t = by(r => (r ? Math.PI / 4 : Math.PI / 2)) * k / K, seam = by(r => (r ? 0 : 1)), inset = rad * (1 - Math.sin(t));
    return [1 - rad * (1 - Math.cos(t)), x - inset * nx, y - inset * ny, Math.cos(t), Math.sin(t) * nx, Math.sin(t) * ny, 1 - seam * .62 * k / K, walls ? .04 * (1 - seam) : 0];
  }));
  const inner = ring.map(({ x, y, nx, ny }) => [1, x - .046 * nx, y - .046 * ny, 1, 0, 0, 1, .04]), quad = (a, b, c, d) => V.push(...a, ...b, ...c, ...a, ...c, ...d);
  for (let q = 1; q + 1 < n; q++) V.push(...inner[0], ...inner[q], ...inner[q + 1]);
  for (let q = 0; q < n; q++) quad(inner[q], inner[(q + 1) % n], levels[0][(q + 1) % n], levels[0][q]);
  for (let k = 0; k < K; k++) for (let q = 0; q < n; q++) quad(levels[k][q], levels[k][(q + 1) % n], levels[k + 1][(q + 1) % n], levels[k + 1][q]);
  if (kind === 'corner') {      // its third of the round tip, where three fields meet
    const M = 4, at = (s, t) => { const u = unit([1, s / M, t / M]); return [...u.map(v => 1 - EDGE + v * EDGE * .999), ...u, 1, walls ? .04 : 0]; };
    for (let i = 0; i < M; i++) for (let j = 0; j < M; j++) quad(at(i, j), at(i + 1, j), at(i + 1, j + 1), at(i, j + 1));
  }
  if (walls) for (let q = 0; q < n; q++) {
    const a = levels[K][q].slice(0, 3), b = levels[K][(q + 1) % n].slice(0, 3); let out = unit(cross(a, b)); if (dot(out, [0, ring[q].nx, ring[q].ny]) < 0) out = out.map(v => -v);
    const point = (v, deep) => [...v.map(x => x * (deep ? DEEP : 1)), ...out, deep ? .1 : .7, .04]; quad(point(a, 0), point(b, 0), point(b, 1), point(a, 1));
  }
  return V;
}
/** The dark middle: a ball. */
function ball(r, m = 24, n = 12) {
  const V = [], at = (i, j) => { const a = i * 2 * Math.PI / m, b = j * Math.PI / n, u = [Math.sin(b) * Math.cos(a), Math.cos(b), Math.sin(b) * Math.sin(a)]; return [...u.map(v => v * r), ...u, 1, .04]; };
  for (let i = 0; i < m; i++) for (let j = 0; j < n; j++) V.push(...at(i, j), ...at(i + 1, j), ...at(i + 1, j + 1), ...at(i, j), ...at(i + 1, j + 1), ...at(i, j + 1));
  return V;
}
/** The outline of a square of this shape: a band along its edge, a little above it. more: so much wider on both sides, for the thin dark line round it. */
function frame(shape, radius, more = 0) {
  const wide = .046 + more, in_ = .056, n = shape.length, V = [], X = more ? 1.004 : 1.007, mid = [0, 1].map(i => shape.reduce((s, p) => s + p[i], 0) / n), put = (y, z) => V.push(X, y, z, 1, 0, 0, 1, .04);
  const lines = shape.map((a, k) => { const b = shape[(k + 1) % n], d = unit([b[0] - a[0], b[1] - a[1]]); let s = [-d[1], d[0]]; if (dot(s, [mid[0] - a[0], mid[1] - a[1]]) < 0) s = s.map(v => -v); return { s, c: dot(s, a) + in_ }; });
  const path = lines.map((l, k) => { const o = lines[(k + n - 1) % n], det = l.s[0] * o.s[1] - l.s[1] * o.s[0]; return [(l.c * o.s[1] - o.c * l.s[1]) / det, (l.s[0] * o.c - o.s[0] * l.c) / det]; });
  const ring = outline(path, radius.map(r => Math.max(r - in_, .004)), 10);
  ring.forEach((a, k) => { const b = ring[(k + 1) % ring.length]; for (const [p, w] of [[a, 1], [b, 1], [b, -1], [a, 1], [b, -1], [a, -1]]) put(p.x + p.nx * wide * w, p.y + p.ny * wide * w); });
  return V;
}
const plate = () => { const V = []; for (const [y, z] of [[-1, -1], [1, -1], [1, 1], [-1, -1], [1, 1], [-1, 1]]) V.push(.95, y * .96, z * .96, 1, 0, 0, 1, .04); return V; };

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
    this.u = Object.fromEntries(['turn', 'spin', 'cam', 'place', 'view', 'shift', 'colour', 'plain', 'eye', 'cut', 'open'].map(n => [n, g.getUniformLocation(p, n)]));
    this.mesh = {};
    for (const [n, v] of Object.entries({ corner: field('corner', true), centre: field('centre', true), cornerFlat: field('corner'), centreFlat: field('centre'), cornerFrame: frame(TRIANGLE, [EDGE, ACUTE, ACUTE]), centreFrame: frame(DIAMOND, Array(4).fill(TIP)), cornerLine: frame(TRIANGLE, [EDGE, ACUTE, ACUTE], .012), centreLine: frame(DIAMOND, Array(4).fill(TIP), .012), cornerEdge: frame(TRIANGLE, [EDGE, ACUTE, ACUTE], .03), centreEdge: frame(DIAMOND, Array(4).fill(TIP), .03), core: ball(.6), plate: plate() })) {
      const a = g.createVertexArray(); g.bindVertexArray(a); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array(v), g.STATIC_DRAW);
      for (const [k, at, many] of [['at', 0, 3], ['normal', 12, 3], ['shade', 24, 1], ['far', 28, 1]]) { const l = g.getAttribLocation(p, k); g.enableVertexAttribArray(l); g.vertexAttribPointer(l, many, g.FLOAT, false, 32, at); }
      this.mesh[n] = [a, v.length / 8];
    }
    g.enable(g.DEPTH_TEST); g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA);
  }
  put(mesh, colour, { spin = ONE, turn = ONE, place = [0, 0, 0], alpha = 1, plain = 0 } = {}) {
    const { g, u } = this, [a, n] = this.mesh[mesh];
    g.uniformMatrix3fv(u.turn, false, turn); g.uniformMatrix3fv(u.spin, false, spin); g.uniform3fv(u.place, place);
    g.uniform4f(u.colour, ...colour, alpha); g.uniform1f(u.plain, plain); g.bindVertexArray(a); g.drawArrays(g.TRIANGLES, 0, n);
  }
  /** An outline: the piece's has a white line on both sides, a place's a thin dark one, so that it is seen on every colour. */
  mark(id, m, how) { const o = { ...how, alpha: m.alpha ?? 1, plain: 1 }; if (m.colour === 'orange') this.put(kind(id) + 'Edge', LIN.edge, o); else if (o.alpha > .6 && !m.inner) this.put(kind(id) + 'Line', LIN.body, o); this.put(kind(id) + 'Frame', LIN[m.colour], o); }
  /** While a half turns, light comes to the walls of its cut. */
  open(t) { const { g, u } = this, half = t && t.move.half; g.uniform3f(u.cut, ...(half ? t.move.axis : [0, 0, 0])); g.uniform1f(u.open, half ? Math.min(1, 6 * Math.min(t.f, 1 - t.f)) : 0); }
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
  S.look(CAM); S.open(t);
  S.put('core', LIN.body);
  for (const id of CELLS) S.put(kind(id), LIN[shown(id)], { spin: matrix(id), turn: turnOf(id) });
  for (const m of marks) for (const id of m.ids) if (t || !HIDDEN.includes(id[0])) S.mark(id, m, { spin: m.inner ? smaller(matrix(id), id) : matrix(id), turn: m.still ? ONE : turnOf(id) });
}
/** The three hidden faces float beside the Skewb, seen from inside, as if through it. */
export function floating(S, shown, marks) {
  for (const f of HIDDEN) {
    const place = AXIS[f].map(v => v * 1), mine = CELLS.filter(id => id[0] === f);                        // the face goes through the middle, so that its place on the picture is FLOAT
    S.look(f === 'D' ? LOW : CAM, FLOAT[f]);
    S.open(null); S.put('plate', LIN.back, { spin: inside(f), place });
    for (const id of mine) S.put(kind(id) + 'Flat', LIN[shown(id)], { spin: inside(id), place });
    for (const m of marks) for (const id of m.ids) if (id[0] === f) S.mark(id, m, { spin: inside(id), place });
  }
}
