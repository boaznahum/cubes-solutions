// The realistic Polaris, drawn live with WebGL: the pieces, colours and lamps of the guide's pictures and the clips (tools/polaris-cube/real3d.py).
// The three lamps are large, so their shadows are soft. The cube is first drawn from many points of the lamps and of the sky, small and only its depth; a point of the picture is as bright as the part of them that sees it.
// One hidden canvas draws for every Polaris on the page: a phone allows only a few WebGL canvases.
import { GUIDE } from './guide.js';
import { SHAPE } from './shape.js';
import { AXIS, ONE, PIECES, dot, spin, times } from './cube.js';
import { solid, WIDE } from './solid.js';
import { Canvas, linear, only as onlyOne } from '../../shared/gl.js';

const LIN = Object.fromEntries(Object.entries({ ...GUIDE.colours, dark: GUIDE.dark, grey: GUIDE.grey }).map(([k, v]) => [k, linear(v)]));
const PALE = Object.fromEntries(Object.entries(GUIDE.colours).map(([k, c]) => [k, linear(c.map(v => .22 * v + .78 * 235))]));      // as paint() in real3d.py
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], unit = v => { const l = Math.hypot(...v); return v.map(x => x / l); };

/** Where we look from, as in the guide's render.py: rows right, up, towards the eye. yaw: walk round to the right; pitch: rise above. */
export const camera = (yaw, pitch) => times(spin(AXIS.R, pitch), spin(AXIS.U, -yaw));

// ---- the lamps: squares of side 8, 6 away from the middle, one before each face that is seen and a weak one below, if that face isn't seen; and the sky, everywhere. Watts as in real3d.py.
// Each lamp is seen from SIDES x SIDES points of it.
const FAR = 6, HALF = 4, SIDES = [4, 4, 4, 2], TILE = 192, REACH = 1.8;      // REACH: no point of the cube is farther from its middle
const SKY = [...Array(12).keys()].map(i => { const y = 1 - (i + .5) / 6, r = Math.sqrt(1 - y * y), a = i * 2.39996; return [r * Math.cos(a), y, r * Math.sin(a)]; });      // even over the whole ball
const LAMP = SIDES.flatMap((n, k) => Array(n * n).fill(k)), DIRS = LAMP.length + SKY.length, ACROSS = Math.ceil(Math.sqrt(DIRS)), MOST = 24;      // MOST: so many pieces of one kind

