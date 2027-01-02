// The barrel drawn live with WebGL: its plastic in the light of a room, the seams and the outlines. The numbers of its look are in look.js, the shape of the pieces in shape.js.
// One hidden canvas draws for every barrel on the page: a phone allows only a few WebGL canvases.
import { PLACES, ROTATIONS, goesWith, kind } from './barrel.js';
import { LOOK } from './look.js';
import { DEEP, DROP, END, POWER, SIDE, home, net } from './shape.js';
import { Canvas, ONE, linear, only, rgb } from '../../shared/gl.js';
import { PINK, RIM_WHITE } from '../../shared/marks.js';

const light = h => linear(rgb(h)), PAINT = Object.fromEntries(Object.entries(LOOK.colours).map(([k, l]) => [k, l.map(light)])), BLACK = light(LOOK.black), RIM = light(LOOK.rim);
const MARK = { orange: [PINK, RIM_WHITE], cyan: ['#00c3f5', '#1b1b19'] }, RING = Object.fromEntries(Object.entries(MARK).map(([k, l]) => [k, l.map(h => rgb(h).map(v => v / 255))]));
const [yaw, pitch] = LOOK.eye.map(d => d * Math.PI / 180), times = (m, v) => [0, 1, 2].map(i => m[i] * v[0] + m[3 + i] * v[1] + m[6 + i] * v[2]);
export const EYE = [Math.sin(yaw) * Math.cos(pitch), Math.sin(pitch), Math.cos(yaw) * Math.cos(pitch)], RIGHT = [Math.cos(yaw), 0, -Math.sin(yaw)], UP = [-Math.sin(yaw) * Math.sin(pitch), Math.cos(pitch), -Math.cos(yaw) * Math.sin(pitch)];
const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
/** Where a point in space is on the picture: across and up, in radii. */
export const flat = p => [dot(RIGHT, p), dot(UP, p)];
/** Does the reader see a surface that looks this way? */
export const seen = n => dot(EYE, n) > 0;

