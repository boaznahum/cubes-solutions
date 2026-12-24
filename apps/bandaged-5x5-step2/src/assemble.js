// Six read faces, in any order and any way round -> one cube.
import { CELLS, Cube, PIECES, FACES, kind, pieceOf } from './cube.js';

export const COLOUR_OF = { F: 'B', R: 'R', B: 'G', L: 'O', U: 'Y', D: 'W' };
export const NAMES = { B: 'blue', R: 'red', G: 'green', O: 'orange', Y: 'yellow', W: 'white' };
const FACE_OF = Object.fromEntries(Object.entries(COLOUR_OF).map(([f, c]) => [c, f])), CS = Object.keys(NAMES);
const LONG = .75;                     // a line this bright (against its squares) is no black line: one long tile. Real photos: 0.97+ or under 0.52

function lab(rgb) {
  const [r, g, b] = rgb.map(v => { v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }), f = t => (t > .008856 ? Math.cbrt(t) : 7.787 * t + 16 / 116);
  const x = f((.4124 * r + .3576 * g + .1805 * b) / .9505), y = f(.2126 * r + .7152 * g + .0722 * b), z = f((.0193 * r + .1192 * g + .9505 * b) / 1.089);
  return [(116 * y - 16) * .5, 500 * (x - y), 200 * (y - z)];      // brightness counts half: shadows
}
const far = (a, b) => Math.min(45, Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2])), mid = a => a.slice().sort((x, y) => x - y)[a.length >> 1];
const NOMINAL = Object.fromEntries(Object.entries({ Y: [236, 226, 50], W: [226, 224, 222], B: [90, 164, 220], G: [47, 160, 80], R: [189, 47, 69], O: [240, 122, 44] }).map(([k, v]) => [k, lab(v)]));
const perms = l => (l.length < 2 ? [l] : l.flatMap((x, i) => perms([...l.slice(0, i), ...l.slice(i + 1)]).map(p => [x, ...p])));

/** The colour of every square, from the six photos: the centres first (six different colours), then each photo by its own light. */
function colours(faces) {
  const L = faces.map(f => f.squares.map(lab));
  let best = [1e9];
  for (const p of perms(CS)) { const d = p.reduce((s, c, i) => s + far(L[i][12], NOMINAL[c]), 0); if (d < best[0]) best = [d, p]; }
  const centre = best[1], own = L.map(g => CS.slice().sort((a, b) => far(g[12], NOMINAL[a]) - far(g[12], NOMINAL[b]))[0]);
  const twice = own.map((c, i) => (c !== centre[i] && far(L[i][12], NOMINAL[centre[i]]) - far(L[i][12], NOMINAL[c]) > 14 ? i : -1)).filter(i => i >= 0);
  if (twice.length) return { error: 'twice', twice: twice.map(i => own[i]), missing: twice.map(i => centre[i]) };
  const read = L.map((g, i) => {
    let now = NOMINAL;
    const pick = (v, k) => (k === 12 ? centre[i] : CS.reduce((a, b) => (far(v, now[b]) < far(v, now[a]) ? b : a)));
    for (let n = 0; n < 4; n++) {
      const to = {};
      g.forEach((v, k) => { const c = pick(v, k); (to[c] = to[c] || []).push(v); });
      now = Object.fromEntries(CS.map(c => [c, to[c] ? [0, 1, 2].map(j => { const k = Math.min(1, to[c].length / 3); return NOMINAL[c][j] * (1 - k) + mid(to[c].map(v => v[j])) * k; }) : NOMINAL[c]]));
    }
    return g.map(pick);
  });
  return { centre, read };
}

const spin = i => (i % 5) * 5 + 4 - Math.floor(i / 5);             // square i after a quarter turn of the photo, clockwise
const RING = PIECES.map(ids => ({ ids, type: kind(ids[0]) }));
/** A piece's name by its colours, the same whichever way it sits. An edge half also has a left and a right form. */
function nameOf({ ids, type }, col) {
  const t = ids.map(id => col[id]);
  if (type === 'corner') { const o = handed(ids) ? t : [t[0], t[2], t[1]]; return [0, 1, 2].map(i => o[i] + o[(i + 1) % 3] + o[(i + 2) % 3]).sort()[0]; }
  if (type === 'midge') return t.slice().sort().join('');
  return 'half ' + (halfForm(ids) ? t[0] + t[1] : t[1] + t[0]);
}
const AX = { U: [0, 1, 0], D: [0, -1, 0], F: [0, 0, 1], B: [0, 0, -1], R: [1, 0, 0], L: [-1, 0, 0] };
const det = (a, b, c) => a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]);
const handed = ids => det(...ids.map(id => AX[id[0]])) > 0;
function halfForm(ids) {                                           // which way along the edge the half lies, seen from its first square
  const [a, b] = ids, r = +a[1] - 3, c = +a[2] - 3, n = AX[a[0]], m = AX[b[0]];
  // the step from the middle of the edge to this half, as a direction in space
  const rowDir = { F: [0, -1, 0], R: [0, -1, 0], B: [0, -1, 0], L: [0, -1, 0], U: [0, 0, 1], D: [0, 0, -1] }[a[0]], colDir = { F: [1, 0, 0], B: [-1, 0, 0], R: [0, 0, -1], L: [0, 0, 1], U: [1, 0, 0], D: [1, 0, 0] }[a[0]];
  const along = Math.abs(r) === 1 ? rowDir.map(v => v * r) : colDir.map(v => v * c);
  return det(n, m, along) > 0;
}
const SOLVED = Object.fromEntries(CELLS.map(id => [id, COLOUR_OF[id[0]]])), WANT = {};
for (const p of RING) { const n = nameOf(p, SOLVED); WANT[n] = (WANT[n] || 0) + 1; }
const NEIGHBOUR = new Set();                                       // two places that a long tile can join: one step apart
for (const a of CELLS) for (const b of CELLS) if (a[0] === b[0] && Math.abs(a[1] - b[1]) + Math.abs(a[2] - b[2]) === 1) NEIGHBOUR.add(a + b);