const SHADOW = [`#version 300 es
in vec4 at; uniform mat3 pose[${MOST}], from; void main() { vec3 p = from * (pose[gl_InstanceID] * at.xyz); gl_Position = vec4(p.xy / ${REACH}, -p.z / ${REACH}, 1.); }`, `#version 300 es
void main() {}`];
const PICTURE = [`#version 300 es
in vec4 at, normal; uniform mat3 pose[${MOST}], cam; uniform vec4 view; uniform vec3 eye, lamp[4], paint[${MOST * 3}]; uniform int together[${MOST}]; out vec3 N, P, L0, L1, L2, L3, own, ownN, ownEye; flat out vec3 colour;
// The light of a square lamp on a point, for every direction that the surface can have: its product with the normal is the light.
vec3 light(vec3 p, vec3 n) { vec3 u = abs(n.y) > .5 ? vec3(1., 0., 0.) : vec3(0., 1., 0.), w = cross(n, u), sum = vec3(0.); vec3 c[4] = vec3[4](u + w, w - u, -u - w, u - w);
  for (int i = 0; i < 4; i++) { vec3 a = normalize(n * ${FAR}. + c[i] * ${HALF}. - p), b = normalize(n * ${FAR}. + c[(i + 1) % 4] * ${HALF}. - p); sum += normalize(cross(a, b)) * acos(clamp(dot(a, b), -1., 1.)); }
  return sum / 6.2831853; }
void main() { mat3 m = pose[gl_InstanceID]; vec3 p = m * at.xyz; P = p; N = m * normal.xyz; own = abs(at.xyz); ownN = normal.xyz * sign(at.xyz); ownEye = (eye * m) * sign(at.xyz); int c = int(at.w * 32767. + .5); bool strip = c > 2; colour = paint[gl_InstanceID * 3 + c % 3] * (strip ? .25 : 1.); L0 = light(p, lamp[0]); L1 = light(p, lamp[1]); L2 = light(p, lamp[2]); L3 = light(p, lamp[3]);
  vec3 q = cam * p; gl_Position = vec4(q.xy * view.xy + view.zw, -q.z * .2, 1.); if (strip && (together[gl_InstanceID] >> (c / 3 - 1) & 1) == 0) gl_Position = vec4(2., 2., 2., 1.); }`, `#version 300 es
precision highp float; precision highp sampler2DShadow;
in vec3 N, P, L0, L1, L2, L3, own, ownN, ownEye; flat in vec3 colour; uniform vec3 eye, lamp[4]; uniform vec4 power; uniform float alpha, sky; uniform bool flatly; uniform mat3 from[${DIRS}]; uniform sampler2DShadow depth; out vec4 result;
const int LAMP[${LAMP.length}] = int[](${LAMP});
void main() {
  if (flatly) { if (!gl_FrontFacing) discard; float far = max(own.x, max(own.y, own.z)); vec3 side = vec3(greaterThanEqual(own, vec3(far))); result = vec4(step(.1, colour.r) * step(.9, far) * step(.6, dot(side, normalize(ownN))) * step(.25, dot(side, ownEye))); return; }      // only its faces on the outside of the cube, not the walls of its gaps and no face seen almost from the side: one plain shape
  vec3 n = normalize(N); if (dot(n, eye) < 0.) n = normalize(n - eye * dot(n, eye) * 1.01);
  vec4 seen = vec4(0.), all = vec4(1e-4); float free = 0., most = 1e-4;
  for (int i = 0; i < ${DIRS}; i++) {
    float w = dot(n, vec3(from[i][0].z, from[i][1].z, from[i][2].z)); if (w <= 0.) continue;
    vec3 q = from[i] * (P + n * .022) / ${REACH}; vec2 tile = vec2(float(i % ${ACROSS}), float(i / ${ACROSS}));
    float v = texture(depth, vec3((tile + q.xy * .5 + .5) / ${ACROSS}., .5 - q.z * .5 - .003)); if (max(abs(q.x), abs(q.y)) > .99) v = 1.;      // outside the small picture: an arrow far from the cube, nothing is before it
    if (i < ${LAMP.length}) { int k = LAMP[i]; seen[k] += w * v; all[k] += w; } else { free += w * v; most += w; }
  }
  vec4 part = seen / all; float open = (free + dot(seen, vec4(1.))) / (most + dot(all, vec4(1.)));
  vec3 SKY = vec3(.8, .86, 1.) * sky;
  vec4 falls = max(vec4(dot(L0, n), dot(L1, n), dot(L2, n), dot(L3, n)), 0.);
  vec3 come = vec3(dot(falls * part, power)) + SKY * open;
  if (!gl_FrontFacing) { part = vec4(1.); open = 1.; }      // the inside of a piece is only seen through the finest crack between its triangles: no dark dots
  float nv = max(dot(n, eye), 0.), low = pow(1. - nv, 5.), edge = .04 + /*edge*/0.504 * low;
  vec3 back = reflect(-eye, n), shine = SKY * open, clear = SKY * open; float lobe = 0.;      // two glosses, as in the guide's model: a soft one of the plastic, and a thin clear coat that mirrors the lamps
  for (int k = 0; k < 4; k++) { vec3 l = lamp[k]; float d = dot(back, l), t = (${FAR}. - dot(P, l)) / max(d, 1e-3); vec3 hit = abs(P + back * t - l * ${FAR}.); float o = max(hit.x, max(hit.y, hit.z)); float c = step(1e-3, d) / (1. + pow(o / /*wide*/3.4, /*fall*/2.96)); shine += c * power[k] * part[k]; lobe += c; clear += step(1e-3, d) * (1. - smoothstep(3.4, 4.6, o)) * power[k] * part[k]; }
  shine /= max(1., lobe * 1.6);
  vec3 c = colour * (/*far*/0.93 + /*near*/0.102 * nv) * (come + colour * dot(falls, power) * (1. - open) * /*fill*/0.423) + shine * edge + clear * /*coat*/0.405 * (.04 + .96 * low);      // how much falls back for each way of looking, and the glosses: fitted to Blender's pictures (test/shine_fit.cjs). The last part of the first: light that comes from the coloured walls beside it
  c = clamp(c, 0., 1.);
  result = vec4(mix(c * 12.92, 1.055 * pow(c, vec3(1. / 2.4)) - .055, step(.0031308, c)), 1.) * alpha; }`];

