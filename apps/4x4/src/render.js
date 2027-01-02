// The realistic cube: the 4x4 of the photos, coloured plastic to the edge, without stickers or black border; four corners that meet leave a small hole.
// The numbers are those of the guide's pictures (look.js, from guides/big-cubes/look.json), the shapes those of tools/big-cubes/cube3d.py, drawn live with WebGL.
// From the 3x3 app's render.js, with other shapes and smaller pieces (SIZE in spot.js).
// One hidden canvas draws for every cube on the page: a phone allows only a few WebGL canvases.
import { CELLS, PLACE, SPIN } from './cube.js';
import { LOOK } from './look.js';
import { SIZE, SPOT } from './spot.js';
import { Canvas, ONE, linear, only, rgb, rotation } from '../../shared/gl.js';
import { PINK, RIM_WHITE } from '../../shared/marks.js';

const { round: { inner: INNER, rim: OUTER }, bevel: BEVEL, coloured_depth: DEEP, colours: C } = LOOK;
const PLASTIC = { Y: C.yellow, W: C.white, B: C.blue, G: C.green, R: C.red, O: C.orange, grey: C.grey, inside: LOOK.inside, rim: LOOK.rim };
const MARK = { orange: PINK, cyan: '#00c3f5', line: '#1b1b19', edge: RIM_WHITE };
const HALF = .5 - LOOK.gap / 2, THICK = .12, RIM = .009, LESS = .02;            // half a piece; a floating face; the fine line round everything, so that white shows on a white page; how much smaller the black body is than its sides
export const C30 = Math.cos(Math.PI / 6), OUT = 2.75;              // the hidden faces float this far out
const LIN = Object.fromEntries(Object.entries({ ...PLASTIC, ...MARK }).map(([k, v]) => [k, linear(rgb(v))]));

const VERTEX = `#version 300 es
in vec3 at, normal; uniform mat3 turn, spin; uniform vec3 place; uniform float grow; uniform vec4 view; centroid out vec3 N, P, L, M;
void main() { vec3 p = turn * (place + spin * (at + normal * grow) * ${SIZE}); N = turn * spin * normal; P = p; L = at; M = normal;
  gl_Position = vec4((p.x - p.z) * ${C30} * view.x + view.z, (p.y - (p.x + p.z) * .5) * view.y + view.w, -(p.x + p.y + p.z) * .03, 1.); }`;
const PIXEL = `#version 300 es
precision highp float; centroid in vec3 N, P, L, M; uniform mat3 sides; uniform vec3 outer; uniform vec4 colour; uniform float kind, deep, pixel; out vec4 result;
const vec3 LAMP[3] = vec3[3](vec3(-2., 12., -2.), vec3(-3., 2., 12.), vec3(12., 2., -3.));
void main() {
  if (kind > 1.5) { result = vec4(pow(colour.rgb, vec3(1. / 2.2)) * colour.a, colour.a); return; }
  vec3 base = colour.rgb; float dark = 1.;
  if (kind > .5) {                                                                  // a side: its colour to the edge, there the colour of the next side of the piece, black further inside; less light in the gaps and beside the centre
    vec3 l = mix(vec3(-1.), L, outer), e = l - max(l.yzx, l.zxy), w = clamp(e / pixel + .5, 0., 1.) * outer; w /= max(w.x + w.y + w.z, 1e-5);
    float top = max(l.x, max(l.y, l.z)), into = max(max(-M.z, 0.), max(mix(abs(M.x), -M.x, outer.x), mix(abs(M.y), -M.y, outer.y)));
    base = mix(colour.rgb, sides * w, smoothstep(-.5, .5, (top - .5 + deep) / pixel));
    dark = mix(1., .16, clamp(into * 1.4, 0., 1.) * (1. - exp((top - ${HALF}) * 26.)));
  }
  vec3 n = normalize(N), eye = normalize(vec3(1.)), back = reflect(-eye, n), light = vec3(.9, .93, 1.) * .34, shine = vec3(0.);
  float edge = .055 + .5 * pow(1. - max(dot(n, eye), 0.), 5.);
  for (int i = 0; i < 3; i++) { vec3 to = LAMP[i] - P; float d = length(to); to /= d;
    light += .7 * max(dot(n, to), 0.) * 144. / (d * d + 12.);
    shine += smoothstep(.6, 1., dot(back, to)) * 1.7; }
  shine += vec3(.9, .93, 1.) * (.25 + .2 * back.y);
  vec3 c = (base * light * .95 + shine * edge + (kind > .5 ? .021 : 0.)) * dark;      // the last: the soft sheen of the plastic in the guide's pictures
  result = vec4(mix(c * 12.92, 1.055 * pow(max(c, 0.), vec3(1. / 2.4)) - .055, step(.0031308, c)), 1.) * colour.a; }`;