const f = v => v.toFixed(5), v2 = ([x, y]) => `vec2(${f(x)}, ${f(y)})`, v3 = l => `vec3(${l.map(f)})`;
const VERTEX = `#version 300 es
in vec3 at, normal; in float part; uniform mat3 home, turn, see; uniform float grow; uniform vec4 view; out vec3 L, P, W; flat out float S;
void main() { L = at; S = part; P = turn * home * at * grow; W = turn * home * normal; vec3 q = see * P; gl_Position = vec4(q.x * view.x + view.z, q.y * view.y + view.w, -q.z * .3, 1.); }`;
const PIXEL = `#version 300 es
precision highp float; in vec3 L, P, W; flat in float S; uniform mat3 home, turn; uniform vec3 flat_, side, ring[4]; uniform vec2 marks; uniform float kind, mode;                                       // mode: 0 as it is, -1 only its outline, 1 which piece it is, 2 one plain colour
  uniform int far; out vec4 result;
const float Q = .7853982; const vec3 EYE = ${v3(EYE)};
// the nearest point of a line between two points, from p: [to it, how far]
vec3 line(vec2 p, vec2 a, vec2 b) { vec2 e = b - a, d = a + e * clamp(dot(p - a, e) / dot(e, e), 0., 1.) - p; return vec3(d, length(d)); }
vec3 nearer(vec3 a, vec3 b) { return a.z < b.z ? a : b; }
float drop(float a) { return ${f(DROP)} * (1. - pow(abs(a / Q - 1.), ${f(POWER)})); }
// how far this point is from the edge of its field, and the way there, in the chart of the flat end or of the side
vec3 room(vec2 p, bool onEnd) {
  if (onEnd) { bool over = p.x > p.y; if (over) p = p.yx; vec3 d = nearer(line(p, ${v2(END[0])}, ${v2(END[1])}), line(p, ${v2(END[1])}, ${v2(END[2])})); return over ? d.yxz : d; }
  vec3 d = vec3(0., 0., 9.); bool over = p.x > Q; if (over) p.x = 2. * Q - p.x;
  if (kind < 1.5) d = nearer(line(p, ${v2(SIDE[0])}, ${v2(SIDE[1])}), line(p, ${v2(SIDE[1])}, ${v2(SIDE[2])}));
  if (kind != 1.) { float t = 1e-3, k = (drop(p.x + t) - drop(max(p.x - t, 0.))) / (t + min(t, p.x)), l = sqrt(1. + k * k), s = drop(p.x) - p.y; d = nearer(d, vec3(vec2(-k, 1.) * s / (l * l), abs(s) / l)); }
  if (over) d.x = -d.x; return d;
}
float fine(float edge, float v) { float w = max(fwidth(v), 1e-4); return clamp((v - edge) / w + .5, 0., 1.); }
void main() {
  if (mode > 1.5) { result = vec4(pow(side, vec3(1. / 2.2)), 1.); return; }
  vec3 w = normalize(W); bool wall = S > 1.5;
  if (mode > .5) { result = vec4(side.x, (wall ? max(length(L.xz), abs(L.y)) < ${f(DEEP)} ? 3. : 2. : S) * 50. / 255., 1., 1.); return; }      // which piece is here, and which part of it: for taps and for the test
  float facing = dot(w, EYE); bool low = -P.y >= length(P.xz) - .02, out_of = far == 1 ? length(P.xz) > 1.03 : P.y < -1.03 || P.z > .02;
  if (far == 0 && wall && facing < .02) discard;                                         // the back of a wall: the piece itself covers it; and one seen edge-on, its depth is so steep that dots of it come out in front
  if (far > 0) { if (!wall && facing > 0.) discard; if (low != (far == 1) || out_of) { result = vec4(0.); return; } }      // the other hidden side: nothing, but it still covers what is inside
  float deep = max(length(L.xz), abs(L.y)); vec3 base, n = w, mark = vec3(0.); float shade = 1., on = 0.;
  if (wall) { if (facing < 0.) n = -n; base = mix(${v3(BLACK)}, side * .5, smoothstep(${f(DEEP - .015)}, ${f(DEEP + .015)}, deep)); }
  else {
    vec3 a = abs(L), g, rim; bool onEnd = S < .5; float r = length(a.xz), angle = atan(a.x, a.z);
    vec3 d = room(onEnd ? a.xz : vec2(angle, a.y), onEnd); d.xy /= max(d.z, 1e-5);
    vec3 out_ = vec3(a.x, 0., a.z) / max(r, 1e-4), along = vec3(out_.z, 0., -out_.x), s = vec3(L.x < 0. ? -1. : 1., L.y < 0. ? -1. : 1., L.z < 0. ? -1. : 1.);
    g = onEnd ? vec3(d.x, 0., d.y) : along * d.x + vec3(0., d.y, 0.); rim = onEnd ? out_ : vec3(0., 1., 0.);
    float near = 1. - clamp(d.z / ${f(LOOK.round)}, 0., 1.), corner = 1. - clamp((onEnd ? 1. - r : 1. - a.y) / .045, 0., 1.);      // the plastic is round where two pieces meet, and at the rim of the barrel
    vec3 m = (onEnd ? vec3(0., 1., 0.) : out_) + g * near * near * .9 + rim * corner * corner; n = normalize(turn * home * (m * s));
    base = onEnd ? flat_ : side; shade = mix(.16, 1., fine(${f(LOOK.seam)}, d.z));
    if (kind != 1. && a.y < .1 && !onEnd) { float hole = length(vec2(min(angle, 2. * Q - angle), a.y)); shade *= mix(.1, 1., fine(.045, hole)); }      // the small hole in the middle of a side
    for (int i = 0; i < 2; i++) { float q = marks[i]; if (q > 0.) { float inner = 1. - fine(.072, d.z), band = fine(.012, d.z) * (1. - fine(.058, d.z)); mark = mix(mark, mix(ring[2 * i + 1], ring[2 * i], band), inner * q); on = max(on, inner * q); } }
  }
  if (mode < -.5 && (on == 0. || facing < .03)) discard;                                 // only the outline, of what looks to the reader
  vec3 c;
  if (far > 0) c = base * mix(.6, 1., shade) * .92;                                     // seen through the barrel: flat and plain
  else {
    float key = max(dot(n, normalize(vec3(-.45, .75, .65))), 0.), fill = max(dot(n, normalize(vec3(.8, .25, .55))), 0.), sky = .5 + .5 * n.y;
    vec3 h = normalize(normalize(vec3(-.45, .75, .65)) + EYE), h2 = normalize(normalize(vec3(.75, .5, .4)) + EYE);
    float shine = wall ? 0. : .16 * pow(max(dot(n, h), 0.), 38.) + .07 * pow(max(dot(n, h2), 0.), 22.);
    c = (base * (.30 + .18 * sky + .62 * key + .26 * fill) + shine) * shade;
  }
  c = mix(c * 12.92, 1.055 * pow(max(c, 0.), vec3(1. / 2.4)) - .055, step(.0031308, c));
  if (on > 0.) c = mix(c, mark / max(on, 1e-4), on);
  result = vec4(c, 1.);
}`;
const KINDS = ['corner', 'end edge', 'long edge'], NET = {};                        // the nets stay when the phone takes the picture away
const HOME = Object.fromEntries(PLACES.map(p => [p, home(p)])), SPUN = ROTATIONS.map(m => [0, 1, 2].flatMap(j => m.map(r => r[j])));
class Scene extends Canvas {
  constructor() {
    super('the barrel');
    this.u = this.program(VERTEX, PIXEL, ['home', 'turn', 'see', 'grow', 'view', 'flat_', 'side', 'ring', 'marks', 'kind', 'mode', 'far']); this.g.useProgram(this.u.p);
    this.mesh = Object.fromEntries(KINDS.map(k => [k, this.net(this.u.p, NET[k] ??= new Float32Array(net(k)), [['at', 3], ['normal', 3], ['part', 1]])]));
    this.solid(); this.g.uniformMatrix3fv(this.u.see, true, [...RIGHT, ...UP, ...EYE]);
  }
  /** s: pixels for one radius; [ox, oy]: where the middle of the barrel is. */
  start(w, h, s, ox, oy) { const view = this.wipe(w, h, s, ox, oy); this.s = s; this.g.uniform4f(this.u.view, ...view); }
  piece(p, turn, paint, ring) {
    const { g, u } = this, k = kind(p), [a, n] = this.mesh[k];
    g.uniform1f(u.kind, KINDS.indexOf(k)); g.uniformMatrix3fv(u.home, false, HOME[p]); g.uniformMatrix3fv(u.turn, false, turn); g.uniform3fv(u.flat_, paint[0]); g.uniform3fv(u.side, paint[1]);
    const r = ring || []; g.uniform2f(u.marks, ...[0, 1].map(i => (r[i] ? r[i].alpha ?? 1 : 0))); if (r.length) g.uniform3fv(u.ring, [...r, ...r].slice(0, 2).flatMap(m => RING[m.colour].flat()));
    g.bindVertexArray(a); g.drawArrays(g.TRIANGLES, 0, n);
  }
}
export const scene = only(() => new Scene());