const bytes = t => Uint8Array.from(atob(t), c => c.charCodeAt(0));
/** The dark ball in the middle, in the form of SHAPE. */
function ball(r, m = 48, n = 24) {
  const at = [], normal = [], index = [];
  for (let j = 0; j <= n; j++) for (let i = 0; i <= m; i++) { const a = i * 2 * Math.PI / m, b = j * Math.PI / n, u = [Math.sin(b) * Math.cos(a), Math.cos(b), Math.sin(b) * Math.sin(a)]; at.push(...u.map(v => v * r * 32000), 0); normal.push(...u.map(v => v * 127), 0); if (i < m && j < n) { const k = j * (m + 1) + i; index.push(k, k + 1, k + m + 2, k, k + m + 2, k + m + 1); } }
  const points = new Uint8Array(at.length / 4 * 12), A = new Int16Array(at), B = new Int8Array(normal);
  for (let k = 0; k < at.length / 4; k++) { points.set(new Uint8Array(A.buffer, k * 8, 8), k * 12); points.set(new Uint8Array(B.buffer, k * 4, 4), k * 12 + 8); }
  return [points, new Uint16Array(index)];
}
/** The matrix to look from a direction: rows right, up, towards the lamp. */
const lookFrom = d => { const z = unit(d), x = unit(cross(Math.abs(z[1]) < .9 ? [0, 1, 0] : [1, 0, 0], z)); return [...x, ...cross(z, x), ...z]; };

