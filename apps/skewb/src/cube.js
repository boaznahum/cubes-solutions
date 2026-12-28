// The Skewb on the screen: 30 squares and the turns. It knows no rules and no solution. The same places and turns as guides/skewb/model.py (test/cube_model.py compares them).
// Places: the 8 corners by their three faces, URF ... DLB (up or down, right or left, front or back), and the 6 centres by their face, U ... L.
// Squares: a centre 'U'; a corner's square: its face, then its place: 'UURF' = the top square of the top front right corner.
export const FACES = 'UDFBRL', AXIS = { U: [0, 1, 0], D: [0, -1, 0], F: [0, 0, 1], B: [0, 0, -1], R: [1, 0, 0], L: [-1, 0, 0] };
export const CORNERS = ['URF', 'ULF', 'URB', 'ULB', 'DRF', 'DLF', 'DRB', 'DLB'], PLACES = [...CORNERS, ...FACES];
const sum = at => [0, 1, 2].map(i => [...at].reduce((s, f) => s + AXIS[f][i], 0)), key = v => v.join();
export const CELLS = [...FACES, ...CORNERS.flatMap(at => [...at].map(f => f + at))];
/** The place that a square is on, where that is (x right, y up, z to you), and the way the square faces. */
export const placeOf = id => (id.length === 1 ? id : id.slice(1)), PLACE = Object.fromEntries(CELLS.map(id => [id, sum(placeOf(id))])), SPIN = Object.fromEntries(CELLS.map(id => [id, AXIS[id[0]]]));
/** The square of the piece at this place on this face. */
export const square = (at, face) => (at.length === 1 ? at : face + at), squares = at => (at.length === 1 ? [at] : [...at].map(f => f + at));
const CELL_AT = Object.fromEntries(CELLS.map(id => [key(PLACE[id]) + '|' + key(SPIN[id]), id]));

/** What a move is. R, L: the half round that top front corner turns by a third. y: the whole Skewb a quarter to the left, side: laid on its side, the top goes to the right, x: tilted back, the front goes to the top (only by hand.js; no guide has it).
 *  {axis, by: the angle (seen from the end of the axis, against the clock), half: only the pieces on that side} */
export function spec(move) {
  const m = /^(R|L|x|y|side)(['2]?)$/.exec(move);
  if (!m || m[2] === '2' && 'RL'.includes(m[1])) throw new Error('unknown move ' + move);
  const times = { '': 1, "'": -1, 2: 2 }[m[2]];
  if ('RL'.includes(m[1])) return { axis: m[1] === 'R' ? [1, 1, 1] : [-1, 1, 1], by: -times * 2 * Math.PI / 3, half: true };
  return { axis: { x: [1, 0, 0], y: [0, 1, 0], side: [0, 0, 1] }[m[1]], by: -times * Math.PI / 2, half: false };
}
export const whole = move => !spec(move).half;
/** A point after a part of a move: f from 0 to 1. */
export function spun({ axis, by }, p, f = 1) {
  const l = Math.hypot(...axis), a = axis.map(v => v / l), c = Math.cos(by * f), s = Math.sin(by * f), d = a.reduce((t, v, i) => t + v * p[i], 0) * (1 - c);
  return [0, 1, 2].map(i => { const j = (i + 1) % 3, k = (i + 2) % 3; return p[i] * c + (a[j] * p[k] - a[k] * p[j]) * s + a[i] * d; });
}
/** Does this place go with the move? */
export const inTurn = ({ axis, half }, at) => !half || sum(at).reduce((s, v, i) => s + v * axis[i], 0) > 0;
const TO = {};
/** Where each square goes: {name: new name} */
export function carry(move) {
  if (!TO[move]) { const t = spec(move), to = v => spun(t, v).map(x => Math.round(x) + 0); TO[move] = Object.fromEntries(CELLS.map(id => [id, inTurn(t, placeOf(id)) ? CELL_AT[key(to(PLACE[id])) + '|' + key(to(SPIN[id]))] : id])); }
  return TO[move];
}
/** Where a piece is after this move. */
export const movedTo = (at, move) => placeOf(carry(move)[square(at, at[0])]);

export class Cube {
  /** colours: {square: 'Y' ...} */
  constructor(colours) { this.colours = { ...colours }; }
  copy() { return new Cube(this.colours); }
  turn(moves) {
    for (const m of moves.split(' ').filter(Boolean)) { const t = carry(m), c = {}; for (const id of CELLS) c[t[id]] = this.colours[id]; this.colours = c; }
    return this;
  }
  /** The colour that the piece at this place shows on this face; a centre: see('F', 'F'). */
  see(at, face) { return this.colours[square(at, face)]; }
  /** A piece is named by its colours, sorted. */
  piece(at) { return squares(at).map(id => this.colours[id]).sort().join(''); }
  find(piece) { return PLACES.find(p => p.length === piece.length && this.piece(p) === piece); }
  solved() { return CELLS.every(id => this.colours[id] === this.colours[id[0]]); }
}
/** Solved, yellow on top and blue in front. */
export const SOLVED = Object.fromEntries(CELLS.map(id => [id, { F: 'B', R: 'R', B: 'G', L: 'O', U: 'Y', D: 'W' }[id[0]]]));