// ---- the shapes, as in tools/beginner-3x3/cube3d.py: how far a point is from the surface (below 0: inside). A piece lies round 0 and is 1 wide.
// Every side looks to z. An edge piece's other side looks to y, a corner piece's others to x and y; the rest of the places are its mirror images.
const { hypot, max, min, abs, sqrt } = Math;
/** Where two surfaces meet, an edge rounded by r. */
const joined = (a, b, r) => min(max(a, b), -r) + hypot(max(a + r, 0), max(b + r, 0));
/** A side seen straight on: a square. ra, rb: on its + side in this direction the cube ends, so the corners there are nearly sharp; the others are round. */
const square = (ra, rb) => (a, b) => { const r = ra && a > 0 || rb && b > 0 ? OUTER : INNER, p = abs(a) - HALF + r, q = abs(b) - HALF + r; return p > 0 && q > 0 ? hypot(p, q) - r : max(abs(a), abs(b)) - HALF; };
const slab = t => abs(t) - HALF;
const SIDE = { 1: square(0, 0), 2: square(0, 1), 3: square(1, 1) };                 // by the number of sides of the piece: a centre, an edge, a corner
const PIECE = {
  1: (x, y, z) => joined(SIDE[1](x, y), slab(z), BEVEL),
  2: (x, y, z) => max(joined(SIDE[2](x, y), slab(z), BEVEL), joined(SIDE[2](x, z), slab(y), BEVEL), slab(x)),
  3: (x, y, z) => max(joined(SIDE[3](x, y), slab(z), BEVEL), joined(SIDE[3](y, z), slab(x), BEVEL), joined(SIDE[3](x, z), slab(y), BEVEL)),
};
const plate = k => (x, y, z) => joined(SIDE[k](x, y), abs(z - HALF + THICK / 2) - THICK / 2, BEVEL);
/** The point of a surface on the way from its middle, with the direction that it looks. No shape has hollows, so there is only one. */
function onto(far, mid, way) {
  let lo = 0, hi = 2; const at = t => way.map((w, k) => mid[k] + w * t), e = 1e-3;
  for (let i = 0; i < 18; i++) { const t = (lo + hi) / 2; if (far(...at(t)) < 0) lo = t; else hi = t; }
  const p = at(lo), m = [0, 1, 2].map(k => { const q = [...p], o = [...p]; q[k] += e; o[k] -= e; return far(...q) - far(...o); }), l = hypot(...m) || 1;
  return [...p, ...m.map(v => v / l)];
}
const sheet = (rows, V = []) => { for (let i = 0; i < rows.length - 1; i++) for (let j = 0; j < rows[0].length - 1; j++) for (const [k, l] of [[i, j], [i + 1, j], [i + 1, j + 1], [i, j], [i + 1, j + 1], [i, j + 1]]) V.push(...rows[k][l]); return V; };
/** The directions round a side; close together at the four corners. */
const AROUND = [...new Set([...Array.from({ length: 40 }, (_, i) => i * 9), ...[45, 135, 225, 315].flatMap(a => [-6, -4, -2, 2, 4, 6].map(d => a + d))])].sort((a, b) => a - b).concat(360).map(a => [Math.cos(a * Math.PI / 180), Math.sin(a * Math.PI / 180)]);
/** Where the outline of a side is in this direction; d: this far outside it (below 0: inside). */
const reach = (f, [c, s], d = 0) => { let lo = 0, hi = 1; for (let i = 0; i < 20; i++) { const r = (lo + hi) / 2; if (f(c * r, s * r) < d) lo = r; else hi = r; } return lo; };
/** A side with its round edge, down to `low`: rings round its middle, so that they follow the outline. */
function side(far, k, low) {
  const mid = [0, 0, (low + HALF) / 2];
  return sheet(AROUND.map(a => {
    const rows = [[0, HALF], ...[[1.5, 0], [.62, .08], [.3, .3], [.08, .62], [0, 1.5]].map(([i, d]) => [reach(SIDE[k], a, -i * BEVEL), HALF - d * BEVEL]), [reach(SIDE[k], a), low]];
    return rows.map(([r, z]) => onto(far, mid, [a[0] * r, a[1] * r, z - mid[2]]));
  }));
}
/** The black body of a piece, a little smaller than its sides; with `grow` it is the rim. */
function body(k) {
  const line = [-1, -.93, -.8, -.4, .4, .8, .93, 1], V = [];
  for (let a = 0; a < 3; a++) for (const s of [-1, 1]) sheet(line.map(u => line.map(v => { const way = [0, 0, 0]; way[a] = s; way[(a + 1) % 3] = u; way[(a + 2) % 3] = v; const p = onto(PIECE[k], [0, 0, 0], way); return p.map((q, i) => (i < 3 ? q - p[i + 3] * LESS : q)); })), V);
  return V;
}
/** A flat ring along the outline of a side, between two lines, d outside it (below 0: inside). */
const frame = (k, from, to, up) => sheet(AROUND.map(a => [from, to].map(d => { const r = reach(SIDE[k], a, d); return [a[0] * r, a[1] * r, HALF + up, 0, 0, 1]; })));
const ball = r => sheet(Array.from({ length: 41 }, (_, i) => Array.from({ length: 21 }, (_, j) => { const a = i * Math.PI / 20, t = (j / 20 - .5) * Math.PI, n = [Math.cos(t) * Math.cos(a), Math.cos(t) * Math.sin(a), Math.sin(t)]; return [...n.map(v => v * r), ...n]; })));
const back = () => [[-1, -1], [1, -1], [1, 1], [-1, -1], [1, 1], [-1, 1]].flatMap(([x, y]) => [x * 1.95, y * 1.95, 0, 0, 0, 1]);
const MESH = { ball: () => ball(2 - LOOK.core_in), back };
for (const k of [1, 2, 3]) Object.assign(MESH, { ['side' + k]: () => side(PIECE[k], k, HALF - DEEP - .05), ['body' + k]: () => body(k), ['plate' + k]: () => side(plate(k), k, HALF - THICK), ['frame' + k]: () => frame(k, -.13, .004, .016), ['line' + k]: () => frame(k, -.17, .045, .012) });
/** The matrix (column by column) that turns z to this direction. */
const facing = n => { const u = n[1] ? [1, 0, 0] : [0, 1, 0], v = [n[1] * u[2] - n[2] * u[1], n[2] * u[0] - n[0] * u[2], n[0] * u[1] - n[1] * u[0]]; return [...u, ...v, ...n]; };

