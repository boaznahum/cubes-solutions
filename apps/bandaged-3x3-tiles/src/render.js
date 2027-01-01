// The realistic cube: black pieces with round edges, and on them the raised tiles, square or two squares long. All its measures and colours are the guide's (guides/bandaged-3x3-tiles/look.json, given to lookIs()),
// drawn live with WebGL, so that turns look the same. The shapes are those of tools/bandaged-3x3-tiles/cube3d.py. One hidden canvas draws for every cube on the page: a phone allows only a few WebGL canvases.
import { CELLS, PLACE, SPIN } from './cube.js';
import { Canvas, ONE, linear, only, rgb, rotation } from '../../shared/gl.js';
import { PINK, RIM_WHITE } from '../../shared/marks.js';

export const C30 = Math.cos(Math.PI / 6), OUT = 2.75;               // the hidden faces float this far out: as in the 3x3 app
const RIM = .012, THICK = .12, MARK = { orange: PINK, cyan: '#00c3f5', line: '#1b1b19', edge: RIM_WHITE };      // the fine line round everything; a floating face
let LOOK = null, LIN = {};
/** The colours of the squares, for the page: {W: '#eae9df', ..., grey} */
export const PAINT = {};
/** Once, before anything is drawn: what the guide says about the look. */
export function lookIs(look) {
  LOOK = look; const c = look.colours; Object.assign(PAINT, { W: c.white, B: c.blue, O: c.orange, Y: c.yellow, G: c.green, R: c.red, grey: c.grey });
  LIN = Object.fromEntries(Object.entries({ ...PAINT, ...MARK, body: look.inside, rim: look.rim }).map(([k, v]) => [k, linear(rgb(v))]));
}

const VERTEX = `#version 300 es
in vec3 at, normal; uniform mat3 turn, spin; uniform vec3 place; uniform float grow; uniform vec4 view; out vec3 N, P, L;
void main() { vec3 p = turn * (place + spin * (at + normal * grow)); N = turn * spin * normal; P = p * .8; L = place + spin * at;
  gl_Position = vec4((p.x - p.z) * ${C30} * view.x + view.z, (p.y - (p.x + p.z) * .5) * view.y + view.w, -(p.x + p.y + p.z) * .03, 1.); }`;
