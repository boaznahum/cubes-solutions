// The cube on the screen: 54 squares, the long tiles, and the turns. It knows no rules, no solution, and not where the long tiles lie on the solved cube: that comes from the guide.
// Squares: face, row, column, as in photos.js and assemble.js. On U row 3 is at the front, on D row 1; B and the others as you look at that face.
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
/** The names of all squares of the piece that has this square. */
export const pieceOf = id => BY_PLACE[key(PLACE[id])];
/** corner, edge or centre: a piece with 3, 2 or 1 squares */
export const kind = id => ['', 'centre', 'edge', 'corner'][pieceOf(id).length];

function turned(p, ax, k) {
  p = p.slice();
  const [i, j] = [[1, 2], [2, 0], [0, 1]][ax];
  for (let n = 0; n < k; n++) [p[i], p[j]] = [-p[j], p[i]];
  return p;
}
/** A move's axis, layers and quarter turns: U D F B R L, x y z; with ' or 2. */
export function spec(move) {
  const m = /^([UDFBRLxyz])(['2]?)$/.exec(move);
  if (!m) throw new Error('unknown move ' + move);
  const times = { '': 1, "'": 3, 2: 2 }[m[2]], n = m[1];
  if ('xyz'.includes(n)) return ['xyz'.indexOf(n), [-1, 0, 1], (3 * times) % 4];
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
  /** colours: {name: 'Y' ...}; tiles: the long tiles, each as two names on the same face, for example ['F12', 'F22'] */
  constructor(colours, tiles) { this.colours = { ...colours }; this.tiles = tiles.map(t => [...t]); }
  copy() { return new Cube(this.colours, this.tiles); }
  /** Which squares are one long tile: {name: the other name} */
  long() { return Object.fromEntries(this.tiles.flatMap(([a, b]) => [[a, b], [b, a]])); }
  /** Would this turn cut a long tile? A quarter, a half or a turn back: the same. */
  blocked(move) {
    const [ax, layers] = spec(move);
    return this.tiles.some(([a, b]) => layers.includes(PLACE[a][ax]) !== layers.includes(PLACE[b][ax]));
  }
  /** The long tiles that are in the way of this turn */
  inTheWay(move) { const [ax, layers] = spec(move); return this.tiles.filter(([a, b]) => layers.includes(PLACE[a][ax]) !== layers.includes(PLACE[b][ax])); }
  turn(moves) {
    for (const m of moves.split(' ').filter(Boolean)) {
      if (this.blocked(m)) throw new Error('blocked: ' + m);
      const t = carry(m), c = {};
      for (const id of CELLS) c[t[id]] = this.colours[id];
      this.colours = c; this.tiles = this.tiles.map(p => p.map(id => t[id]));
    }
    return this;
  }
  /** The whole cube as one text: the same text, the same cube */
  look() { return CELLS.map(id => this.colours[id]).join('') + ' ' + this.tiles.map(t => t.slice().sort().join('-')).sort().join(); }
  solved() { return CELLS.every(id => this.colours[id] === this.colours[id[0] + '22']); }
}