const NET = {}, NONE = Array(9).fill(0);                                            // the nets stay when the phone takes the picture away
class Scene extends Canvas {
  constructor() {
    super('the cube');
    this.u = this.program(VERTEX, PIXEL, ['turn', 'spin', 'place', 'grow', 'view', 'sides', 'outer', 'deep', 'pixel', 'colour', 'kind']); this.g.useProgram(this.u.p);
    this.mesh = Object.fromEntries(Object.entries(MESH).map(([n, make]) => [n, this.net(this.u.p, NET[n] ??= new Float32Array(make()))]));
    this.solid();
  }
  /** sides: the colours of the sides that look to x, y and z, outer: which of them there are (1 or 0), deep: how far down the colour goes; plain: a colour without light. While `rim` is on, everything is drawn a little bigger in the colour of the rim. */
  put(mesh, colour, { place = [0, 0, 0], spin = ONE, turn = ONE, sides = null, outer = [0, 0, 1], deep = 1, alpha = 1, plain = false } = {}) {
    const { g, u, rim } = this, [a, n] = this.mesh[mesh];
    g.uniformMatrix3fv(u.turn, false, turn); g.uniformMatrix3fv(u.spin, false, spin); g.uniform3fv(u.place, place); g.uniform1f(u.grow, rim);
    g.uniformMatrix3fv(u.sides, false, sides || NONE); g.uniform3fv(u.outer, outer); g.uniform1f(u.deep, deep); g.uniform4f(u.colour, ...(rim ? LIN.rim : colour), alpha); g.uniform1f(u.kind, rim || plain ? 2 : sides ? 1 : 0); g.bindVertexArray(a); g.drawArrays(g.TRIANGLES, 0, n);
  }
  /** Draws the rim of these bodies, behind all that follows. */
  rimmed(draw) { const { g } = this; this.rim = Math.max(RIM, 1.1 / this.s) / SIZE + LESS; g.disable(g.DEPTH_TEST); draw(); g.enable(g.DEPTH_TEST); this.rim = 0; }
  /** s: pixels for one unit; [ox, oy]: where the middle of the cube is. */
  start(w, h, s, ox, oy) {
    const { g } = this, view = this.wipe(w, h, s, ox, oy); this.s = s; this.rim = 0;
    g.uniform1f(this.u.pixel, 1.2 / s / SIZE); g.uniform4f(this.u.view, ...view);
  }
}
export const scene = only(() => new Scene());

