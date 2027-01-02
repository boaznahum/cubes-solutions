// The realistic cube: a black tower with stickers, in the light of a room, drawn live with WebGL. The numbers of its look are in look.js.
// One hidden canvas draws for every cube on the page: a phone allows only a few WebGL canvases.
import { HALVES, PLACE, PLACES, SPIN, squares } from './cube.js';
import { LOOK } from './look.js';
import { Canvas, ONE, linear, only, rgb, rotation } from '../../shared/gl.js';
import { PINK, RIM_WHITE } from '../../shared/marks.js';

const { edge: EDGE, sticker: STICKER, colours: C } = LOOK;
const PAINT = { Y: C.yellow, W: C.white, B: C.blue, G: C.green, R: C.red, O: C.orange, grey: C.grey, black: LOOK.black, rim: LOOK.rim };
const MARK = { orange: PINK, cyan: '#00c3f5', line: '#1b1b19', edge: RIM_WHITE };
const THICK = .12, RIM = .009;                                                      // a floating face; the rim
export const C30 = Math.cos(Math.PI / 6), FAR = { L: 2.2, B: 2.2, D: 2.1 };            // the hidden faces float so far out that they are just clear of the cube, as in the guide
const LIN = Object.fromEntries(Object.entries({ ...PAINT, ...MARK }).map(([k, v]) => [k, linear(rgb(v))]));
/** A square that looks away from the reader. */
export const hidden = id => SPIN[id].some(v => v < 0);
/** The middle of a square in space, `up` above it; float: on its floating face. */
export const middle = (id, up = 0, float = false) => PLACE[id].map((v, i) => v + SPIN[id][i] * (.5 + up + (float ? FAR[id[0]] : 0)));

const VERTEX = `#version 300 es
in vec3 at, normal; uniform mat3 turn, spin; uniform vec3 place; uniform float grow; uniform vec4 view; out vec3 N, P, L;
void main() { vec3 p = turn * (place + spin * (at + normal * grow)); N = turn * spin * normal; P = p; L = at;
  gl_Position = vec4((p.x - p.z) * ${C30} * view.x + view.z, (p.y - (p.x + p.z) * .5) * view.y + view.w, -(p.x + p.y + p.z) * .03, 1.); }`;
const PIXEL = `#version 300 es
precision highp float; in vec3 N, P, L; uniform mat3 sides; uniform vec4 colour; uniform float kind; out vec4 result;
const vec3 LAMP[3] = vec3[3](vec3(-2., 12., -2.), vec3(-3., 2., 12.), vec3(12., 2., -3.));
void main() {
  if (kind > 1.5) { result = vec4(pow(colour.rgb, vec3(1. / 2.2)) * colour.a, colour.a); return; }
  vec3 base = colour.rgb, a = abs(L), s = colour.rgb; vec2 q; float top;             // which side of the piece this is, and where on it
  if (L.x > max(a.y, a.z)) { s = sides[0]; q = a.yz; top = L.x; } else if (L.y > max(a.x, a.z)) { s = sides[1]; q = a.xz; top = L.y; } else if (L.z > max(a.x, a.y)) { s = sides[2]; q = a.xy; top = L.z; } else { q = vec2(9.); top = 0.; }
  float h = .5 - ${STICKER.inset}, r = ${STICKER.round}, d = length(max(q - (h - r), 0.)) - r, w = max(fwidth(d), 1e-4), on = kind > .5 ? clamp(.5 - d / w, 0., 1.) : 0.;
  base = mix(base, s, on); float dark = mix(1., .72, on * smoothstep(-.03, 0., d));      // the sticker, a little darker at its edge
  vec3 n = normalize(N), eye = normalize(vec3(1.)), back = reflect(-eye, n), light = vec3(.9, .93, 1.) * .34, shine = vec3(0.);
  float edge = .055 + .5 * pow(1. - max(dot(n, eye), 0.), 5.);
  for (int i = 0; i < 3; i++) { vec3 to = LAMP[i] - P; float l = length(to); to /= l;
    light += .7 * max(dot(n, to), 0.) * 144. / (l * l + 12.);
    shine += smoothstep(.6, 1., dot(back, to)) * 1.7; }
  shine += vec3(.9, .93, 1.) * (.25 + .2 * back.y);
  vec3 c = base * light * dark + shine * edge * mix(.7, 1., on);
  result = vec4(mix(c * 12.92, 1.055 * pow(max(c, 0.), vec3(1. / 2.4)) - .055, step(.0031308, c)), 1.) * colour.a; }`;

