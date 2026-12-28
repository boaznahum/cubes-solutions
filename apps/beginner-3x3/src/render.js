// The realistic cube: Boaz's GAN of the photos, coloured plastic to the edge, without stickers or black border: square corner pieces, edge pieces with a
// bow towards the centre, centres with cut corners. The numbers are those of the guide's pictures (look.js), the shapes those of
// tools/beginner-3x3/cube3d.py, drawn live with WebGL, so that turns look the same.
// One hidden canvas draws for every cube on the page: a phone allows only a few WebGL canvases.
import { CELLS, PLACE, SPIN } from './cube.js';
import { LOOK } from './look.js';
import { PINK, RIM_WHITE } from '../../shared/marks.js';

const { corner_round: ROUND, bevel: BEVEL, edge_piece: { bow: BOW, round: END }, centre: CENTRE, coloured_depth: DEPTH, ring: RING, colours: C } = LOOK;
const PLASTIC = { Y: C.yellow, W: C.white, B: C.blue, G: C.green, R: C.red, O: C.orange, grey: C.grey, inside: LOOK.inside, ring: RING.colour, rim: LOOK.rim };
const MARK = { orange: PINK, cyan: '#00c3f5', line: '#1b1b19', edge: RIM_WHITE };
const HALF = .5 - LOOK.gap / 2, THICK = .12, RIM = .009, LESS = .02;            // half a piece; a floating face; the fine line round everything, so that white shows on a white page; how much smaller the black body is than its sides
export const C30 = Math.cos(Math.PI / 6), OUT = 2.75;              // the hidden faces float this far out
const linear = h => [1, 3, 5].map(i => { const v = parseInt(h.slice(i, i + 2), 16) / 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; });
const LIN = Object.fromEntries(Object.entries({ ...PLASTIC, ...MARK }).map(([k, v]) => [k, linear(v)]));

