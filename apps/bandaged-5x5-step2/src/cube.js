// The cube on the screen: 150 squares, the long tiles, and the turns. It knows no rules and no solution.
// Squares are named as in the guide: face, row, column. Held with yellow on top: row 1 is the top row; on U row 5 is at the
// front, on D row 1 is at the front; B and the others are seen as you look at that face.

export const FACES = 'FRBLUD';
const R2 = [-2, -1, 0, 1, 2];
const FIX = { U: [1, 1], D: [1, -1], F: [2, 1], B: [2, -1], R: [0, 1], L: [0, -1] };            // axis, side
const key = p => p.join();

function place(face, r, c) {                                       // row, column (1..5) -> the piece's place (x, y, z)
  const a = c - 3, b = r - 3;
  return { F: [a, -b, 2], B: [-a, -b, -2], R: [2, -b, -a], L: [-2, -b, a], U: [a, 2, b], D: [a, -2, -b] }[face];
}

export const CELLS = [];                                           // all 150 names
export const PLACE = {}, SPIN = {};
const CELL_AT = {};                         // name -> place; name -> normal; place|normal -> name
for (const f of FACES) for (let r = 1; r < 6; r++) for (let c = 1; c < 6; c++) {
  const id = f + r + c, n = [0, 0, 0];
  n[FIX[f][0]] = FIX[f][1];
  CELLS.push(id); PLACE[id] = place(f, r, c); SPIN[id] = n; CELL_AT[key(PLACE[id]) + '|' + key(n)] = id;
}

/** corner, midge (edge middle), wing (edge half), x or t (centre pieces), centre */
export function kind(id) {
  return { '2,2,2': 'corner', '0,2,2': 'midge', '1,2,2': 'wing', '1,1,2': 'x', '0,1,2': 't', '0,0,2': 'centre' }[PLACE[id].map(Math.abs).sort().join()];
}
const BY_PLACE = {};
for (const id of CELLS) (BY_PLACE[key(PLACE[id])] = BY_PLACE[key(PLACE[id])] || []).push(id);
/** The names of all squares of the piece that has this square. */
export const pieceOf = id => BY_PLACE[key(PLACE[id])];
export const PIECES = Object.values(BY_PLACE).filter(p => p.length > 1);

/** The five squares of the next face that touch face f there, in the order of f's rows or columns. side: 'top', 'bottom', 'left', 'right' of f as you look at it. */
export function beside(f, side) {
  const at = { top: '1*', bottom: '5*', left: '*1', right: '*5' }[side], next = pieceOf(f + at.replace('*', 3)).find(id => id[0] !== f)[0];
  return [1, 2, 3, 4, 5].map(k => pieceOf(f + at.replace('*', k)).find(id => id[0] === next));
}

function turned(p, ax, k) {
  p = p.slice();
  const [i, j] = [[1, 2], [2, 0], [0, 1]][ax];
  for (let n = 0; n < k; n++) [p[i], p[j]] = [-p[j], p[i]];
  return p;
}

/** A move's axis, layers and quarter turns: R, r (second layer), Rw (two layers), M E S, x y z; with ' or 2. */
export function spec(move) {
  const m = /^([UDFBRL]w?|[udfbrl]|[MESxyz])(['2]?)$/.exec(move);
  if (!m) throw new Error('unknown move ' + move);
  const times = { '': 1, "'": 3, 2: 2 }[m[2]], n = m[1];
  if ('xyz'.includes(n)) return ['xyz'.indexOf(n), R2, (3 * times) % 4];
  if ('MES'.includes(n)) return [{ M: 0, E: 1, S: 2 }[n], [0], ((n === 'S' ? 3 : 1) * times) % 4];
  const [ax, side] = FIX[n[0].toUpperCase()], layers = n.endsWith('w') ? [side * 2, side] : n === n.toLowerCase() ? [side] : [side * 2];
  return [ax, layers, ((side > 0 ? 3 : 1) * times) % 4];
}
const TO = {};
/** Where each square goes: {name: new name} */
export function carry(move) {
  if (!TO[move]) {
    const [ax, layers, k] = spec(move), t = TO[move] = {};
    for (const id of CELLS) t[id] = layers.includes(PLACE[id][ax]) ? CELL_AT[key(turned(PLACE[id], ax, k)) + '|' + key(turned(SPIN[id], ax, k))] : id;
  }
  return TO[move];
}

/** Where a tile ("F14 F24") is after this move. */
export const moved = (place, move) => place.split(' ').map(id => carry(move)[id]).join(' ');

export class Cube {
  /** colours: {name: 'Y' ...}; tiles: the long tiles, each as two names on the same face, for example ['F12', 'F22'] */
  constructor(colours, tiles) { this.colours = { ...colours }; this.tiles = tiles.map(t => [...t]); }
  copy() { return new Cube(this.colours, this.tiles); }
  /** Which squares are one long tile, on each face: {name: the other name}. A long tile over an edge or a corner shows on two faces. */
  long() {
    const l = {};
    for (const [a, b] of this.tiles) for (const x of pieceOf(a)) for (const y of pieceOf(b)) if (x[0] === y[0]) { l[x] = y; l[y] = x; }
    return l;
  }

  /** Would this turn cut a long tile? */
  blocked(move) {
    const [ax, layers] = spec(move);
    return this.tiles.some(([a, b]) => layers.includes(PLACE[a][ax]) !== layers.includes(PLACE[b][ax]));
  }
  turn(moves) {
    for (const m of moves.split(' ').filter(Boolean)) {
      if (this.blocked(m)) throw new Error('blocked: ' + m);
      const t = carry(m), c = {};
      for (const id of CELLS) c[t[id]] = this.colours[id];
      this.colours = c; this.tiles = this.tiles.map(p => p.map(id => t[id]));
    }
    return this;
  }
  /** Where the 8 long tiles of step 2 lie, as the guide writes it: the edge square first, "F12 F22". */
  look() {
    return this.tiles.filter(t => t.map(kind).sort().join() === 'wing,x').map(t => (kind(t[0]) === 'wing' ? t : [t[1], t[0]]).join(' '));
  }
}
export const UP = [...'FRBL'].flatMap(f => ['2', '4'].map(c => `${f}1${c} ${f}2${c}`));
// The big 3x3 of step 5: its corners, edge middles and centres, named by their faces. spot('UFR', 'U') = 'U55'
const SPOT = {}, ofFaces = (faces, face) => [...faces].sort().join('') + face;
for (const id of CELLS) if (['corner', 'midge', 'centre'].includes(kind(id))) SPOT[ofFaces(pieceOf(id).map(x => x[0]), id[0])] = id;
export const spot = (at, face) => SPOT[ofFaces(at, face)];
/** Is this square one of the big 3x3's? */
export const big = id => ['corner', 'midge', 'centre'].includes(kind(id));
/** Is step 1 done: the yellow layer of the big 3x3, held with yellow on top? Its side colours fit each other; the whole layer may be turned against the centres (step 3 puts that right). */
export const yellowLayer = cube => ['11', '13', '15', '31', '35', '51', '53', '55'].every(k => cube.colours['U' + k] === 'Y') && [...'FRBL'].every(f => ['13', '15'].every(k => cube.colours[f + k] === cube.colours[f + '11']));
