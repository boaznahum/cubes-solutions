// The hidden faces of the puzzle, and a simple 2x2 cube, as flat drawings in plain colours (#217): the same as in the guide's pictures (its figures.py: flat_face, simple_cube).
// Every face slides straight out of its own side. Its colours are those of the cube shape: the half click of the corners is taken back.
import { AXIS, CORNERS, cap, nameOf, on, step as move } from './cube.js';
import { GUIDE } from './guide.js';
import { AFTER, leafPlace, look } from './see.js';
import { OPEN } from './way.js';

export const FAR = { R: 2.7, B: 4.9, D: 2.95 }, HIDDEN = Object.keys(FAR), UNSEEN = 'DRB';      // the middle of a floating face from the middle of the cube, in half edges, as in the guide's figures.py; HIDDEN: the sides that we don't see, UNSEEN: the one corner
/** Where the middle of a floating face stands, in space, and its size; test/shadow_try.cjs tries others. */
export const PLACE = Object.fromEntries(HIDDEN.map(f => [f, { at: AXIS[f].map(v => v * FAR[f]), size: 1 }]));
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
const moved = (p, f) => p.map((v, i) => (v - AXIS[f][i]) * PLACE[f].size + PLACE[f].at[i]), slid = (at, f, out) => p => at(out ? moved(p, f) : p);
/** One face of the puzzle. at: a point of the puzzle -> pixels; s: half an edge in pixels; grey(piece); marks: [[place, colour, alpha]] get an outline. */
export function face(g, at, lay, f, { s, grey = () => false, pale = null, marks = [] }) {
  const to = slid(at, f, true), a = Object.keys(AXIS).filter(x => AXIS[x].every((v, i) => !v || !AXIS[f][i])), u = AXIS[a[0]], v = AXIS[a.find(x => AXIS[x].every((n, i) => !n || !u[i]))], corner = (x, y) => to(AXIS[f].map((n, i) => n + x * u[i] + y * v[i]));
  g.save(); g.lineJoin = 'round'; g.fillStyle = g.strokeStyle = BODY; g.lineWidth = .035 * s; path(g, [corner(-1, -1), corner(1, -1), corner(1, 1), corner(-1, 1)]); g.fill(); g.stroke();
  for (const p of SHAPES[f]) { path(g, p.pts.map(to)); g.fillStyle = grey(lay.at[p.place]) ? PLAIN : ink(p.colour(lay.see), pale?.(lay.at[p.place])); g.fill(); g.stroke(); }
  for (const [place, colour, alpha = 1] of marks) for (const p of SHAPES[f]) if (p.place === place) { g.globalAlpha = alpha; for (const [c, w] of [['#fff', .1], [colour, .06]]) { g.strokeStyle = c; g.lineWidth = w * s; path(g, p.pts.map(to)); g.stroke(); } }
  g.restore();
}
/** The middle of a place on its floating face, a point in space: where an arrow ends. */
export function placed(place) { const f = HIDDEN.find(x => SHAPES[x].some(p => p.place === place)), pts = SHAPES[f].find(p => p.place === place).pts; return moved([0, 1, 2].map(i => pts.reduce((o, p) => o + p[i], 0) / pts.length), f); }
/** One face of a simple 2x2 cube with the same corners. only: these places have their colour. */
export function plain(g, at, lay, f, { out = false, only = null }) {
  const to = slid(at, f, out), l = CORNERS.map(nameOf).filter(c => c.includes(f)), axes = [0, 1, 2].filter(i => !AXIS[f][i]);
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
export const onFace = (c, f, wide) => moved(c.map((v, i) => (AXIS[f][i] ? AXIS[f][i] : v * wide)), f);
export const NAME = { R: ['right', .2, 1.14, 'center'], B: ['back', -.3, -1.24, 'center'], D: ['bottom', .75, -.42, 'left'] };
/** The name of a floating face, beside it. */
export function called(g, at, f, words, { s, colour, size }) { const [name, x, y, align] = NAME[f], [a, b] = at(PLACE[f].at); g.save(); g.fillStyle = colour; g.font = `600 ${size}px system-ui, sans-serif`; g.textAlign = align; g.textBaseline = 'middle'; g.fillText(words(name), a + x * s, b - y * s + .3 * size); g.restore(); }
