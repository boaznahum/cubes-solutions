// The hidden faces of the puzzle, and a simple 2x2 cube, as flat drawings in plain colours (#217): the same as in the guide's pictures (its figures.py: flat_face, simple_cube).
// Every face stands near its own side, as large as it is there, only the back one a little smaller (Boaz's choice, 2026-12-30). Its colours are those of the cube shape: the half click of the corners is taken back.
import { AXIS, CORNERS, cap, nameOf, on, step as move } from './cube.js';
import { GUIDE } from './guide.js';
import { camera } from './render.js';
import { AFTER, leafPlace, look } from './see.js';
import { OPEN } from './way.js';

const USUAL = camera(GUIDE.view.yaw, GUIDE.view.pitch); let CAM = USUAL;
/** From where the next drawing looks. Its hidden faces stand at the same places on the screen and look the same as from the usual point of view, like doors that are turned to the reader (Step 3, #227). */
export const lookFrom = view => { CAM = view.yaw === GUIDE.view.yaw && view.pitch === GUIDE.view.pitch ? USUAL : camera(view.yaw, view.pitch); };
/** The middle of a floating face from the middle of the cube, on the picture: [direction in degrees, how far in half edges, its size], the same numbers as in the guide's figures.py (PLACE); OUT: how far out where the arrow of a move stands before it (its OUTER). */
const WHERE = { R: [12, 1.9, 1], B: [126, 2.42, .8], D: [-90, 1.88, 1] }, OUT = { R: 2.65, B: 2.7, D: 2.4 };
export const HIDDEN = Object.keys(WHERE), UNSEEN = 'DRB';      // the sides that we don't see, and the one corner
/** {side: {at: the middle of its floating face, in space, size, on: the same on the picture, right and up}}; out: these stand further out. */
export const places = (out = '') => Object.fromEntries(HIDDEN.map(f => { const [way, near, size] = WHERE[f], a = way * Math.PI / 180, far = out.includes(f) ? OUT[f] : near, on = [far * Math.cos(a), far * Math.sin(a)]; return [f, { at: [0, 1, 2].map(i => CAM[i] * on[0] + CAM[3 + i] * on[1]), size, on }]; }));
const HOME = { O: 'U', R: 'D', Y: 'F', W: 'B', G: 'R', B: 'L' }, PLAIN = '#b8b6b0', BODY = '#222', RIM = '#c2255c';
const ink = (c, pale) => `rgb(${GUIDE.colours[HOME[c]].map(v => (pale ? Math.round(.22 * v + .78 * 235) : v)).join()})`, faceOf = v => Object.keys(AXIS).find(f => AXIS[f].every((x, i) => Math.abs(x - v[i]) < 1e-3));

/** The outline of every place on every face: {U: [{place: 'URF', side: 'U', pts}]}; the places are named as in look(). */
const SHAPES = Object.fromEntries(Object.keys(AXIS).map(f => [f, []]));
for (const [q, p] of Object.entries(GUIDE.pieces)) for (const [f, flat] of Object.entries(p.faces)) {
  const [kind, name] = q.split(':'), c = name.slice(0, 3), pts = flat.flatMap((_, i) => (i % 3 ? [] : [flat.slice(i, i + 3)])), first = kind === 'leaf' && [...p.colours].find(x => p.colours.includes(AFTER[c][x]));
  SHAPES[f].push({ kind, pts, place: kind === 'star' ? f : kind === 'corner' ? c : `${c}:${first}`, colour: see => (kind === 'star' ? see[f] : kind === 'corner' ? see[`${c}.${f}`] : see[`${c}:${first}`][f === first ? 0 : 1]) });
}
for (const l of Object.values(SHAPES)) l.sort((a, b) => (a.kind === 'star') - (b.kind === 'star'));

