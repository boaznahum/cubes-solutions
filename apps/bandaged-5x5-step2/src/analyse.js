// Before the start: can this cube be solved? The app solves it once, silently, with the guide's own steps, from its start to its end (#67).
import { packed } from './bank.js';
import { CELLS, kind, PIECES, PLACE } from './cube.js';
import { script } from './guide.js';

const told = new Map(), key = cube => packed(cube) + JSON.stringify(cube.tiles);
/** true, false, or undefined: not solved yet. */
export const answer = cube => told.get(key(cube));
/** Solves it, or takes the answer of the last time. */
export function solvable(cube, cases, later) {
  const k = key(cube);
  if (!told.has(k)) { let can = false; try { const l = script(cube, cases, 'quick', 'photos', later); can = !!l[l.length - 1].done; } catch { /* a piece that no step knows */ } told.set(k, can); }
  return told.get(k);
}

// Why not? A turn never changes three things of the corners and the edge middles, as on every cube: how far all corners together are twisted, if the edge middles together are flipped, and if both have as many swaps (#77).
const det = (a, b, c) => a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]);
/** The places, each with its squares always in the same direction round. The first one is up or down; of a side edge front or back. */
const SPOTS = PIECES.filter(p => ['corner', 'midge'].includes(kind(p[0]))).map(p => {
  const first = p.find(id => 'UD'.includes(id[0])) || p.find(id => 'FB'.includes(id[0])), rest = p.filter(id => id !== first), out = f => PLACE[f + '33'].map(v => v / 2);
  return rest.length === 2 && det(...[first, ...rest].map(id => out(id[0]))) < 0 ? [first, rest[1], rest[0]] : [first, ...rest];
});
const uneven = to => { const seen = new Set(); let n = 0; for (const a of to.keys()) for (let b = a, first = true; !seen.has(b); b = to.get(b)) { seen.add(b); if (!first) n++; first = false; } return n % 2; };
/** {twisted: 0, 1 or 2 (one corner must go so many thirds of a turn clockwise), flipped, swapped}, or null: a piece isn't one of this cube, so nothing is sure. */
export function why(cube) {
  const col = cube.colours, home = SPOTS.map(p => p.map(id => col[id[0] + '33'])), at = SPOTS.map(p => {
    for (let h = 0; h < home.length; h++) if (home[h].length === p.length) for (let by = 0; by < p.length; by++) if (home[h].every((c, i) => col[p[(i + by) % p.length]] === c)) return { h, by };
    return null;
  });
  if (at.includes(null) || new Set(at.map(a => a.h)).size < at.length) return null;
  const of = n => at.map((a, i) => ({ ...a, i })).filter(a => SPOTS[a.i].length === n), sum = l => l.reduce((s, a) => s + a.by, 0), swaps = l => uneven(new Map(l.map(a => [a.i, a.h])));
  return { twisted: sum(of(3)) % 3, flipped: sum(of(2)) % 2 === 1, swapped: swaps(of(3)) !== swaps(of(2)) };
}
/** The reason in words, and what to do; null: not clear. cubes: all cubes that fit the photos; the reason must be the same for each. */
export function reason(cubes) {
  const all = cubes.map(why), r = all[0]; if (!r || !(r.twisted || r.flipped || r.swapped) || all.some(x => JSON.stringify(x) !== JSON.stringify(r))) return null;
  const list = [[r.twisted, 'one corner is twisted', `twist one corner that has no long tile a third of a turn, ${r.twisted === 1 ? 'clockwise' : 'against the clock'}`], [r.flipped, 'one edge middle is flipped', 'take out one edge middle that has no long tile, and put it back turned round'], [r.swapped, 'two pieces are swapped', 'take out two edge middles that have no long tile, and swap them']].filter(x => x[0]);
  return [`This cube can't be solved: ${list.map(x => x[1]).join(', and ')}.`, `Is every square as on your cube? Then ${list[0][2]}, and take new photos.`];
}