const product = (a, b) => [0, 1, 2].flatMap(j => times(a, b.slice(3 * j, 3 * j + 3)));
/** Round this axis (a unit vector), by an angle: by columns. */
export function round([x, y, z], angle) { const c = Math.cos(angle), s = Math.sin(angle), t = 1 - c; return [t * x * x + c, t * x * y + s * z, t * x * z - s * y, t * x * y - s * z, t * y * y + c, t * y * z + s * x, t * x * z + s * y, t * y * z - s * x, t * z * z + c]; }

/** All pieces of this barrel: [piece, how it is turned now, its colour, its outlines]. shown(piece): the name of its colour, or 'grey'. marks: [{at: place, colour: 'orange' or 'cyan', alpha}]. t: {corner (null: the whole barrel), axis, angle} while something turns. */
function pieces(barrel, shown, marks, t) {
  const by = t && round(t.axis, t.angle);
  if (barrel.entries) return barrel.entries.map(({ piece, how, colour, at }) => [piece, by ? product(by, SPUN[how]) : SPUN[how], PAINT[colour], marks.filter(x => x.at === at)]);      // one that is entered by hand and not whole yet (hand.js)
  return PLACES.map((p, i) => { const where = barrel.where(p), m = SPUN[barrel.how[i]]; return [p, t && (!t.corner || goesWith(t.corner, where)) ? product(by, m) : m, PAINT[shown(p)], marks.filter(x => x.at === where && !stays(x, t))]; });
}
/** The outline of a place stands still while the piece in it turns away. */
const stays = (mark, t) => mark.colour === 'cyan' && t?.corner && goesWith(t.corner, mark.at);
/** The barrel itself. */
export function solid(S, barrel, shown, marks = [], t = null) {
  const { g, u } = S, all = pieces(barrel, shown, marks, t); g.uniform1i(u.far, 0);
  g.disable(g.DEPTH_TEST); g.uniform1f(u.mode, 2); g.uniform1f(u.grow, 1 + Math.max(.012, 1.3 / S.s)); for (const [p, m] of all) S.piece(p, m, [RIM, RIM]);
  g.enable(g.DEPTH_TEST); g.uniform1f(u.mode, 0); g.uniform1f(u.grow, 1); for (const l of all) S.piece(...l);
  g.uniform1f(u.mode, -1); g.uniform1f(u.grow, 1.003); for (const m of marks) if (stays(m, t)) S.piece(m.at, ONE, PAINT.grey, [m]);
  g.disable(g.DEPTH_TEST); for (const l of all) if (l[3].length) S.piece(...l); g.enable(g.DEPTH_TEST);      // once more, over everything: a piece that sticks out must not hide the outline of the one behind it
}
/** Which piece is where on a picture of w x h points: a function of [across, down], from the top left: {piece, part: 0 its flat end, 1 its side, 2 a wall, 3 the black inside}, or null. */
export function ids(S, w, h, barrel, t = null) {
  const { g, u } = S, all = pieces(barrel, () => 'grey', [], t), dots = new Uint8Array(w * h * 4); g.uniform1i(u.far, 0); g.uniform1f(u.mode, 1); g.uniform1f(u.grow, 1);
  all.forEach(([p, m], i) => S.piece(p, m, [BLACK, [(i + 1) * 10 / 255, 0, 0]])); g.readPixels(0, S.el.height - h, w, h, g.RGBA, g.UNSIGNED_BYTE, dots);
  return (x, y) => { const k = ((h - 1 - Math.floor(y)) * w + Math.floor(x)) * 4, [id, part, blue] = dots.slice(k, k + 3); return blue < 255 || !id || id % 10 ? null : { piece: PLACES[id / 10 - 1], part: Math.round(part / 50) }; };
}
/** What the reader doesn't see, as if the barrel were of glass: side 'B' the back, 'D' the bottom. Each is drawn where the barrel stands; draw.js puts it beside. */
export function hidden(S, side, barrel, shown, marks = []) {
  const { g, u } = S; g.clearDepth(0); g.clear(g.DEPTH_BUFFER_BIT); g.depthFunc(g.GREATER); g.disable(g.BLEND); g.uniform1i(u.far, side === 'D' ? 1 : 2); g.uniform1f(u.mode, 0); g.uniform1f(u.grow, 1);
  for (const l of pieces(barrel, shown, marks)) S.piece(...l);
  g.depthFunc(g.LESS); g.clearDepth(1); g.enable(g.BLEND);
}