const known = new WeakMap();
/** {see: the colours, at: {place: piece}, of: {piece: place}} of a cube, in the cube shape too. */
export function layout(cube) {
  if (known.has(cube)) return known.get(cube);
  const open = cube.open ? cube : move(cube, OPEN).next, of = Object.fromEntries(Object.entries(open.pose).map(([q, m]) => [q, q.startsWith('star') ? faceOf(on(m, AXIS[q.slice(5)])) : q.startsWith('leaf') ? leafPlace(open, q) : nameOf(cap(m, q))]));
  const out = { see: look(open), of, at: Object.fromEntries(Object.entries(of).map(([q, p]) => [p, q])) }; known.set(cube, out); return out;
}
const path = (g, pts) => { g.beginPath(); pts.forEach((p, i) => (i ? g.lineTo(...p) : g.moveTo(...p))); g.closePath(); };
/** The same with round corners. */
const soft = (g, pts, r) => { const n = pts.length, to = (a, b) => a.map((v, i) => v + (b[i] - v) * r); g.beginPath(); pts.forEach((p, i) => { const a = to(p, pts[(i + n - 1) % n]), b = to(p, pts[(i + 1) % n]); if (i) g.lineTo(...a); else g.moveTo(...a); g.quadraticCurveTo(...p, ...b); }); g.closePath(); };
const facing = v => { const on = [0, 3, 6].map(r => USUAL[r] * v[0] + USUAL[r + 1] * v[1] + USUAL[r + 2] * v[2]); return [0, 1, 2].map(i => CAM[i] * on[0] + CAM[3 + i] * on[1] + CAM[6 + i] * on[2]); };
const moved = (p, f, { at, size }) => { const v = p.map((v, i) => (v - AXIS[f][i]) * size); return (CAM === USUAL ? v : facing(v)).map((v, i) => v + at[i]); }, slid = (at, f, place) => p => at(place ? moved(p, f, place) : p);
/** One face of the puzzle at its place (of places()). at: a point of the puzzle -> pixels; s: half an edge in pixels; grey(piece); marks: [[place, colour, alpha]] get an outline. */
export function face(g, at, lay, f, { place, s, grey = () => false, pale = null, marks = [] }) {
  const to = slid(at, f, place), a = Object.keys(AXIS).filter(x => AXIS[x].every((v, i) => !v || !AXIS[f][i])), u = AXIS[a[0]], v = AXIS[a.find(x => AXIS[x].every((n, i) => !n || !u[i]))], corner = (x, y) => to(AXIS[f].map((n, i) => n + x * u[i] + y * v[i]));
  g.save(); g.lineJoin = 'round'; g.fillStyle = g.strokeStyle = BODY; g.lineWidth = .035 * s; path(g, [corner(-1, -1), corner(1, -1), corner(1, 1), corner(-1, 1)]); g.fill(); g.stroke();
  for (const p of SHAPES[f]) { path(g, p.pts.map(to)); g.fillStyle = grey(lay.at[p.place]) ? PLAIN : ink(p.colour(lay.see), pale?.(lay.at[p.place])); g.fill(); g.stroke(); }
  for (const [name, colour, alpha = 1] of marks) for (const p of SHAPES[f]) if (p.place === name) { g.globalAlpha = alpha; for (const [c, w] of [['#fff', .1], [colour, .06]]) { g.strokeStyle = c; g.lineWidth = w * s; path(g, p.pts.map(to)); g.stroke(); } }
  g.restore();
}
/** The middle of a place on its floating face, a point in space: where an arrow ends. */
export function placed(name, stand) { const f = HIDDEN.find(x => SHAPES[x].some(p => p.place === name)), pts = SHAPES[f].find(p => p.place === name).pts; return moved([0, 1, 2].map(i => pts.reduce((o, p) => o + p[i], 0) / pts.length), f, stand[f]); }
/** One face of a simple 2x2 cube with the same corners. place: the floating one. only: these places have their colour. */
export function plain(g, at, lay, f, { place = null, only = null }) {
  const to = slid(at, f, place), l = CORNERS.map(nameOf).filter(c => c.includes(f)), axes = [0, 1, 2].filter(i => !AXIS[f][i]);
  const box = (x, y, lo, hi) => [[lo, lo], [hi, lo], [hi, hi], [lo, hi]].map(([a, b]) => { const p = [...AXIS[f]]; p[axes[0]] = x * a; p[axes[1]] = y * b; return to(p); });
  g.save(); g.fillStyle = BODY; path(g, box(1, 1, -1, 1)); g.fill();
  for (const c of l) { const v = [...c].reduce((o, x) => o.map((n, i) => n + AXIS[x][i]), [0, 0, 0]); soft(g, box(v[axes[0]], v[axes[1]], .045, .955), .13); g.fillStyle = only && !only.includes(c) ? PLAIN : ink(lay.see[`${c}.${f}`]); g.fill(); }
  g.restore();
}
/** A number in a white disc. */
export function disc(g, [x, y], text, r) {
  g.save(); g.beginPath(); g.arc(x, y, r, 0, 7); g.fillStyle = '#fff'; g.fill(); g.strokeStyle = RIM; g.lineWidth = r / 6; g.stroke(); g.fillStyle = '#161614'; g.font = `700 ${1.35 * r}px system-ui, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(text, x, y + .07 * r); g.restore();
}
/** A small sign on a star, as in the guide (badge in figures.py): "safe" a lock, it doesn't move; "yes" a green tick, in place; "no" a red cross. */
export function badge(g, [x, y], kind, r, alpha = 1) {
  const ink = { safe: '#1a1a1a', yes: '#14833b', no: '#c4161c' }[kind], line = l => { g.beginPath(); l.forEach(([a, b], i) => g[i ? 'lineTo' : 'moveTo'](a * r, b * r)); g.stroke(); };
  g.save(); g.globalAlpha *= alpha; g.translate(x, y); g.beginPath(); g.arc(0, 0, 1.14 * r, 0, 7); g.fillStyle = '#fff'; g.fill(); g.beginPath(); g.arc(0, 0, .93 * r, 0, 7); g.fillStyle = kind === 'safe' ? '#fff' : ink; g.fill(); g.strokeStyle = ink; g.lineWidth = .14 * r; g.stroke();
  if (kind === 'safe') { g.lineWidth = .18 * r; g.beginPath(); g.moveTo(-.25 * r, 0); g.lineTo(-.25 * r, -.3 * r); g.arc(0, -.3 * r, .25 * r, Math.PI, 0); g.lineTo(.25 * r, 0); g.stroke(); g.fillStyle = ink; g.fillRect(-.47 * r, -.1 * r, .94 * r, .66 * r); }
  else { g.strokeStyle = '#fff'; g.lineWidth = .3 * r; g.lineJoin = 'round'; if (kind === 'yes') line([[-.45, .02], [-.12, .36], [.46, -.34]]); else { line([[-.36, -.36], [.36, .36]]); line([[-.36, .36], [.36, -.36]]); } }
  g.restore();
}
/** The place of a number on a floating face, over the corner c. */
export const onFace = (c, f, wide, place) => moved(c.map((v, i) => (AXIS[f][i] ? AXIS[f][i] : v * wide)), f, place);
/** The name of a floating face: [the word, where it begins (or "back" ends, so that it never comes near the cube), from the middle of the face, where it goes from there]; the word "front" from the middle of the cube, beside it; FRONT_D: where the bottom face stands further out, because the arrow is there. */
const NAME = { R: ['right', .07, 1.3, 1], B: ['back', -.1, -1.04, -1], D: ['bottom', .53, -.45, 1] };
export const FRONT = [1.38, -1.46], FRONT_D = [.5, -1.58];
export function called(g, at, f, words, { place, s, colour, size }) { const [name, x, y, way] = NAME[f], [a, b] = at(place.at); word(g, words(name), a + x * s, b - y * s, { colour, size, align: way > 0 ? 'left' : 'right' }); }
export function word(g, text, x, y, { colour, size, bold = 600, align = 'center' }) { g.save(); g.fillStyle = colour; g.font = `${bold} ${size}px system-ui, sans-serif`; g.textAlign = align; g.textBaseline = 'middle'; g.fillText(text, x, y); g.restore(); }

/** How large the cube can be and where its middle is, so that the cube, the floating faces, their names and the word "front" are inside the drawing and clear of the buttons: {s, x, y}. w, h: the drawing; faces: those that are shown; stand: places(); boxes: the buttons, [left, top, right, bottom]; size(s): how large a word is then; without it no words. */
export function room(w, h, faces, stand, { boxes = [], size = null, front = FRONT, pad = 3 } = {}) {
  const pts = [], turn = [...Array(36).keys()].map(i => i / 18 * Math.PI), names = []; for (const a of turn) pts.push([ROUND * Math.cos(a), ROUND * Math.sin(a)]);
  for (const f of faces) {
    const [x, y] = stand[f].on, k = stand[f].size, [u, v] = [0, 1, 2].filter(i => !AXIS[f][i]).map(i => [USUAL[i] * k, USUAL[3 + i] * k]); names.push([x + NAME[f][1], y + NAME[f][2], 1.75 * NAME[f][3]]);
    for (let a = -1; a <= 1; a += .25) for (let b = -1; b <= 1; b += .25) if (Math.max(Math.abs(a), Math.abs(b)) === 1) pts.push([x + a * u[0] + b * v[0], y + a * u[1] + b * v[1]]);
  }
  if (size) names.push([...front, 0]); if (front === FRONT_D) pts.push([2.1, -1], [2.1, -1.75]);      // the arrow at the lower right
  const all = [...pts.map(([x, y]) => [x, y, 0, 0]), ...(size ? names.flatMap(([x, y, m]) => [-1.75, -.9, 0, .9, 1.75].flatMap(i => [-.6, .6].map(j => [x, y, m + i, j]))) : [])];      // the last two: in parts of a word's size
  for (let s = Math.max(w, h); s > 8; s *= .99) {
    const z = size?.(s) || 0, px = all.map(([x, , i]) => x * s + i * z), py = all.map(([, y, , j]) => j * z - y * s), x0 = pad - Math.min(...px), x1 = w - pad - Math.max(...px), y0 = pad - Math.min(...py), y1 = h - pad - Math.max(...py); if (x0 > x1 || y0 > y1) continue;
    for (let i = 0; i <= 12; i++) for (let j = 0; j <= 12; j++) {      // from the middle outwards
      const x = (x0 + x1) / 2 + (x1 - x0) / 2 * (i % 2 ? -1 : 1) * Math.ceil(i / 2) / 6, y = (y0 + y1) / 2 + (y1 - y0) / 2 * (j % 2 ? -1 : 1) * Math.ceil(j / 2) / 6;
      if (!boxes.some(([l, t, r, b]) => px.some((p, n) => x + p > l - pad && x + p < r + pad && y + py[n] > t - pad && y + py[n] < b + pad))) return { s, x, y };
    }
  }
  return { s: 8, x: w / 2, y: h / 2 };
}
const ROUND = 1.62;      // the puzzle on the picture, in half edges
