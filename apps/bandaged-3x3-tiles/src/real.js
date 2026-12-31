// Every cube that this puzzle can be, from its solved cube alone: 440 shapes (where the long tiles lie), and in each shape 2,520 ways to put the seven pairs into their places.
// So photos needn't be guessed square by square: search() finds the real cubes that are nearest to what was seen, wherever a lamp shines on them.
import { CELLS, Cube, FACES, PLACE, SPIN, carry, kind, pieceOf } from './cube.js';

const N = Object.fromEntries(CELLS.map((id, i) => [id, i])), cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const even = p => { let n = 0; p.forEach((a, i) => { for (let j = 0; j < i; j++) if (p[j] > a) n++; }); return n % 2 === 0; };
/** The lines between neighbours on a face, as net.js reads them: squares 0 to 8 */
const LINES = []; for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) for (const [dr, dc] of [[0, 1], [1, 0]]) if (r + dr < 3 && c + dc < 3) LINES.push([r * 3 + c, (r + dr) * 3 + c + dc]);
const LINE = Object.fromEntries(LINES.flatMap(([a, b], i) => [[a + '-' + b, i], [b + '-' + a, i]])), spun = i => (i % 3) * 3 + 2 - Math.floor(i / 3);
/** WAY[by][k]: photo square k -> the square of the face, when the photo was taken `by` quarters round. LINED: the same for the lines. */
const WAY = [[...Array(9).keys()]]; for (let n = 1; n < 4; n++) WAY.push(WAY[n - 1].map(spun));
const LINED = WAY.map(w => LINES.map(([a, b]) => LINE[w[a] + '-' + w[b]])), cell = (f, k) => f + (Math.floor(k / 3) + 1) + (k % 3 + 1);

