// The barrel: 20 pieces, the turns, and what a reader sees of them. It knows no rules and no solution. The same as the guide's model.py.
// Places: x right, y up (the barrel's axis), z to you, as on a cube. UFR ... DBL: the 8 corners, UF ... DL: the 8 edges, FR FL BR BL: the 4 middle edges.
// The front is a gap between two columns, with a hole in its middle. A piece has the name of its place in the solved barrel.
// A barrel says how each piece is turned from there: one of 24 rotations. A corner has three ways to lie.
// The two edges of a colour are identical for the reader, and so is the way they lie: an edge that comes to an end of the barrel settles there, as in the solved one (settled). So a barrel with two of them exchanged looks solved, and is.

const range = [-1, 0, 1], sum = v => v.reduce((a, b) => a + Math.abs(b), 0), dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const all = range.flatMap(x => range.flatMap(y => range.map(z => [x, y, z])));
const nameOf = ([x, y, z]) => ['D', '', 'U'][y + 1] + ['B', '', 'F'][z + 1] + ['L', '', 'R'][x + 1];
export const PLACE = Object.fromEntries([...all.filter(v => sum(v) === 3), ...all.filter(v => sum(v) === 2)].map(v => [nameOf(v), v]));      // name -> its direction from the middle
/** All 20, in the order of the model: the corners, then the edges. */
export const PLACES = Object.keys(PLACE), CORNERS = PLACES.slice(0, 8), EDGES = PLACES.slice(8);
export const kind = p => (p.length === 3 ? 'corner' : 'UD'.includes(p[0]) ? 'edge' : 'middle edge');

// --- the colours: seen from outside, an edge at an end has the colour of the corner on its right
export const COLOURS = ['blue', 'yellow', 'green', 'red'];          // clockwise, from the end that is up in the solved barrel
const COLUMN = { FR: 'red', FL: 'blue', BL: 'yellow', BR: 'green' }, AFTER = { U: { FR: 'F', FL: 'L', BL: 'B', BR: 'R' }, D: { FR: 'R', FL: 'F', BL: 'L', BR: 'B' } };
export const COLOUR = {};
for (const [c, colour] of Object.entries(COLUMN)) for (const p of [c, 'U' + c, 'D' + c, 'U' + AFTER.U[c], 'D' + AFTER.D[c]]) COLOUR[p] = colour;

// --- the 24 rotations, each three rows of three
const times = (a, b) => a.map(r => [0, 1, 2].map(j => r[0] * b[0][j] + r[1] * b[1][j] + r[2] * b[2][j] || 0));
const on = (m, v) => m.map(r => dot(r, v) || 0), Y = [[0, 0, 1], [0, 1, 0], [-1, 0, 0]], FLIP = [[-1, 0, 0], [0, -1, 0], [0, 0, 1]];
/** A third of a turn about corner a, clockwise for somebody who looks at that corner from outside. */
const third = a => [0, 1, 2].map(i => [0, 1, 2].map(j => { const v = [0, 0, 0]; v[j] = 1; const cross = [a[1] * v[2] - a[2] * v[1], a[2] * v[0] - a[0] * v[2], a[0] * v[1] - a[1] * v[0]]; return (a[i] * a[j] - v[i] + cross[i]) / 2 || 0; }));
const transposed = m => m[0].map((_, j) => m.map(r => r[j]));
/** ROTATIONS[0]: not turned. */
export const ROTATIONS = [[[1, 0, 0], [0, 1, 0], [0, 0, 1]]];
const NUMBER = new Map(), id = m => NUMBER.get(m.join());
NUMBER.set(ROTATIONS[0].join(), 0);
for (let i = 0; i < ROTATIONS.length; i++) for (const g of [Y, FLIP, transposed(third([1, 1, 1]))]) { const m = times(g, ROTATIONS[i]); if (!NUMBER.has(m.join())) { NUMBER.set(m.join(), ROTATIONS.length); ROTATIONS.push(m); } }
const TIMES = ROTATIONS.map(a => ROTATIONS.map(b => id(times(a, b))));
const GOES = ROTATIONS.map(m => Object.fromEntries(PLACES.map(p => [p, nameOf(on(m, PLACE[p]))])));         // where a place comes to
const LOOKS = { '0,1,0': 'up', '0,-1,0': 'down', '-1,0,0': 'left', '1,0,0': 'right', '0,0,1': 'front', '0,0,-1': 'back' };
const FLAT = ROTATIONS.map(m => ['D', 'U'].map((_, i) => LOOKS[on(m, [0, i * 2 - 1, 0]).join()]));          // where the flat end of a piece looks