const KINDS = ['star', 'corner', 'leaf'], OF = Object.fromEntries(KINDS.map(k => [k, PIECES.filter(q => q.startsWith(k + ':'))])), SHORT = 32767 / 32000, SIDES_OF = [0, 120, 240].map(d => spin([1, 1, 1], d));      // a stored 32000 is 1; SIDES_OF: the three leaves of a corner, from the stored one
const BODY = ONE.map(v => v * SHORT * WIDE), PURPLE = linear([128, 40, 235]), WHITE = linear([255, 255, 255]);
class Scene extends Canvas {
  constructor() {
    super('the Polaris'); const { g } = this, IN = ['at', 'normal'];
    this.shadow = this.program(...SHADOW, ['pose', 'from'], IN); this.picture = this.program(...PICTURE, ['pose', 'cam', 'view', 'lamp', 'paint', 'together', 'eye', 'power', 'alpha', 'sky', 'flatly', 'from', 'depth'], IN);
    this.mesh = {};
    for (const [name, [points, index]] of Object.entries({ ...Object.fromEntries(Object.entries(SHAPE).filter(([, s]) => s.points).map(([k, s]) => [k, [bytes(s.points), new Uint16Array(bytes(s.triangles).buffer)]])), core: ball(SHAPE.inside) })) {
      const a = g.createVertexArray(); g.bindVertexArray(a); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, points, g.STATIC_DRAW);
      g.bindBuffer(g.ELEMENT_ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ELEMENT_ARRAY_BUFFER, index, g.STATIC_DRAW);
      g.enableVertexAttribArray(0); g.vertexAttribPointer(0, 4, g.SHORT, true, 12, 0); g.enableVertexAttribArray(1); g.vertexAttribPointer(1, 4, g.BYTE, true, 12, 8);
      this.mesh[name] = [a, index.length];
    }
    this.depth = g.createTexture(); g.bindTexture(g.TEXTURE_2D, this.depth); g.texStorage2D(g.TEXTURE_2D, 1, g.DEPTH_COMPONENT16, TILE * ACROSS, TILE * ACROSS);
    for (const [k, v] of [[g.TEXTURE_COMPARE_MODE, g.COMPARE_REF_TO_TEXTURE], [g.TEXTURE_COMPARE_FUNC, g.LEQUAL], [g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR], [g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE]]) g.texParameteri(g.TEXTURE_2D, k, v);
    this.small = g.createFramebuffer(); g.bindFramebuffer(g.FRAMEBUFFER, this.small); g.framebufferTexture2D(g.FRAMEBUFFER, g.DEPTH_ATTACHMENT, g.TEXTURE_2D, this.depth, 0); g.drawBuffers([g.NONE]);
    g.enable(g.DEPTH_TEST); g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA);
  }
  /** The dark strips in the hairlines: only where a leaf and a corner lie side by side now, whichever they are; apart from each other their sides have one colour (as pose() in real3d.py). For each corner three bits, for each leaf one. */
  strips() {
    const at = k => this.of[k].map((_, i) => [...this.placed[k].subarray(i * 9, i * 9 + 9)].map(v => v / SHORT)), corners = at('corner'), leaves = at('leaf'), out = { star: this.of.star.map(() => 0), corner: corners.map(() => 0), leaf: leaves.map(() => 0) };
    corners.forEach((c, i) => { const inv = [0, 3, 6, 1, 4, 7, 2, 5, 8].map(j => c[j]); leaves.forEach((l, j) => { const m = times(inv, l); SIDES_OF.forEach((s, k) => { if (s.reduce((a, v, n) => a + v * m[n], 0) > 1 + 2 * Math.cos(1.5 * Math.PI / 180)) { out.corner[i] |= 1 << k; out.leaf[j] = 1; } }); }); });
    return out;
  }
  /** All pieces of one kind at once. poses: their matrices one after the other; colours: three for each piece */
  put(p, name, poses, colours, together) {
    const { g } = this, [a, n] = this.mesh[name];
    g.uniformMatrix3fv(p.pose, true, poses); if (colours) g.uniform3fv(p.paint, colours); if (together) g.uniform1iv(p.together, together);
    g.bindVertexArray(a); g.drawElementsInstanced(g.TRIANGLES, n, g.UNSIGNED_SHORT, 0, poses.length / 9);
  }
  /** The solid arrows of this picture, and the same a little thicker, for their white edge. */
  bodies(list) {
    const { g } = this; this.arrows = list.length;
    [['arrow', 0], ['edge', .022]].forEach(([name, more]) => {
      if (!list.length) return; const nets = list.map(a => solid(a, more)), at = nets.flatMap(n => n.at), normal = nets.flatMap(n => n.normal), n = at.length / 4, points = new Uint8Array(n * 12), A = new Uint8Array(new Int16Array(at).buffer), B = new Uint8Array(new Int8Array(normal).buffer); let from = 0;
      const index = nets.flatMap(m => { const l = m.index.map(i => i + from); from += m.at.length / 4; return l; }); for (let k = 0; k < n; k++) { points.set(A.subarray(k * 8, k * 8 + 8), k * 12); points.set(B.subarray(k * 4, k * 4 + 4), k * 12 + 8); }
      const old = this.mesh[name], a = old ? old[0] : g.createVertexArray(), [v, w] = old ? old.slice(2) : [g.createBuffer(), g.createBuffer()]; g.bindVertexArray(a); g.bindBuffer(g.ARRAY_BUFFER, v); g.bufferData(g.ARRAY_BUFFER, points, g.DYNAMIC_DRAW); g.bindBuffer(g.ELEMENT_ARRAY_BUFFER, w); g.bufferData(g.ELEMENT_ARRAY_BUFFER, new Uint16Array(index), g.DYNAMIC_DRAW);
      g.enableVertexAttribArray(0); g.vertexAttribPointer(0, 4, g.SHORT, true, 12, 0); g.enableVertexAttribArray(1); g.vertexAttribPointer(1, 4, g.BYTE, true, 12, 8); this.mesh[name] = [a, index.length, v, w];
    });
  }
  /** Lamps before the three faces of the hold that this camera sees; then all their small pictures. pose: {piece: matrix}. */
  light(pose, cam, only = () => true, shade = true) {
    const { g } = this, eye = cam.slice(6), lamps = Object.values(AXIS).map(a => [a, dot(a, eye)]).sort((a, b) => b[1] - a[1]).slice(0, 3).map(a => a[0]).concat([AXIS.D]);      // the fourth: below
    const spread = SIDES.map(n => [...Array(n).keys()].map(i => ((i + .5) / n * 2 - 1) * HALF));
    this.lamps = lamps; this.eye = eye; this.of = Object.fromEntries(KINDS.map(k => [k, OF[k].filter(only)])); this.placed = Object.fromEntries(KINDS.map(k => [k, new Float32Array(this.of[k].flatMap(q => times(pose[q], GUIDE.pieces[q].spin)).map(v => v * SHORT))]));
    this.from = [...lamps.flatMap((l, n) => { const [u, w] = Object.values(AXIS).filter(a => !dot(a, l) && a.some(x => x > 0)); return spread[n].flatMap(a => spread[n].map(b => l.map((x, k) => x * FAR + (a * .966 + b * .259) * u[k] + (b * .966 - a * .259) * w[k]))); }), ...SKY].map(lookFrom);
    if (!shade) return;
    g.useProgram(this.shadow.p); g.bindFramebuffer(g.FRAMEBUFFER, this.small); g.disable(g.BLEND); g.viewport(0, 0, TILE * ACROSS, TILE * ACROSS); g.clear(g.DEPTH_BUFFER_BIT); g.colorMask(false, false, false, false);
    this.from.forEach((m, i) => { g.viewport(i % ACROSS * TILE, Math.floor(i / ACROSS) * TILE, TILE, TILE); g.uniformMatrix3fv(this.shadow.from, true, m); for (const k of KINDS) this.put(this.shadow, k, this.placed[k]); if (this.arrows) this.put(this.shadow, 'arrow', BODY); });
    g.colorMask(true, true, true, true); g.bindFramebuffer(g.FRAMEBUFFER, null);
  }
  /** A new picture of w x h points; scale: points for 1 (half an edge); x, y: where the middle of the cube is. */
  start(w, h, scale, x, y) { this.view = this.wipe(w, h, scale, x, y); }
}
export const scene = onlyOne(() => new Scene());
/** Draws a Polaris into a 2D canvas. how: {scale, x, y: in points of the canvas, yaw, pitch, grey(piece), pale(piece): almost white, what a move leaves in its place, paint(piece, side): another colour for this side, or none: grey}
 *  only(piece): the others are not there. mirror: 'L', 'B' ...: this side as if you saw it through the puzzle, moved to the side that faces us. mask(piece): no picture, only where the outer faces of these pieces are seen: white, all the rest is clear. keep: don't wipe the canvas before. solids: arrows with an axis (arrows.js), as things in the light. */