/** solved: the solved cube, with its long tiles. {shapes, pairs, count, search, has} */
export function real(solved) {
  const long = solved.long(), pairOf = id => {                      // a pair is a corner and an edge with two long tiles: [the corner's own square, tile, tile], the tiles clockwise after it
    const p = pieceOf(id), own = p.filter(x => !long[x]); if (kind(id) !== 'corner' || own.length !== 1) return null;
    let [a, b] = p.filter(x => long[x]); if (dot(cross(SPIN[own[0]], SPIN[a]), SPIN[b]) < 0) [a, b] = [b, a]; return [own[0], a, long[a], b, long[b]];
  };
  const corners = CELLS.filter(id => kind(id) === 'corner'), pairs = [...new Map(corners.map(pairOf).filter(Boolean).map(p => [p[0], p])).values()], other = CELLS.filter(id => !pairs.some(p => p.includes(id)));
  const colours = pairs.map(p => p.map(id => solved.colours[id])), inPair = Object.fromEntries(pairs.flatMap((p, i) => p.map(id => [id, i])));
  // a position: where each square of the solved cube is now
  const MOVES = [...FACES].map(carry), seen = new Map(), todo = [];
  const add = at => {
    const slots = pairs.map((p, i) => [p.map(id => at[id]), i]).sort((a, b) => N[a[0][0]] - N[b[0][0]]), rest = other.map(id => at[id]).map((x, i) => N[x] + '' + solved.colours[other[i]]).sort().join(), tiles = solved.tiles.map(t => t.map(id => at[id])), key = slots.map(s => s[0].join('')).join() + rest;
    if (seen.has(key)) return; const lines = Object.fromEntries([...FACES].map(f => [f, 0])); for (const [a, b] of tiles) lines[a[0]] |= 1 << LINE[(a[1] - 1) * 3 + +a[2] - 1 + '-' + ((b[1] - 1) * 3 + +b[2] - 1)];
    const s = { slots: slots.map(x => x[0]), even: even(slots.map(x => x[1])), rest: other.map(id => [at[id], solved.colours[id]]), tiles, lines }; seen.set(key, s); todo.push([at, tiles]);
  };
  add(Object.fromEntries(CELLS.map(id => [id, id])));
  for (const [at, tiles] of todo) for (const [i, to] of MOVES.entries()) { const ax = 'RLUDFB'.indexOf(FACES[i]) >> 1, side = 'RUF'.includes(FACES[i]) ? 1 : -1; if (!tiles.some(([a, b]) => (PLACE[a][ax] === side) !== (PLACE[b][ax] === side))) add(Object.fromEntries(CELLS.map(id => [id, to[at[id]]]))); }
  const shapes = [...seen.values()];

  /** The cube with this shape and these pairs, pair order[i] in place i */
  const make = (s, order) => { const c = Object.fromEntries(s.rest); s.slots.forEach((slot, i) => slot.forEach((id, k) => { c[id] = colours[order[i]][k]; })); return new Cube(c, s.tiles); };
  /** All real cubes that are at most `more` worse than the best one, the nearest first: [{cost, cube, ways}, ...]; ways: how each photo was turned.
   *  faces: {F: {far: [{colour: how far square k of the photo is from it}, ...], long: [is line k no black line?, ...]}, ...}; the photo may be any way round. miss: what a line costs that isn't as on the cube. */
  function search(faces, more = 0, miss = 25) {
    const F = [...FACES], seenAs = Object.fromEntries(F.map(f => [f, LINED.map(w => faces[f].long.reduce((m, l, i) => m | (l ? 1 << w[i] : 0), 0))]));
    const off = shapes.map(s => F.map(f => seenAs[f].map(m => bits(m ^ s.lines[f])))), least = off.map(o => o.reduce((t, l) => t + Math.min(...l), 0)), few = Math.min(...least) + 1;      // the shapes whose lines fit best, and those with one more line wrong
    let top = Infinity, found = [];
    shapes.forEach((s, n) => {
      if (least[n] > few) return;
      let ways = [{ by: [], off: 0 }]; F.forEach((_, i) => { ways = ways.flatMap(w => off[n][i].map((o, by) => ({ by: [...w.by, by], off: w.off + o })).filter(w => w.off + off[n].slice(i + 1).reduce((t, l) => t + Math.min(...l), 0) <= few)); });
      for (const { by, off: wrong } of ways) {
        const d = {}; F.forEach((f, i) => WAY[by[i]].forEach((k, j) => { d[cell(f, k)] = faces[f].far[j]; }));
        const base = wrong * miss + s.rest.reduce((t, [id, c]) => t + d[id][c], 0); if (base > top + more) continue;
        const cost = s.slots.map(slot => colours.map(c => slot.reduce((t, id, k) => t + d[id][c[k]], 0))), rest = cost.map(r => Math.min(...r)); for (let i = 5; i >= 0; i--) rest[i] += rest[i + 1]; rest.push(0);
        const order = [], used = Array(7).fill(false);
        (function put(i, sum) {
          if (sum + rest[i] > top + more + 1e-9) return;
          if (i === 7) { if (even(order) === s.even) { top = Math.min(top, sum); found.push({ cost: sum, shape: s, order: [...order], by }); } return; }
          for (const j of cost[i].map((_, j) => j).filter(j => !used[j]).sort((a, b) => cost[i][a] - cost[i][b])) { used[j] = true; order.push(j); put(i + 1, sum + cost[i][j]); order.pop(); used[j] = false; }
        })(0, base);
        if (found.length > 4000) found = found.filter(x => x.cost <= top + more + 1e-9);
      }
    });
    const cubes = new Map(); for (const x of found.filter(x => x.cost <= top + more + 1e-9).sort((a, b) => a.cost - b.cost)) { const cube = make(x.shape, x.order), k = cube.look(); if (!cubes.has(k)) cubes.set(k, { cost: x.cost, cube, ways: Object.fromEntries(F.map((f, i) => [f, x.by[i]])) }); }
    return [...cubes.values()];
  }
  return { shapes, pairs, count: shapes.length * 2520, make, search };
}
const bits = v => { let n = 0; for (; v; v &= v - 1) n++; return n; };
export { WAY, LINES, cell };