// --- the turns
/** The corner that a letter means; clockwise alone, anticlockwise with "'". */
export const CORNER = { R: 'UFR', L: 'UFL', D: 'DFR' };
/** The whole barrel: y = the side on the left comes to the front, y' = the one on the right, y2 = the back; flip = it is turned over, the front stays in front. */
export const WHOLE = { y: Y, y2: times(Y, Y), "y'": transposed(Y), flip: FLIP };
/** A turn: {corner, rotation} or, for the whole barrel, {corner: null, rotation}. R', and also DBL': a corner by its name; those at the bottom, except D, have no letter. */
const SPECS = {};
for (const [m, r] of Object.entries(WHOLE)) SPECS[m] = { corner: null, rotation: id(r) };
for (const c of CORNERS) { const back = third(PLACE[c]), there = transposed(back); for (const n of [c, ...Object.keys(CORNER).filter(k => CORNER[k] === c)]) { SPECS[n] = { corner: c, rotation: id(there) }; SPECS[n + "'"] = { corner: c, rotation: id(back) }; } }
export function spec(move) { const s = SPECS[move]; if (!s) throw new Error('unknown turn ' + move); return s; }
export const isWhole = move => move in WHOLE;
/** Does this place go with the corner? The corner itself and the three edges round it. */
export const goesWith = (corner, place) => corner === place || place.length === 2 && dot(PLACE[corner], PLACE[place]) === 2;
/** Where a place comes to with this turn. */
export const moved = (place, move) => { const { corner, rotation } = spec(move); return !corner || goesWith(corner, place) ? GOES[rotation][place] : place; };
export const words = seq => seq.split(' ').filter(Boolean);
export const inverse = seq => words(seq).reverse().map(m => (m === 'y2' || m === 'flip' ? m : m.endsWith("'") ? m.slice(0, -1) : m + "'")).join(' ');

/** SETTLED[piece][place]: how an edge lies at an end of the barrel: the one of the eight ways to hold a whole barrel that brings it there. */
const HOLDS = ['', 'y', 'y2', "y'"].flatMap(y => ['', 'flip'].map(f => words(`${f} ${y}`).reduce((r, m) => TIMES[spec(m).rotation][r], 0)));
const SETTLED = PLACES.map(p => (kind(p) === 'edge' ? Object.fromEntries(HOLDS.map(r => [GOES[r][p], r])) : {})), settled = (r, i) => SETTLED[i][GOES[r][PLACES[i]]] ?? r;

export class Barrel {
  /** how: for each of PLACES, the piece with that name, the number of its rotation. */
  constructor(how = PLACES.map(() => 0)) { this.how = [...how]; }
  copy() { return new Barrel(this.how); }
  turn(seq) {
    for (const m of words(seq)) { const { corner, rotation } = spec(m); this.how = this.how.map((r, i) => (!corner || goesWith(corner, GOES[r][PLACES[i]]) ? settled(TIMES[rotation][r], i) : r)); }
    return this;
  }
  /** The name of the piece in this place. */
  at(place) { return PLACES[this.how.findIndex((r, i) => GOES[r][PLACES[i]] === place)]; }
  /** Where this piece is. */
  where(piece) { return GOES[this.how[PLACES.indexOf(piece)]][piece]; }
  // what a reader sees of the piece in a place
  shape(place) { return kind(this.at(place)); }
  colour(place) { return COLOUR[this.at(place)]; }
  /** How its edges must be turned now, so that they have settled after this turn: the drawing melts from one to the other. */
  settling(move) { const { corner, rotation } = spec(move), back = spec(inverse(move)).rotation; return new Barrel(this.how.map((r, i) => (corner && goesWith(corner, GOES[r][PLACES[i]]) ? TIMES[back][settled(TIMES[rotation][r], i)] : r))); }
  /** up, down, left, right, front or back: where the flat side of a corner looks. Only a corner has one: else null. */
  flat(place) { const p = this.at(place); return kind(p) !== 'corner' ? null : FLAT[this.how[PLACES.indexOf(p)]]['DU'.indexOf(p[0])]; }
  /** The corners stand alike, and each place has the correct kind of piece in the correct colour. Which of the two edges of a colour it is, nobody sees. */
  solved() { const r = this.how[0]; return CORNERS.every((_, i) => this.how[i] === r) && EDGES.every(p => { const q = this.at(GOES[r][p]); return kind(q) === kind(p) && COLOUR[q] === COLOUR[p]; }); }
  /** The barrel as 20 letters, and back. */
  get key() { return this.how.map(r => String.fromCharCode(97 + r)).join(''); }
  static from(key) {
    const how = [...key].map(c => c.charCodeAt(0) - 97);
    if (how.length !== 20 || how.some(r => !(r >= 0 && r < 24)) || new Set(how.map((r, i) => GOES[r][PLACES[i]])).size !== 20) throw new Error('not a barrel: ' + key);
    return new Barrel(how.map(settled));
  }
}
