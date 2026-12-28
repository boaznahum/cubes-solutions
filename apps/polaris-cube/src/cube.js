// The Polaris as 38 pieces, each with the matrix that takes it from its place in the solved cube to where it is now. No picture here: this file also runs without a page.
// Moves, sequences and shapes come from the guide (guide.js). It is the clips' way to move: tools/polaris-cube/video/moves.py.
import { GUIDE } from './guide.js';

export const AXIS = { U: [0, 1, 0], D: [0, -1, 0], F: [0, 0, 1], B: [0, 0, -1], R: [1, 0, 0], L: [-1, 0, 0] };
export const PIECES = Object.keys(GUIDE.pieces), ONE = [1, 0, 0, 0, 1, 0, 0, 0, 1];      // a matrix is written row by row
const kind = q => q.split(':')[0], turnedBack = m => [0, 3, 6, 1, 4, 7, 2, 5, 8].map(i => m[i]);
const POINTS = Object.fromEntries(PIECES.map(q => [q, Object.values(GUIDE.pieces[q].faces).flatMap(f => f.flatMap((_, i) => (i % 3 ? [] : [f.slice(i, i + 3)])))]));
export const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
export const times = (a, b) => [0, 3, 6].flatMap(r => [0, 1, 2].map(c => a[r] * b[c] + a[r + 1] * b[c + 3] + a[r + 2] * b[c + 6]));
export const on = (m, v) => [0, 3, 6].map(r => m[r] * v[0] + m[r + 1] * v[1] + m[r + 2] * v[2]);
/** Anticlockwise about an axis, seen from outside. */
export function spin(axis, degrees) {
  const l = Math.hypot(...axis), [x, y, z] = axis.map(v => v / l), a = degrees * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), d = 1 - c;
  return [c + x * x * d, x * y * d - z * s, x * z * d + y * s, y * x * d + z * s, c + y * y * d, y * z * d - x * s, z * x * d - y * s, z * y * d + x * s, c + z * z * d];
}
/** 'URF' or 'urf' -> [1, 1, 1] */
export const corner = name => [...name.toUpperCase()].reduce((v, f) => v.map((x, i) => x + AXIS[f][i]), [0, 0, 0]);
export const nameOf = v => `${v[1] > 0 ? 'U' : 'D'}${v[0] > 0 ? 'R' : 'L'}${v[2] > 0 ? 'F' : 'B'}`;
export const CORNERS = ['URF', 'URB', 'ULF', 'ULB', 'DRF', 'DRB', 'DLF', 'DLB'].map(corner);

/** A Polaris: pose {piece: matrix}, whole: how the whole cube was turned, open: are the corners twisted half a click?, moves: what was done so far, in the letters of the first hold. */
export const solved = () => ({ pose: Object.fromEntries(PIECES.map(q => [q, ONE])), whole: ONE, open: false, moves: [] });

/** The corner in whose cap this corner piece or leaf is now. */
export const cap = (m, q) => { const v = on(m, GUIDE.pieces[q].middle); return CORNERS.reduce((a, b) => (dot(v, b) > dot(v, a) ? b : a)); };
/** The pieces on this corner's side of its cut. It refuses when a piece stands in the cut: then the real puzzle doesn't turn either. */
function half(cube, axis) {
  const out = [], stuck = [];
  for (const q of PIECES) {
    const d = POINTS[q].map(v => dot(on(cube.pose[q], v), axis)), low = Math.min(...d), high = Math.max(...d);
    if (low < -1e-6 && high > 1e-6) stuck.push(q); else if (high > 1e-6) out.push(q);
  }
  if (stuck.length) throw new Error(`${nameOf(axis)} can't turn: ${stuck.length} pieces stand in its cut. First twist all corners half a click.`);
  return out;
}
/** Another hold: 'RF' = the face that is on the right now comes to the top, the front stays in front. -> [axis, degrees anticlockwise], the shortest way. */
export function held(what) {
  const up = AXIS[what[0]], front = AXIS[what[1]], right = [up[1] * front[2] - up[2] * front[1], up[2] * front[0] - up[0] * front[2], up[0] * front[1] - up[1] * front[0]], m = [...right, ...up, ...front];
  if (dot(up, front)) throw new Error(`No such hold: ${what}`);
  const degrees = Math.round(Math.acos((m[0] + m[4] + m[8] - 1) / 2) * 180 / Math.PI); if (!degrees) return [AXIS.U, 0];
  if (degrees < 180) return [[m[7] - m[5], m[2] - m[6], m[3] - m[1]], degrees];
  const row = [0, 1, 2].find(i => m[4 * i] > -1); return [[0, 1, 2].map(i => m[3 * row + i] + (i === row)), 180];
}
/** One step of a sequence, {kind, what} -> {at(f): the pose when the part f of it is done, moving: its pieces, next: the cube after it}. */
export function step(cube, { kind: k, what }) {
  let about;                                                        // piece -> [axis, degrees], or null: it stays
  const next = { ...cube, moves: cube.moves };
  if (k === 'all') {
    if (Math.abs(what) !== 60 || what > 0 === cube.open) throw new Error(cube.open ? 'The corners are twisted already.' : 'The corners go half a click, 60 degrees.');
    about = q => (kind(q) === 'star' ? null : [cap(cube.pose[q], q), what]); next.open = what > 0;
  } else if (k === 'cube') {
    about = () => [AXIS.U, what]; next.whole = times(spin(AXIS.U, what), cube.whole).map(x => Math.round(x));
  } else if (k === 'hold') {
    const [axis, degrees] = held(what); about = () => [axis, degrees]; next.whole = times(spin(axis, degrees), cube.whole).map(x => Math.round(x));
  } else {
    if (k !== 'turn' && k !== 'twist') throw new Error(`No such step: ${k}`);
    if (!cube.open) throw new Error('Nothing turns in the cube shape. First twist all corners half a click.');
    const back = what.endsWith("'"), axis = corner(what.replace("'", ''));
    const mine = new Set(k === 'turn' ? half(cube, axis) : PIECES.filter(q => kind(q) !== 'star' && dot(cap(cube.pose[q], q), axis) === 3));
    if (mine.size !== (k === 'turn' ? 19 : 4)) throw new Error(`${what} moves ${mine.size} pieces.`);
    about = q => (mine.has(q) ? [axis, back ? 120 : -120] : null);
    const name = nameOf(on(turnedBack(cube.whole), axis));
    next.moves = [...cube.moves, (k === 'turn' ? name : name.toLowerCase()) + (back ? "'" : '')];
  }
  const how = Object.fromEntries(PIECES.map(q => [q, about(q)]));
  const at = part => { const f = part * part * part * (part * (6 * part - 15) + 10); return Object.fromEntries(PIECES.map(q => [q, how[q] ? times(spin(how[q][0], how[q][1] * f), cube.pose[q]) : cube.pose[q]])); };      // it begins and ends softly, as in the clips
  next.pose = at(1);
  return { at, next, moving: PIECES.filter(q => how[q]) };
}
export const CLIPS = GUIDE.clips;
/** For the test: at the start and after each step of a sequence ('stars', 'elevator') the moves so far, the whole cube's matrix, are the corners twisted?, and the 38 matrices. The same as rests() of moves.py. */
export function rests(name) {
  let cube = solved(); const out = [], add = () => out.push({ moves: cube.moves.join(' '), whole: cube.whole, open: cube.open, pose: cube.pose });
  add(); for (const s of CLIPS[name].steps) { cube = step(cube, s).next; add(); }
  return out;
}