/** A box with round edges, its middle at 0; half: half its size. */
function box(half, r = EDGE) {
  const V = [], line = h => [-1, -1 + .25 * r / h, -1 + .6 * r / h, -1 + r / h, 0, 1 - r / h, 1 - .6 * r / h, 1 - .25 * r / h, 1].map(v => v * h);
  for (let a = 0; a < 3; a++) for (const s of [-1, 1]) {
    const [b, c] = [(a + 1) % 3, (a + 2) % 3], lb = line(half[b]), lc = line(half[c]);
    const grid = lb.map(u => lc.map(v => { const p = []; p[a] = s * half[a]; p[b] = u; p[c] = v; const core = p.map((x, i) => Math.max(r - half[i], Math.min(half[i] - r, x))), d = p.map((x, i) => x - core[i]), l = Math.hypot(...d) || 1, n = d.map(x => x / l); return [...core.map((x, i) => x + n[i] * r), ...n]; }));
    for (let i = 0; i < lb.length - 1; i++) for (let j = 0; j < lc.length - 1; j++) for (const [k, l] of [[i, j], [i + 1, j], [i + 1, j + 1], [i, j], [i + 1, j + 1], [i, j + 1]]) V.push(...grid[k][l]);
  }
  return V;
}
/** The outline of a square between two lines, from and to: so far inside its edge (below 0: outside). */
function frame(from, to, up) {
  const at = d => [[0, 0, 180], [1, 0, 270], [1, 1, 0], [0, 1, 90]].flatMap(([a, b, t0]) => { const q = Math.max(.1 - d, .02), lo = d + q; return Array.from({ length: 9 }, (_, i) => { const t = (t0 + i * 11.25) * Math.PI / 180; return [(a ? 1 - lo : lo) + q * Math.cos(t) - .5, (b ? 1 - lo : lo) + q * Math.sin(t) - .5]; }); });
  const V = [], a = at(from), b = at(to), n = a.length;
  for (let i = 0; i < n; i++) { const j = (i + 1) % n; for (const p of [a[i], b[i], b[j], a[i], b[j], a[j]]) V.push(...p, .5 + up, 0, 0, 1); }
  return V;
}
const MESH = { piece: () => box([.5, .5, .5]), plate: () => box([.5, .5, THICK / 2]), frame: () => frame(-.026, .079, .012), line: () => frame(-.041, .094, .01) };

const NET = {}, BLACK = Array(9).fill(0);                                           // the nets stay when the phone takes the picture away
class Scene extends Canvas {
  constructor() {
    super('the cube');
    this.u = this.program(VERTEX, PIXEL, ['turn', 'spin', 'place', 'grow', 'view', 'sides', 'colour', 'kind']); this.g.useProgram(this.u.p);
    this.mesh = Object.fromEntries(Object.entries(MESH).map(([n, make]) => [n, this.net(this.u.p, NET[n] ??= new Float32Array(make()))]));
    this.solid();
  }
  /** sides: the colours of the three sides of a piece; plain: a colour without light. While `rim` is on, everything is drawn a little bigger in the colour of the rim, behind all that follows. */
  put(mesh, colour, { place = [0, 0, 0], spin = ONE, turn = ONE, sides = null, alpha = 1, plain = false } = {}) {
    const { g, u, rim } = this, [a, n] = this.mesh[mesh];
    g.uniformMatrix3fv(u.turn, false, turn); g.uniformMatrix3fv(u.spin, false, spin); g.uniform3fv(u.place, place); g.uniform1f(u.grow, rim);
    g.uniformMatrix3fv(u.sides, false, sides || BLACK); g.uniform4f(u.colour, ...(rim ? LIN.rim : colour), alpha); g.uniform1f(u.kind, rim || plain ? 2 : sides ? 1 : 0); g.bindVertexArray(a); g.drawArrays(g.TRIANGLES, 0, n);
  }
  /** Draws the bodies twice: first the rim, then themselves. */
  rimmed(draw) {
    const { g } = this;
    this.rim = Math.max(RIM, 1.1 / this.s); g.disable(g.DEPTH_TEST); draw(); g.enable(g.DEPTH_TEST);
    this.rim = 0; draw();
  }
  /** s: pixels for one unit; [ox, oy]: where the middle of the cube is. */
  start(w, h, s, ox, oy) {
    const { g } = this, view = this.wipe(w, h, s, ox, oy); this.s = s; this.rim = 0;
    g.uniform4f(this.u.view, ...view);
  }
}
export const scene = only(() => new Scene());

