// The cube on the screen: 96 squares and the turns. It knows no rules and no solution. From the 3x3 app's cube.js, with a fourth layer.
// Squares: face, row, column, each 1 to 4. On U row 4 is at the front, on D row 1; B and the others as you look at that face.
// Places: UF, UFR, FR ... as in the 3x3 guide. On an edge place stand two pieces; joined, they are a pair and count as one.

export const FACES = 'FRBLUD';
const FIX = { U: [1, 1], D: [1, -1], F: [2, 1], B: [2, -1], R: [0, 1], L: [0, -1] };            // axis, side
const key = p => p.join(), ALL = [-3, -1, 1, 3];
const place = (f, r, c) => { const a = 2 * c - 5, b = 2 * r - 5; return { F: [a, -b, 3], B: [-a, -b, -3], R: [3, -b, -a], L: [-3, -b, a], U: [a, 3, b], D: [a, -3, -b] }[f]; };

export const CELLS = [], PLACE = {}, SPIN = {};                    // all 96 names; name -> its small cube (x right, y up, z to you); name -> its direction
const CELL_AT = {}, BY_PLACE = {};
for (const f of FACES) for (let r = 1; r < 5; r++) for (let c = 1; c < 5; c++) {
  const id = f + r + c, n = [0, 0, 0];
  n[FIX[f][0]] = FIX[f][1];
  CELLS.push(id); PLACE[id] = place(f, r, c); SPIN[id] = n; CELL_AT[key(PLACE[id]) + '|' + key(n)] = id;
  (BY_PLACE[key(PLACE[id])] = BY_PLACE[key(PLACE[id])] || []).push(id);
}
/** The squares of every single edge piece and corner. */
export const PIECES = Object.values(BY_PLACE).filter(p => p.length > 1);
/** The four centre squares of each face. */
export const MIDDLE = Object.fromEntries([...FACES].map(f => [f, ['22', '23', '32', '33'].map(x => f + x)]));
const ORDER = 'UDFBRL', nameOf = ids => ids.map(id => id[0]).sort((a, b) => ORDER.indexOf(a) - ORDER.indexOf(b)).join('');
const sum = id => PLACE[id].reduce((a, b) => a + b, 0);
/** place -> its pieces, each {face: square}. Two on an edge: first the lower, the left or the back one (as in guides/big-cubes/model.py), then the other. */
export const AT = {};
for (const p of [...PIECES].sort((a, b) => sum(a[0]) - sum(b[0]))) (AT[nameOf(p)] = AT[nameOf(p)] || []).push(Object.fromEntries(p.map(id => [id[0], id])));
export const PLACES = Object.keys(AT), EDGES = PLACES.filter(p => p.length === 2);

function turned(p, ax, k) {
  p = p.slice();
  const [i, j] = [[1, 2], [2, 0], [0, 1]][ax];
  for (let n = 0; n < k; n++) [p[i], p[j]] = [-p[j], p[i]];
  return p;
}
/** A move's axis, layers and quarter turns: U the outer layer, u only the one next to it, Uw both; x y z the whole cube; with ' or 2. */
export function spec(move) {
  const m = /^(?:([UDFBRL])(w?)|([udfbrl])|([xyz]))(['2]?)$/.exec(move);
  if (!m) throw new Error('unknown move ' + move);
  const times = { '': 1, "'": 3, 2: 2 }[m[5]];
  if (m[4]) return ['xyz'.indexOf(m[4]), ALL, (3 * times) % 4];
  const [ax, side] = FIX[m[1] || m[3].toUpperCase()], layers = m[3] ? [side] : m[2] ? [3 * side, side] : [3 * side];
  return [ax, layers, ((side > 0 ? 3 : 1) * times) % 4];
}
/** The way a move goes when it is shown: quarter turns about its axis, with a sign. A double turn goes the way of the single one. */
export const quarters = move => { const k = spec(move)[2]; return k === 2 ? (spec(move.slice(0, -1))[2] === 3 ? -2 : 2) : k === 3 ? -1 : k; };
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
  /** One centre is whole: its four squares have one colour. */
  whole(face) { return MIDDLE[face].every(id => this.colours[id] === this.colours[face + '22']); }
  /** The two pieces of an edge belong together and stand the same way round. A corner: always. */
  joined(at) { return AT[at].every(p => [...at].every(f => this.colours[p[f]] === this.colours[AT[at][0][f]])); }
  /** What a 3x3 shows there: the colour of the corner, the joined pair or the whole centre at this place on this face; null where a pair or a centre isn't whole. */
  see(at, face) { return at.length === 1 ? (this.whole(at) ? this.colours[at + '22'] : null) : this.joined(at) ? this.colours[AT[at][0][face]] : null; }
  open() { return EDGES.filter(e => !this.joined(e)); }
  solved() { return CELLS.every(id => this.colours[id] === this.colours[id[0] + '22']); }
}
/** Solved, yellow on top and blue in front. */
export const SOLVED = Object.fromEntries(CELLS.map(id => [id, { F: 'B', R: 'R', B: 'G', L: 'O', U: 'Y', D: 'W' }[id[0]]]));
