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
   *  faces: {F: {far: [{colour: how far square k of the photo is from it}, ...], long: [is line k no black line?, ...]}, ...}; the photo may be any way round. long: null: nobody knows where the long tiles lie, only the colours.
   *  miss: what a line costs that isn't as on the cube. limit: nothing worse than this is wanted. */
  function search(faces, more = 0, { miss = 25, limit = Infinity } = {}) {
    const F = [...FACES], lined = !!faces.F.long, seenAs = lined && Object.fromEntries(F.map(f => [f, LINED.map(w => faces[f].long.reduce((m, l, i) => m | (l ? 1 << w[i] : 0), 0))])), sum = l => l.reduce((t, v) => t + v, 0);
    // far, for each way round, by the name of the square
    const at = Object.fromEntries(F.flatMap(f => WAY[0].map(k => [cell(f, k), [0, 1, 2, 3].map(by => faces[f].far[WAY[by].indexOf(k)])])));
    const off = shapes.map(s => F.map(f => [0, 1, 2, 3].map(by => (lined ? bits(seenAs[f][by] ^ s.lines[f]) : 0)))), least = off.map(o => sum(o.map(l => Math.min(...l)))), few = least.reduce((a, b) => Math.min(a, b)) + 1;      // the shapes whose lines fit best, and those with one more line wrong
    let top = limit, found = [];
    shapes.forEach((s, n) => {
      if (least[n] > few) return;
      const side = F.map((f, i) => off[n][i].map((o, by) => ({ by, cost: o * miss + s.rest.reduce((t, [id, c]) => (id[0] === f ? t + at[id][by][c] : t), 0) })).sort((a, b) => a.cost - b.cost)), after = F.map((_, i) => sum(side.slice(i + 1).map(l => l[0].cost)));
      const by = {}; (function turn(i, base) {
        if (i < 6) { for (const w of side[i]) { if (base + w.cost + after[i] > top + more + 1e-9) break; by[F[i]] = w.by; turn(i + 1, base + w.cost); } return; }
        const cost = s.slots.map(slot => { const d = slot.map(id => at[id][by[id[0]]]); return colours.map(c => d[0][c[0]] + d[1][c[1]] + d[2][c[2]] + d[3][c[3]] + d[4][c[4]]); }), rest = cost.map(r => Math.min(...r)); for (let k = 5; k >= 0; k--) rest[k] += rest[k + 1]; rest.push(0);
        if (base + rest[0] > top + more + 1e-9) return;
        const order = [], used = Array(7).fill(false), near = cost.map(r => r.map((_, j) => j).sort((a, b) => r[a] - r[b]));
        (function put(k, sum) {
          if (k === 7) { if (even(order) === s.even) { top = Math.min(top, sum); found.push({ cost: sum, shape: s, order: [...order], by: { ...by } }); } return; }
          for (const j of near[k]) { if (sum + cost[k][j] + rest[k + 1] > top + more + 1e-9) break; if (used[j]) continue; used[j] = true; order.push(j); put(k + 1, sum + cost[k][j]); order.pop(); used[j] = false; }
        })(0, base);
        if (found.length > 4000) found = found.filter(x => x.cost <= top + more + 1e-9);
      })(0, 0);
    });
    const cubes = new Map(); for (const x of found.filter(x => x.cost <= top + more + 1e-9).sort((a, b) => a.cost - b.cost)) { const cube = make(x.shape, x.order), k = cube.look(); if (!cubes.has(k)) cubes.set(k, { cost: x.cost, cube, ways: x.by }); }
    return [...cubes.values()];
  }
  return { shapes, pairs, count: shapes.length * 2520, make, search };
}
const bits = v => { let n = 0; for (; v; v &= v - 1) n++; return n; };
export { WAY, LINES, cell };