const VERTEX = `#version 300 es
in vec3 at, normal; uniform mat3 turn, spin; uniform vec3 place; uniform float grow; uniform vec4 view; centroid out vec3 N, P, L, M;
void main() { vec3 p = turn * (place + spin * (at + normal * grow)); N = turn * spin * normal; P = p; L = at; M = normal;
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
const square = (a, b) => { const p = abs(a) - HALF + ROUND, q = abs(b) - HALF + ROUND; return hypot(max(p, 0), max(q, 0)) + min(max(p, q), 0) - ROUND; };
/** The side of an edge piece: w goes out to the edge of the cube. Straight there; towards the centre a bow with two rounds. */
function tongue(u, w) {
  if (w > 0) return square(u, w);
  const xc = HALF - END, cy = BOW - HALF, r = BOW - END, wv = cy - sqrt(r * r - xc * xc), p = abs(u) - xc, q = w - wv;
  return (q <= 0 && p - q * xc / (wv - cy) >= 0 ? hypot(p, q) : max(p, hypot(u, w - cy) - r)) - END;
}
const cut = (a, b) => joined(square(a, b), hypot(a, b) - CENTRE.circle, .01), slab = t => abs(t) - HALF;
const SIDE = { 1: cut, 2: tongue, 3: square };                                      // by the number of sides of the piece: a centre, an edge, a corner
const PIECE = {
  1: (x, y, z) => { const k = CENTRE.slope; return joined(cut(x, y), joined(slab(z), (z - HALF + k * (hypot(x, y) - CENTRE.flat_top)) / sqrt(1 + k * k), .015), .02); },
  2: (x, y, z) => max(joined(tongue(x, y), slab(z), BEVEL), joined(tongue(x, z), slab(y), BEVEL), joined(square(y, z), slab(x), BEVEL)),
  3: (x, y, z) => max(joined(square(x, y), slab(z), BEVEL), joined(square(y, z), slab(x), BEVEL), joined(square(x, z), slab(y), BEVEL)),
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
  const sloped = k === 1 && low < .3, b = sloped ? .02 : BEVEL, mid = [0, 0, sloped ? 0 : (low + HALF) / 2];
  return sheet(AROUND.map(a => {
    const R = reach(SIDE[k], a), top = min(CENTRE.flat_top, R - .045), high = r => HALF - (sloped ? CENTRE.slope * max(r - CENTRE.flat_top, 0) : 0);
    const rows = [[0, HALF], ...(sloped ? [[top - .03, HALF], [top - .01, HALF - .001], [top + .01, high(top + .01)], [top + .03, high(top + .03)]] : []), ...[[1.5, 0], [.62, .08], [.3, .3], [.08, .62], [0, 1.5]].map(([i, d]) => { const r = reach(SIDE[k], a, -i * b); return [r, high(r) - d * b]; }), [R, low]];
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
const clear = () => sheet(Array.from({ length: 33 }, (_, i) => [-1, 1].map(d => { const a = i * Math.PI / 16, r = RING.radius + d * RING.thick; return [r * Math.cos(a), r * Math.sin(a), .004, 0, 0, 1]; })));
const back = () => [[-1, -1], [1, -1], [1, 1], [-1, -1], [1, 1], [-1, 1]].flatMap(([x, y]) => [x * 1.45, y * 1.45, 0, 0, 0, 1]);
const MESH = { ball: () => ball(LOOK.core), ring: clear, back };
for (const k of [1, 2, 3]) Object.assign(MESH, { ['side' + k]: () => side(PIECE[k], k, .25), ['body' + k]: () => body(k), ['plate' + k]: () => side(plate(k), k, HALF - THICK), ['frame' + k]: () => frame(k, -.1, .004, .012), ['line' + k]: () => frame(k, -.13, .034, .01) });
/** The matrix (column by column) that turns z to this direction. */
const facing = n => { const u = n[1] ? [1, 0, 0] : [0, 1, 0], v = [n[1] * u[2] - n[2] * u[1], n[2] * u[0] - n[0] * u[2], n[0] * u[1] - n[1] * u[0]]; return [...u, ...v, ...n]; };
const ONE = [1, 0, 0, 0, 1, 0, 0, 0, 1];
function rotation(axis, angle) { const m = [...ONE], i = (axis + 1) % 3, j = (axis + 2) % 3, c = Math.cos(angle), s = Math.sin(angle); m[i * 3 + i] = c; m[i * 3 + j] = s; m[j * 3 + i] = -s; m[j * 3 + j] = c; return m; }

let shared = null;
const NET = {}, NONE = Array(9).fill(0);                                            // the nets stay when the phone takes the picture away
class Scene {
  constructor() {
    this.el = document.createElement('canvas');
    this.el.addEventListener('webglcontextlost', () => document.dispatchEvent(new Event('picturelost')));
    const g = this.g = this.el.getContext('webgl2', { antialias: true, alpha: true, preserveDrawingBuffer: true });
    if (!g) throw new Error("This browser can't draw the cube (no WebGL).");
    const p = g.createProgram();
    for (const [t, s] of [[g.VERTEX_SHADER, VERTEX], [g.FRAGMENT_SHADER, PIXEL]]) { const x = g.createShader(t); g.shaderSource(x, s); g.compileShader(x); if (!g.getShaderParameter(x, g.COMPILE_STATUS)) throw new Error(g.getShaderInfoLog(x)); g.attachShader(p, x); }
    g.linkProgram(p); g.useProgram(p);
    this.u = Object.fromEntries(['turn', 'spin', 'place', 'grow', 'view', 'sides', 'outer', 'deep', 'pixel', 'colour', 'kind'].map(n => [n, g.getUniformLocation(p, n)]));
    this.mesh = {};
    for (const [n, make] of Object.entries(MESH)) {
      const v = NET[n] ??= new Float32Array(make()), a = g.createVertexArray(); g.bindVertexArray(a); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, v, g.STATIC_DRAW);
      for (const [k, at] of [['at', 0], ['normal', 12]]) { const l = g.getAttribLocation(p, k); g.enableVertexAttribArray(l); g.vertexAttribPointer(l, 3, g.FLOAT, false, 24, at); }
      this.mesh[n] = [a, v.length / 6];
    }
    g.enable(g.DEPTH_TEST); g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA);
  }
  /** sides: the colours of the sides that look to x, y and z, outer: which of them there are (1 or 0), deep: how far down the colour goes; plain: a colour without light. While `rim` is on, everything is drawn a little bigger in the colour of the rim. */
  put(mesh, colour, { place = [0, 0, 0], spin = ONE, turn = ONE, sides = null, outer = [0, 0, 1], deep = 1, alpha = 1, plain = false } = {}) {
    const { g, u, rim } = this, [a, n] = this.mesh[mesh];
    g.uniformMatrix3fv(u.turn, false, turn); g.uniformMatrix3fv(u.spin, false, spin); g.uniform3fv(u.place, place); g.uniform1f(u.grow, rim);
    g.uniformMatrix3fv(u.sides, false, sides || NONE); g.uniform3fv(u.outer, outer); g.uniform1f(u.deep, deep); g.uniform4f(u.colour, ...(rim ? LIN.rim : colour), alpha); g.uniform1f(u.kind, rim || plain ? 2 : sides ? 1 : 0); g.bindVertexArray(a); g.drawArrays(g.TRIANGLES, 0, n);
  }
  /** Draws the rim of these bodies, behind all that follows. */
  rimmed(draw) { const { g } = this; this.rim = Math.max(RIM, 1.1 / this.s) + LESS; g.disable(g.DEPTH_TEST); draw(); g.enable(g.DEPTH_TEST); this.rim = 0; }
  /** s: pixels for one unit; [ox, oy]: where the middle of the cube is. */
  start(w, h, s, ox, oy) {
    const { g } = this; this.s = s; this.rim = 0;
    if (this.el.width < w || this.el.height < h) { this.el.width = Math.max(w, this.el.width); this.el.height = Math.max(h, this.el.height); }
    g.viewport(0, this.el.height - h, w, h); g.clearColor(0, 0, 0, 0); g.clear(g.COLOR_BUFFER_BIT | g.DEPTH_BUFFER_BIT);
    g.uniform1f(this.u.pixel, 1.2 / s); g.uniform4f(this.u.view, 2 * s / w, 2 * s / h, 2 * ox / w - 1, 1 - 2 * oy / h);
  }
}
/** One for the whole page. A phone may take it away while the page is in the background: then a new one (Boaz, issue 100). Null: there is none now, ask again later. A browser that never had one: an error. */
export function scene() {
  if (shared && !shared.g.isContextLost()) return shared;
  try { return shared = new Scene(); } catch (e) { if (!shared) throw e; return null; }
}

/** Every square: the kind of its piece (how many sides it has) and how its net comes to its place: z is the way that it looks, y and x go out of the cube where the piece has more sides. */
const WAY = Object.fromEntries(CELLS.map(id => {
  const p = PLACE[id], k = SPIN[id].findIndex(Boolean), others = [0, 1, 2].filter(i => i !== k).sort((a, b) => abs(p[a]) - abs(p[b])), kind = p.filter(Boolean).length, spin = Array(9).fill(0);
  [...others, k].forEach((axis, i) => { spin[i * 3 + axis] = p[axis] || 1; });
  return [id, { kind, spin, axes: [...others, k], outer: [+(kind > 2), +(kind > 1), 1], deep: kind > 1 ? DEPTH.piece : DEPTH.centre }];
}));
const AT = Object.fromEntries(CELLS.map(id => [PLACE[id].join() + '|' + SPIN[id].findIndex(Boolean), id]));       // place and axis -> the square there
const BODIES = [...new Map(CELLS.map(id => [PLACE[id].join(), id])).values()];      // one square of each piece
const seen = (turn, n) => [0, 1, 2].reduce((s, r) => s + turn[r] * n[0] + turn[3 + r] * n[1] + turn[6 + r] * n[2], 0) > -.01;
const coloured = (id, shown) => WAY[id].axes.flatMap((axis, i) => (WAY[id].outer[i] ? LIN[shown(AT[PLACE[id].join() + '|' + axis])] : [0, 0, 0]));
const outlined = (S, m, id, how) => { for (const [mesh, colour] of [['line', m.colour === 'orange' ? 'edge' : 'line'], ['frame', m.colour]]) S.put(mesh + WAY[id].kind, LIN[colour], { ...how, alpha: m.alpha ?? 1, plain: true }); };

/** The cube itself. shown(id) = the letter of its colour or 'grey'; marks: [{ids, colour, alpha, still}], still: it doesn't go with the layer; t: {axis, layers, angle} while a layer turns. */
export function solid(S, shown, marks, t) {
  const moved = t && rotation(t.axis, t.angle), turnOf = p => (t && t.layers.includes(p[t.axis]) ? moved : ONE);
  const bodies = () => { for (const id of BODIES) S.put('body' + WAY[id].kind, LIN.inside, { place: PLACE[id], spin: WAY[id].spin, turn: turnOf(PLACE[id]) }); };
  S.rimmed(bodies);
  for (const id of CELLS) { const turn = turnOf(PLACE[id]), { kind, spin, outer, deep } = WAY[id]; if (seen(turn, SPIN[id])) S.put('side' + kind, LIN.inside, { place: PLACE[id], spin, turn, outer, deep, sides: coloured(id, shown) }); }
  bodies(); S.put('ball', LIN.inside);
  if (t) for (const id of BODIES) if (WAY[id].kind === 3) {                          // the clear rings on the inner side of the corner pieces, where a layer is on its way
    const p = PLACE[id], n = [0, 0, 0]; n[t.axis] = -p[t.axis];
    if (seen(ONE, n)) S.put('ring', LIN.ring, { place: p.map((v, i) => (i === t.axis ? v * (1 - HALF) : v * (1 + RING.out))), spin: facing(n), turn: turnOf(p) });
  }
  for (const m of marks) for (const id of m.ids) outlined(S, m, id, { place: PLACE[id], spin: WAY[id].spin, turn: m.still ? ONE : turnOf(PLACE[id]) });
}
const hidden = id => SPIN[id].some(v => v < 0), HIDDEN = CELLS.filter(hidden);
/** Where a square of a floating face is: it looks to the cube, and its thickness goes away from it, so z of the net is turned round. */
const afloat = id => ({ place: PLACE[id].map((v, i) => (SPIN[id][i] ? SPIN[id][i] * (1.5 + OUT + HALF) : v)), spin: WAY[id].spin.map((v, i) => (i > 5 ? -v : v)) });
/** The three hidden faces: plates that float beside the cube, seen from inside, as if through the cube. */
export function floating(S, shown) {
  const plates = rim => { for (const id of HIDDEN) S.put('plate' + WAY[id].kind, LIN.inside, { ...afloat(id), sides: rim ? null : [0, 0, 0, 0, 0, 0, ...LIN[shown(id)]] }); };
  S.rimmed(() => plates(true)); plates(false);
  for (const n of [[-1, 0, 0], [0, 0, -1], [0, -1, 0]]) S.put('back', LIN.inside, { place: n.map(v => v * (1.5 + OUT + THICK * .9)), spin: facing(n.map(v => -v)) });
}
/** The outlines on them. */
export function outlines(S, marks) { for (const m of marks) for (const id of m.ids) if (hidden(id)) outlined(S, m, id, afloat(id)); }