// kind: 2 without light, 1 a tile with its raised pattern, 0 the black plastic. The pattern gets weaker where its lines are finer than the points of the screen
const PIXEL = `#version 300 es
precision highp float; in vec3 N, P, L; uniform vec4 colour; uniform float kind; uniform vec2 rough; out vec4 result;
const vec3 LAMP[3] = vec3[3](vec3(-2., 12., -2.), vec3(-3., 2., 12.), vec3(12., 2., -3.));
float dice(vec3 p) { p = fract(p * .1031); p += dot(p, p.zyx + 31.32); return fract((p.x + p.y) * p.z); }
float high(vec3 p) { vec3 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);
  return mix(mix(mix(dice(i), dice(i + vec3(1, 0, 0)), f.x), mix(dice(i + vec3(0, 1, 0)), dice(i + vec3(1, 1, 0)), f.x), f.y), mix(mix(dice(i + vec3(0, 0, 1)), dice(i + vec3(1, 0, 1)), f.x), mix(dice(i + vec3(0, 1, 1)), dice(i + vec3(1, 1, 1)), f.x), f.y), f.z); }
void main() {
  if (kind > 1.5) { result = vec4(pow(colour.rgb, vec3(1. / 2.2)) * colour.a, colour.a); return; }
  vec3 n = normalize(N);
  if (kind > .5) {
    vec3 q = L * rough.x; float fine = 1. - smoothstep(.35, 1.1, max(fwidth(q.x), max(fwidth(q.y), fwidth(q.z)))), h = high(q);
    n = normalize(n - rough.y * fine * (vec3(high(q + vec3(.4, 0, 0)), high(q + vec3(0, .4, 0)), high(q + vec3(0, 0, .4))) - h));
  }
  vec3 eye = normalize(vec3(1.)), back = reflect(-eye, n), light = vec3(.9, .93, 1.) * .34, shine = vec3(0.);
  float edge = .045 + .5 * pow(1. - max(dot(n, eye), 0.), 5.);
  for (int i = 0; i < 3; i++) { vec3 to = LAMP[i] - P; float d = length(to); to /= d;
    light += .72 * max(dot(n, to), 0.) * 144. / (d * d + 12.);
    shine += smoothstep(.65, 1., dot(back, to)) * 2.; }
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
/** The line round a tile, d outside it: [[x, y, the angle there], ...]. long: how much longer it is in x, on each side. */
function around(long, d = 0) {
  const { width, corner } = LOOK.tile, w = width / 2 - corner, r = Math.max(corner + d, .02), more = d + corner - r;
  return [[1, 1, 0], [-1, 1, 90], [-1, -1, 180], [1, -1, 270]].flatMap(([i, j, a]) => [0, 1, 2, 3, 4, 5].map(k => { const t = (a + k * 18) * Math.PI / 180; return [i * (w + more + long) + r * Math.cos(t), j * (w + more) + r * Math.sin(t), t]; }));
}
/** A tile that lies on z = 0, long in x: upright sides, a round upper edge. */
function raised(long) {
  const { edge, height } = LOOK.tile, V = [], line = around(long), n = line.length, rows = [[0, 0], ...[0, 1, 2, 3, 4].map(k => [height - edge + edge * Math.sin(k * Math.PI / 8), k * Math.PI / 8])];
  const at = (k, i) => { const [z, s] = rows[k], [x, y, t] = line[i % n], less = edge * (1 - Math.cos(s)); return [x - less * Math.cos(t), y - less * Math.sin(t), z, Math.cos(s) * Math.cos(t), Math.cos(s) * Math.sin(t), Math.sin(s)]; };
  for (let i = 0; i < n; i++) { for (let k = 0; k < rows.length - 1; k++) for (const [a, b] of [[k, i], [k, i + 1], [k + 1, i + 1], [k, i], [k + 1, i + 1], [k + 1, i]]) V.push(...at(a, b)); V.push(...at(5, i), ...at(5, i + 1), 0, 0, height, 0, 0, 1); }
  return V;
}
/** An outline: between two lines round the tile, just above it. */
function frame(long, from, to, up) {
  const V = [], a = around(long, from), b = around(long, to), n = a.length, z = LOOK.tile.height + up;
  for (let i = 0; i < n; i++) { const j = (i + 1) % n; for (const p of [a[i], b[i], b[j], a[i], b[j], a[j]]) V.push(p[0], p[1], z, 0, 0, 1); }
  return V;
}
function ball(r) {
  const V = [], at = (i, j) => { const a = i * Math.PI / 12, b = j * Math.PI / 6, n = [Math.sin(a) * Math.cos(b), Math.sin(a) * Math.sin(b), Math.cos(a)]; return [...n.map(v => v * r), ...n]; };
  for (let i = 0; i < 12; i++) for (let j = 0; j < 12; j++) for (const [a, b] of [[i, j], [i + 1, j], [i + 1, j + 1], [i, j], [i + 1, j + 1], [i, j + 1]]) V.push(...at(a, b));
  return V;
}
const MESH = {
  piece: () => box(Array(3).fill(LOOK.body.width / 2), LOOK.body.edge), joint: () => box(Array(3).fill(LOOK.body.joint / 2), LOOK.body.edge), core: () => ball(LOOK.core), board: () => box([1 + LOOK.body.width / 2, 1 + LOOK.body.width / 2, THICK / 2], LOOK.body.edge),
  tile0: () => raised(0), tile1: () => raised(.5), frame0: () => frame(0, -.045, .065, .012), frame1: () => frame(.5, -.045, .065, .012), line0: () => frame(0, -.07, .09, .01), line1: () => frame(.5, -.07, .09, .01),
};
const NET = {};                                                     // the nets stay when the phone takes the picture away

class Scene extends Canvas {
  constructor() {
    super('the cube'); this.u = this.program(VERTEX, PIXEL, ['turn', 'spin', 'place', 'grow', 'view', 'colour', 'kind', 'rough']); this.g.useProgram(this.u.p);
    this.mesh = Object.fromEntries(Object.entries(MESH).map(([n, make]) => [n, this.net(this.u.p, NET[n] ??= new Float32Array(make()))])); this.solid(); this.g.uniform2f(this.u.rough, LOOK.rough.scale, LOOK.rough.strength * 2);
  }
  /** plain: a colour without light. While `rim` is on, everything is drawn a little bigger in the colour of the rim, behind all that follows. */
  put(mesh, colour, { place = [0, 0, 0], spin = ONE, turn = ONE, alpha = 1, plain = false, tile = false } = {}) {
    const { g, u, rim } = this, [a, n] = this.mesh[mesh];
    g.uniformMatrix3fv(u.turn, false, turn); g.uniformMatrix3fv(u.spin, false, spin); g.uniform3fv(u.place, place); g.uniform1f(u.grow, rim);
    g.uniform4f(u.colour, ...(rim ? LIN.rim : colour), alpha); g.uniform1f(u.kind, rim || plain ? 2 : tile ? 1 : 0); g.bindVertexArray(a); g.drawArrays(g.TRIANGLES, 0, n);
  }
  rimmed(draw) {
    const { g } = this;
    this.rim = Math.max(RIM, 1.1 / this.s); g.disable(g.DEPTH_TEST); draw(); g.enable(g.DEPTH_TEST);
    this.rim = 0; draw();
  }
  /** s: pixels for one unit; [ox, oy]: where the middle of the cube is. */
  start(w, h, s, ox, oy) { const view = this.wipe(w, h, s, ox, oy); this.s = s; this.rim = 0; this.g.uniform4f(this.u.view, ...view); }
}
export const scene = only(() => new Scene());

const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], middle = (a, b) => a.map((v, i) => (v + b[i]) / 2);
const PLACES = [...new Set(CELLS.map(id => PLACE[id].join()))].map(p => p.split(',').map(Number));
export const hidden = id => SPIN[id].some(v => v < 0);
/** Where a tile lies: ids, its one or two squares; out: on a floating face, that looks to the cube. */
function lies(ids, out) {
  const [a, b = a] = ids.map(id => PLACE[id]), n = SPIN[ids[0]], z = out ? n.map(v => -v) : n, x = a === b ? (n[1] ? [1, 0, 0] : [0, 1, 0]) : b.map((v, i) => v - a[i]), h = LOOK.tile.height, far = out ? 1.5 + OUT + h : 1 + LOOK.body.width / 2;
  return { spin: [...x, ...cross(z, x), ...z], place: middle(a, b).map((v, i) => (n[i] ? n[i] * far : v)) };
}
const outlined = (S, m, ids, how) => { for (const [mesh, colour] of [['line', m.colour === 'orange' ? 'edge' : 'line'], ['frame', m.colour]]) S.put(mesh + (ids.length - 1), LIN[colour], { ...how, alpha: m.alpha ?? 1, plain: true }); };
/** The cube itself. tiles: [{ids: its one or two squares, colour: 'W' ... or 'grey'}]; marks: [{tiles, colour, alpha, still: it doesn't go with the turn}]; t: {axis, layers, angle} while a layer turns. */
export function solid(S, tiles, marks, t) {
  const spun = t && rotation(t.axis, t.angle), turnOf = p => (t && t.layers.includes(p[t.axis]) ? spun : ONE);
  S.rimmed(() => {
    for (const { ids, colour } of tiles) S.put('tile' + (ids.length - 1), LIN[colour], { ...lies(ids), turn: turnOf(PLACE[ids[0]]), tile: true });
    for (const p of PLACES) S.put('piece', LIN.body, { place: p, turn: turnOf(p) });
    for (const { ids: [a, b] } of tiles) if (b) S.put('joint', LIN.body, { place: middle(PLACE[a], PLACE[b]), turn: turnOf(PLACE[a]) });
    S.put('core', LIN.body);
  });
  for (const m of marks) for (const ids of m.tiles) outlined(S, m, ids, { ...lies(ids), turn: m.still ? ONE : turnOf(PLACE[ids[0]]) });
}
/** The hidden faces, or only some of them: they float beside the cube, seen from inside, as if through the cube. */
export function floating(S, tiles, faces = 'LBD') {
  S.rimmed(() => {
    for (const { ids, colour } of tiles) if (hidden(ids[0]) && faces.includes(ids[0][0])) S.put('tile' + (ids.length - 1), LIN[colour], { ...lies(ids, true), tile: true });
    for (const f of faces) { const { spin } = lies([f + '22'], true); S.put('board', LIN.body, { spin, place: SPIN[f + '22'].map(v => v * (1.5 + OUT + LOOK.tile.height + THICK / 2)) }); }
  });
}
/** The outlines on them. */
export function outlines(S, marks, faces = 'LBD') { for (const m of marks) for (const ids of m.tiles) if (hidden(ids[0]) && faces.includes(ids[0][0])) outlined(S, m, ids, lies(ids, true)); }