export function draw(canvas, pose, { scale, x, y, yaw, pitch, grey = () => false, paint = null, pale = () => false, only = null, mirror = null, mask = null, keep = false, solids = [] }) {
  const S = scene(); if (!S) return false;
  const { g, picture: p } = S, cam = camera(yaw, pitch), { width: w, height: h } = canvas;
  if (mirror) { const a = AXIS[mirror], m = [0, 4, 8].reduce((l, i, k) => { l[i] = a[k] ? -1 : 1; return l; }, Array(9).fill(0)); pose = Object.fromEntries(PIECES.map(q => [q, times(m, pose[q])])); }
  S.bodies(solids); S.light(pose, cam, only || undefined, !mask); S.start(w, h, scale, x, y); g.frontFace(mirror ? g.CW : g.CCW);
  g.useProgram(p.p); g.uniformMatrix3fv(p.cam, true, cam); g.uniform4fv(p.view, S.view); g.uniform3fv(p.lamp, S.lamps.flat()); g.uniform3fv(p.eye, S.eye); g.uniform1f(p.alpha, 1);
  g.uniform4fv(p.power, GUIDE.light.watts.map((v, i) => (i === 3 && S.lamps.indexOf(AXIS.D) < 3 ? 0 : v)).map(v => v / (Math.PI * 4 * HALF * HALF))); g.uniform1f(p.sky, GUIDE.light.sky); g.uniformMatrix3fv(p.from, true, S.from.flat()); g.uniform1i(p.depth, 0); g.uniform1i(p.flatly, mask ? 1 : 0);
  if (!only) S.put(p, 'core', ONE.map(v => v * SHORT), (mask ? [0, 0, 0, 0, 0, 0, 0, 0, 0] : [LIN.dark, LIN.dark, LIN.dark].flat()), [0]);
  const strips = S.strips(); for (const k of KINDS) if (S.of[k].length) S.put(p, k, S.placed[k], S.of[k].flatMap(q => [...GUIDE.pieces[q].colours.padEnd(3, GUIDE.pieces[q].colours[0])].flatMap(c => (mask ? (mask(q) ? [1, 1, 1] : [0, 0, 0]) : grey(q) ? LIN.grey : pale(q) ? PALE[c] : paint ? LIN[paint(q, c) || 'grey'] : LIN[c]))), strips[k]);
  if (S.arrows) { S.put(p, 'arrow', BODY, [PURPLE, PURPLE, PURPLE].flat(), [0]); g.enable(g.CULL_FACE); g.cullFace(g.FRONT); S.put(p, 'edge', BODY, [WHITE, WHITE, WHITE].flat(), [0]); g.disable(g.CULL_FACE); }      // of the edge only its far side: it looks out round the arrow
  const o = canvas.getContext('2d'); if (!keep) o.clearRect(0, 0, w, h); o.drawImage(S.el, 0, 0, w, h, 0, 0, w, h);
  return true;
}
