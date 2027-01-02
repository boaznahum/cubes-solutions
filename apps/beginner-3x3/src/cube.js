// The cube on the screen: 54 squares and the turns. It knows no rules and no solution.
// Squares: face, row, column, as in photos.js and assemble.js. On U row 3 is at the front, on D row 1; B and the others as you look at that face.
// Places: UF, UFR, FR ... as in the guide's marks. A piece is named by its colours, sorted: "BW", "GRW".

export const FACES = 'FRBLUD';
const FIX = { U: [1, 1], D: [1, -1], F: [2, 1], B: [2, -1], R: [0, 1], L: [0, -1] };            // axis, side
const key = p => p.join();
const place = (f, r, c) => { const a = c - 2, b = r - 2; return { F: [a, -b, 1], B: [-a, -b, -1], R: [1, -b, -a], L: [-1, -b, a], U: [a, 1, b], D: [a, -1, -b] }[f]; };

export const CELLS = [], PLACE = {}, SPIN = {};                    // all 54 names; name -> its cubie (x right, y up, z to you); name -> its direction
const CELL_AT = {}, BY_PLACE = {};
for (const f of FACES) for (let r = 1; r < 4; r++) for (let c = 1; c < 4; c++) {
  const id = f + r + c, n = [0, 0, 0];
  n[FIX[f][0]] = FIX[f][1];
  CELLS.push(id); PLACE[id] = place(f, r, c); SPIN[id] = n; CELL_AT[key(PLACE[id]) + '|' + key(n)] = id;
  (BY_PLACE[key(PLACE[id])] = BY_PLACE[key(PLACE[id])] || []).push(id);
}
/** The squares of every edge and corner. */
export const PIECES = Object.values(BY_PLACE).filter(p => p.length > 1);
const ORDER = 'UDFBRL', nameOf = ids => ids.map(id => id[0]).sort((a, b) => ORDER.indexOf(a) - ORDER.indexOf(b)).join('');
const AT = Object.fromEntries(PIECES.map(p => [nameOf(p), Object.fromEntries(p.map(id => [id[0], id]))]));
export const PLACES = Object.keys(AT);                             // UF ... DBL
/** The square of the piece at this place on this face: square('UFR', 'U') = 'U33' */
export const square = (at, face) => AT[at][face];
export const squares = at => Object.values(AT[at]);

function turned(p, ax, k) {
  p = p.slice();
  const [i, j] = [[1, 2], [2, 0], [0, 1]][ax];
  for (let n = 0; n < k; n++) [p[i], p[j]] = [-p[j], p[i]];
  return p;
}
/** A move's axis, layers and quarter turns: U D F B R L, M E S (as L, D and F), x y z; with ' or 2. The method itself has no M, E or S: they are for playing (play.js, #279). */
export function spec(move) {
  const m = /^([UDFBRLMESxyz])(['2]?)$/.exec(move);
  if (!m) throw new Error('unknown move ' + move);
  const times = { '': 1, "'": 3, 2: 2 }[m[2]], n = m[1];
  if ('xyz'.includes(n)) return ['xyz'.indexOf(n), [-1, 0, 1], (3 * times) % 4];
  if (n === 'E') return [1, [0], times];
  if (n === 'M') return [0, [0], times];
  if (n === 'S') return [2, [0], (3 * times) % 4];
  const [ax, side] = FIX[n];
  return [ax, [side], ((side > 0 ? 3 : 1) * times) % 4];
}
/** The way a move goes when it is shown: quarter turns about its axis, with a sign. A double turn goes the way of the single one. */
export const quarters = move => { const k = spec(move)[2]; return k === 2 ? (spec(move[0])[2] === 3 ? -2 : 2) : k === 3 ? -1 : k; };
const TO = {};
/** Where each square goes: {name: new name} */
export function carry(move) {
  if (!TO[move]) {
    const [ax, layers, k] = spec(move), t = TO[move] = {};
    for (const id of CELLS) t[id] = layers.includes(PLACE[id][ax]) ? CELL_AT[key(turned(PLACE[id], ax, k)) + '|' + key(turned(SPIN[id], ax, k))] : id;
  }
  return TO[move];
}

export class Cube {
  /** colours: {name: 'Y' ...} */
  constructor(colours) { this.colours = { ...colours }; }
  copy() { return new Cube(this.colours); }
  turn(moves) {
    for (const m of moves.split(' ').filter(Boolean)) {
      const t = carry(m), c = {};
      for (const id of CELLS) c[t[id]] = this.colours[id];
      this.colours = c;
    }
    return this;
  }
  /** The colour that the piece at this place shows on this face; a centre: see('F', 'F'). */
  see(at, face) { return this.colours[at.length === 1 ? at + '22' : square(at, face)]; }
  piece(at) { return [...at].map(f => this.see(at, f)).sort().join(''); }
  /** Where the piece with these colours is. */
  find(piece) { return PLACES.find(p => p.length === piece.length && this.piece(p) === piece); }
  solved() { return CELLS.every(id => this.colours[id] === this.colours[id[0] + '22']); }
}
/** Solved, yellow on top and blue in front. */
export const SOLVED = Object.fromEntries(CELLS.map(id => [id, { F: 'B', R: 'R', B: 'G', L: 'O', U: 'Y', D: 'W' }[id[0]]]));