/** What doesn't fit: pieces the cube doesn't have, and long tiles that can't be. 0 = a real cube. */
function wrong(col, pairs) {
  const n = {};
  for (const p of RING) { const t = nameOf(p, col); n[t] = (n[t] || 0) + 1; }
  let bad = 0;
  for (const t in { ...n, ...WANT }) bad += Math.abs((n[t] || 0) - (WANT[t] || 0));
  return bad + tilesOf(pairs).bad;
}
/** The long tiles from the joined squares. A corner tile shows on two faces: both must show it. */
function tilesOf(pairs) {
  const has = new Set(pairs.map(p => p.slice().sort().join())), tiles = [], count = { 'corner,wing': 0, 'midge,t': 0, 'wing,x': 0 };
  let bad = 0;
  for (const [a, b] of pairs) {
    const k = [a, b].map(kind).sort().join();
    if (!(k in count)) { bad++; continue; }
    if (k === 'corner,wing') {
      const twin = pieceOf(a).flatMap(x => pieceOf(b).filter(y => x[0] === y[0] && x[0] !== a[0] && NEIGHBOUR.has(x + y)).map(y => [x, y].sort().join()))[0];
      if (!has.has(twin)) bad++;
      else if ([a, b].sort().join() > twin) continue;              // counted once
    }
    count[k]++; tiles.push([a, b]);
  }
  bad += Math.abs(count['corner,wing'] - 4) + Math.abs(count['midge,t'] - 4) + Math.abs(count['wing,x'] - 8);
  return { tiles, bad };
}

/** faces: six of readFace(). Returns {cube, bad, yellow, counts} or {error, ...}. bad = 0: every piece and every long tile is real;
 *  badTiles = 0: the long tiles are (all that step 2 needs). */
export function assemble(faces) {
  const c = colours(faces);
  if (c.error) return c;
  const sides = {};                                                // face -> its 4 ways round: [{name: colour}, pairs of joined names]
  faces.forEach((f, i) => {
    const face = FACE_OF[c.centre[i]], joined = f.joins.filter(j => j[2] > LONG);
    let at = [...Array(25).keys()];                                // photo square -> square on the face
    sides[face] = [0, 1, 2, 3].map(() => {
      const id = k => face + (Math.floor(at[k] / 5) + 1) + (at[k] % 5 + 1), col = {};
      c.read[i].forEach((v, k) => { col[id(k)] = v; });
      const out = [col, joined.map(([a, b]) => [id(a), id(b)])];
      at = at.map(spin);
      return out;
    });
  });
  // two faces that meet: how many squares along their edge are pieces the cube doesn't have
  const meet = {};
  for (const p of RING) if (p.ids.length === 2) {
    const [a, b] = p.ids.map(id => id[0]);
    for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) if (!WANT[nameOf(p, { ...sides[a][i][0], ...sides[b][j][0] })]) { const k = a + i + b + j; meet[k] = (meet[k] || 0) + 1; }
  }
  const pairs = [...new Set(RING.filter(p => p.ids.length === 2).map(p => p.ids.map(id => id[0]).join('')))];
  const ways = [];
  for (let n = 0; n < 4096; n++) {
    const w = Object.fromEntries([...FACES].map((f, i) => [f, (n >> (2 * i)) & 3]));
    ways.push([pairs.reduce((s, [a, b]) => s + (meet[a + w[a] + b + w[b]] || 0), 0), w]);
  }
  ways.sort((a, b) => a[0] - b[0]);
  let best = null;
  for (const [, w] of ways.slice(0, 60)) {
    const col = Object.assign({}, ...[...FACES].map(f => sides[f][w[f]][0])), prs = [...FACES].flatMap(f => sides[f][w[f]][1]), bad = wrong(col, prs);
    if (!best || bad < best.bad) best = { bad, col, prs };
  }
  const t = tilesOf(best.prs);
  return judge(new Cube(best.col, t.tiles), best.bad, t.bad);
}

/** Everything the app wants to know about a cube that was read, or changed by hand. */
export function judge(cube, bad, badTiles) {
  const counts = {}, col = cube.colours;
  for (const id of CELLS) counts[col[id]] = (counts[col[id]] || 0) + 1;
  const row = f => ['11', '13', '15'].map(k => col[f + k]);
  const yellow = ['U11', 'U13', 'U15', 'U31', 'U35', 'U51', 'U53', 'U55'].every(id => col[id] === 'Y') && [...'FRBL'].every(f => new Set(row(f)).size === 1);
  return { cube, bad, badTiles, yellow, counts, tiles: cube.look() };
}