/** Every square: the kind of its piece (how many sides it has) and how its net comes to its place: z is the way that it looks, y and x go out of the cube where the piece has more sides. */
const WAY = Object.fromEntries(CELLS.map(id => {
  const p = PLACE[id], k = SPIN[id].findIndex(Boolean), others = [0, 1, 2].filter(i => i !== k).sort((a, b) => abs(p[a]) - abs(p[b])), kind = p.filter(v => abs(v) === 3).length, spin = Array(9).fill(0);
  [...others, k].forEach((axis, i) => { spin[i * 3 + axis] = abs(p[axis]) === 3 ? Math.sign(p[axis]) : 1; });
  return [id, { kind, spin, axes: [...others, k], outer: [+(kind > 2), +(kind > 1), 1], deep: DEEP }];
}));
const AT = Object.fromEntries(CELLS.map(id => [PLACE[id].join() + '|' + SPIN[id].findIndex(Boolean), id]));       // place and axis -> the square there
const BODIES = [...new Map(CELLS.map(id => [PLACE[id].join(), id])).values()];      // one square of each piece
const seen = (turn, n) => [0, 1, 2].reduce((s, r) => s + turn[r] * n[0] + turn[3 + r] * n[1] + turn[6 + r] * n[2], 0) > -.01;
const coloured = (id, shown) => WAY[id].axes.flatMap((axis, i) => (WAY[id].outer[i] ? LIN[shown(AT[PLACE[id].join() + '|' + axis])] : [0, 0, 0]));
const outlined = (S, m, id, how) => { for (const [mesh, colour] of [['line', m.colour === 'orange' ? 'edge' : 'line'], ['frame', m.colour]]) S.put(mesh + WAY[id].kind, LIN[colour], { ...how, alpha: m.alpha ?? 1, plain: true }); };

/** One turn after another: first b, then a. */
const times = (a, b) => Array.from({ length: 9 }, (_, i) => { const c = 3 * Math.floor(i / 3), r = i % 3; return a[r] * b[c] + a[3 + r] * b[c + 1] + a[6 + r] * b[c + 2]; });
/** The cube itself. shown(id) = the letter of its colour or 'grey'; marks: [{ids, colour, alpha, still}], still: it doesn't go with the layer; t: {axis, layers, angle} while a layer turns; view: the whole cube turned, to look at it from another side (touch.js, #279): the eye and the lamps stay. */
export function solid(S, shown, marks, t, view = ONE) {
  const own = t && rotation(t.axis, t.angle), moved = t && view !== ONE ? times(view, own) : own, turnOf = p => (t && t.layers.includes(p[t.axis]) ? moved : view);
  const bodies = () => { for (const id of BODIES) S.put('body' + WAY[id].kind, LIN.inside, { place: SPOT[id], spin: WAY[id].spin, turn: turnOf(PLACE[id]) }); };
  S.rimmed(bodies);
  for (const id of CELLS) { const turn = turnOf(PLACE[id]), { kind, spin, outer, deep } = WAY[id]; if (seen(turn, SPIN[id])) S.put('side' + kind, LIN.inside, { place: SPOT[id], spin, turn, outer, deep, sides: coloured(id, shown) }); }
  bodies(); S.put('ball', LIN.inside);
  for (const m of marks) for (const id of m.ids) outlined(S, m, id, { place: SPOT[id], spin: WAY[id].spin, turn: m.still ? view : turnOf(PLACE[id]) });
}
const hidden = id => SPIN[id].some(v => v < 0), HIDDEN = CELLS.filter(hidden);
/** Where a square of a floating face is: it looks to the cube, and its thickness goes away from it, so z of the net is turned round. */
const afloat = id => ({ place: SPOT[id].map((v, i) => (SPIN[id][i] ? SPIN[id][i] * (1.5 + OUT + HALF * SIZE) : v)), spin: WAY[id].spin.map((v, i) => (i > 5 ? -v : v)) });
/** The three hidden faces: plates that float beside the cube, seen from inside, as if through the cube. */
export function floating(S, shown, faces = 'LBD') {
  const plates = rim => { for (const id of HIDDEN) if (faces.includes(id[0])) S.put('plate' + WAY[id].kind, LIN.inside, { ...afloat(id), sides: rim ? null : [0, 0, 0, 0, 0, 0, ...LIN[shown(id)]] }); };
  S.rimmed(() => plates(true)); plates(false);
  for (const n of [[-1, 0, 0], [0, 0, -1], [0, -1, 0]].filter((_, i) => faces.includes('LBD'[i]))) S.put('back', LIN.inside, { place: n.map(v => v * (1.5 + OUT + THICK * SIZE * .9)), spin: facing(n.map(v => -v)) });
}
/** The outlines on them. */
export function outlines(S, marks, faces = 'LBD') { for (const m of marks) for (const id of m.ids) if (hidden(id) && faces.includes(id[0])) outlined(S, m, id, afloat(id)); }