const near = p => PLACE[squares(p)[0]].reduce((a, b) => a + b), WHERE = [...PLACES].sort((a, b) => near(b) - near(a)).map(squares);      // the nearest first: what is behind it needs no light
/** A piece has its sides towards +x, +y, +z: here it is mirrored to where it looks. */
const facing = ids => { const m = [1, 0, 0, 0, 1, 0, 0, 0, 1]; for (const id of ids) SPIN[id].forEach((v, i) => { if (v) m[i * 4] = v; }); return m; };
/** For one square: z of the net is the way that it looks (the two others keep their direction). */
const towards = (id, sign = 1) => { const n = SPIN[id], k = n.findIndex(Boolean), m = Array(9).fill(0); m[(k + 1) % 3] = 1; m[3 + (k + 2) % 3] = 1; m[6 + k] = n[k] * sign; return m; };
const outlined = (S, m, id, how) => { for (const [mesh, colour] of [['line', m.colour === 'orange' ? 'edge' : 'line'], ['frame', m.colour]]) S.put(mesh, LIN[colour], { ...how, alpha: m.alpha ?? 1, plain: true }); };

/** The cube itself. shown(id) = the letter of its colour or 'grey'; marks: [{ids, colour, alpha, still}], still: it doesn't go with the layer; t: {axis, layers, angle} while a layer turns. */
export function solid(S, shown, marks, t) {
  const turnOf = id => (t && t.layers.includes(PLACE[id][t.axis]) ? rotation(t.axis, t.angle) : ONE);
  S.rimmed(() => { for (const ids of WHERE) {
    const sides = [...LIN.black, ...LIN.black, ...LIN.black]; for (const id of ids) sides.splice(3 * SPIN[id].findIndex(Boolean), 3, ...LIN[shown(id)]);
    S.put('piece', LIN.black, { place: PLACE[ids[0]], spin: facing(ids), turn: turnOf(ids[0]), sides });
  } });
  const behind = (m, id) => !t && WHERE.find(l => l.includes(id)).every(x => hidden(x) || !m.ids.includes(x));      // nothing of it is in front: its outline would only look out at the cube's edge; its floating face has it
  for (const m of marks) for (const id of m.ids) if (!behind(m, id)) outlined(S, m, id, { place: PLACE[id], spin: towards(id), turn: m.still ? ONE : turnOf(id) });
}
/** The hidden faces: plates that float beside the cube, seen from inside, as if through the cube. faces: only these of them. */
export function floating(S, shown, faces = 'LBD') {
  S.rimmed(() => { for (const id of WHERE.flat()) if (hidden(id) && faces.includes(id[0])) S.put('plate', LIN.black, { place: middle(id, THICK / 2, true), spin: towards(id, -1), sides: [...LIN.black, ...LIN.black, ...LIN[shown(id)]] }); });
}
/** The outlines on them. */
export function outlines(S, marks, faces = 'LBD') { for (const m of marks) for (const id of m.ids) if (hidden(id) && faces.includes(id[0])) outlined(S, m, id, { place: middle(id, .5, true), spin: towards(id, -1) }); }
/** Half the cube, for who needs its shape. */
export { HALVES };
