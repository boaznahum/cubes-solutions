// Six read photos, in any order and any way round -> one Skewb. The centres move, so a centre doesn't say which face its photo shows: every order and every way round is tried, and the corners decide.
// Of all Skewbs that turning can give, the one is taken whose colours are nearest to the photos.
// A photo has five squares: [the centre, the triangle top left, top right, bottom right, bottom left].
import { AXIS, CELLS, CORNERS, Cube, FACES, SOLVED, square } from './cube.js';

const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], sum = c => [0, 1, 2].map(i => [...c].reduce((s, f) => s + AXIS[f][i], 0));
/** The squares of each corner, clockwise seen from outside. */
const SPOTS = CORNERS.map(c => { const [a, b, d] = [...c]; return (dot(cross(AXIS[a], AXIS[b]), AXIS[d]) > 0 ? [a, b, d] : [a, d, b]).map(f => square(c, f)); }), HOMES = SPOTS.map(s => s.map(id => SOLVED[id]));
/** The four triangles of each face, clockwise seen from outside; those of the front begin at the top left. */
const RINGS = Object.fromEntries([...FACES].map(f => {
  const n = AXIS[f], ring = [f === 'F' ? 'ULF' : CORNERS.find(c => c.includes(f))];
  while (ring.length < 4) { const v = sum(ring[ring.length - 1]), side = cross(v, n), to = side.map((x, i) => x + n[i] * dot(v, n)).join(); ring.push(CORNERS.find(c => sum(c).join() === to)); }
  return [f, ring.map(c => square(c, f))];
}));

/** What turning can do with the corners: 288 ways to place them; for each one the twists of four corners, none beside another, have one sum (counted in thirds), those of the others too, and the centres are an even or an odd exchange. */
const SETS = [true, false].map(e => CORNERS.map((_, i) => i).filter(i => even(i) === e));
function even(i) { const s = sum(CORNERS[i]); return s[0] * s[1] * s[2] > 0; }
const odd = p => p.reduce((s, x, i) => s + p.slice(0, i).filter(y => y > x).length, 0) % 2;
const PLACED = (() => {
  const named = new Cube(Object.fromEntries(CELLS.map(id => [id, id])));
  const moves = ['R', 'L', 'y', 'side'].map(m => { const c = named.copy().turn(m).colours, from = SPOTS.map(s => SPOTS.findIndex(h => h.includes(c[s[0]]))); return { from, twist: SPOTS.map((s, i) => SPOTS[from[i]].indexOf(c[s[0]])), swap: odd([...FACES].map(f => FACES.indexOf(c[f]))) }; });
  const all = new Map(), out = [{ at: CORNERS.map((_, i) => i), twist: CORNERS.map(() => 0), swap: 0 }]; all.set(out[0].at.join(), 1);
  for (const a of out) for (const m of moves) { const b = { at: m.from.map(x => a.at[x]), twist: m.from.map((x, i) => (a.twist[x] + m.twist[i]) % 3), swap: a.swap ^ m.swap }, k = b.at.join(); if (!all.has(k)) { all.set(k, 1); out.push(b); } }
  return out.map(p => ({ ...p, sums: SETS.map(set => set.reduce((s, i) => s + p.twist[i], 0) % 3) }));
})();
const HALVES = SETS.map((set, h) => { const all = new Map(); for (const p of PLACED) { const at = set.map(i => p.at[i]), k = at.join() + p.sums[h]; if (!all.has(k)) all.set(k, { at, sum: p.sums[h] }); p[h] = k; } return [...all]; });
const TWISTS = [0, 1, 2].map(s => { const l = []; for (let n = 0; n < 81; n++) { const t = [n % 3, Math.floor(n / 3) % 3, Math.floor(n / 9) % 3, Math.floor(n / 27)]; if ((t[0] + t[1] + t[2] + t[3]) % 3 === s) l.push(t); } return l; });
const TURNS = [0, 1, 2, 3], NEAR = 20, SAME = 1e-6;

/** The same for one Skewb, whichever way its front is turned round: a front of one colour looks alike four times, and that is no second Skewb. */
const oneName = colours => ['', 'side', 'side side', 'side side side'].map(m => { const c = new Cube(colours).turn(m).colours; return CELLS.map(id => c[id]).join(''); }).sort()[0];

/** d[photo][square]{colour: how far it is from this colour}; centre[photo]: the colour of its centre, six different ones.
 *  {cubes, cost, strain, gap, bent}: cubes = the Skewb, or several when the same photos fit more than one; the first photo is in front, as it was taken. cost: how far it is from the photos. strain: how much further than each square by itself, 0 when the photos show it as it is.
 *  gap: how much further the next Skewb is that reads a square otherwise (NEAR = that far or more). bent: [photo, square, colour], the squares that by themselves look like another colour. */
export function together(d, centre) {
  const CS = Object.keys(d[0][0]), num = Object.fromEntries(CS.map((c, i) => [c, i])), homes = HOMES.map(h => h.map(c => num[c]));
  const D = new Float64Array(180); d.forEach((p, i) => p.forEach((q, k) => CS.forEach((c, n) => { D[(i * 5 + k) * 6 + n] = q[c]; })));      // photo * 5 + square = one square
  const spots = SPOTS.map(s => s.map(id => { const f = id[0]; return [FACES.indexOf(f), RINGS[f].indexOf(id)]; }));
  const piece = (a, h, t) => D[a[0] * 6 + homes[h][t]] + D[a[1] * 6 + homes[h][(t + 1) % 3]] + D[a[2] * 6 + homes[h][(t + 2) % 3]];
  const least = new Float64Array(27000).fill(-1), cheapest = a => { const k = (a[0] * 30 + a[1]) * 30 + a[2]; if (least[k] < 0) { let m = 1e9; for (let h = 0; h < 8; h++) for (let t = 0; t < 3; t++) m = Math.min(m, piece(a, h, t)); least[k] = m; } return least[k]; };
  // every order and way round, the first photo stays in front: the least that its corners cost, whatever goes where
  const tries = [], put = [], used = [], front = FACES.indexOf('F'), order = [front, ...TURNS.concat(4, 5).filter(f => f !== front)];
  const look = i => { const [f, k] = i, [p, w] = put[f]; return p * 5 + 1 + (k + w) % 4; }, corners = () => spots.map(s => s.map(look));
  const go = n => {
    if (n === 6) { let c = 0; for (const s of spots) c += cheapest(s.map(look)); tries.push([c, put.map(x => x.slice())]); return; }
    for (let p = n ? 1 : 0; p < (n ? 6 : 1); p++) if (!used[p]) { used[p] = true; for (const w of n ? TURNS : [0]) { put[order[n]] = [p, w]; go(n + 1); } used[p] = false; }
  };
  go(0); tries.sort((a, b) => a[0] - b[0]);
  const middles = centre.reduce((s, c, i) => s + d[i][0][c], 0), found = []; let best = 1e9;
  for (const [low, at] of tries) {
    if (low > best + NEAR) break;
    at.forEach((x, f) => { put[f] = x; }); const here = corners(), cost = here.map(a => homes.map((_, h) => [0, 1, 2].map(t => piece(a, h, t)))), swap = odd(at.map(([p]) => [...FACES].findIndex(f => SOLVED[f] === centre[p])));
    const half = HALVES.map((all, n) => new Map(all.map(([k, { at: to, sum: s }]) => { let m = 1e9, by = null; const c = SETS[n].map((i, j) => cost[i][to[j]]); for (const t of TWISTS[s]) { const v = c[0][t[0]] + c[1][t[1]] + c[2][t[2]] + c[3][t[3]]; if (v < m) { m = v; by = t; } } return [k, [m, by]]; })));
    for (const p of PLACED) if (p.swap === swap) { const a = half[0].get(p[0]), b = half[1].get(p[1]), c = a[0] + b[0]; if (c < best + NEAR) { best = Math.min(best, c); found.push([c, at, p.at, [a[1], b[1]]]); } }
  }
  const all = found.filter(f => f[0] < best + NEAR).sort((a, b) => a[0] - b[0]).map(([c, at, homesAt, by]) => {
    const colours = {}, read = Array(30); at.forEach(([p], f) => { colours[FACES[f]] = centre[p]; read[p * 5] = centre[p]; }); at.forEach((x, f) => { put[f] = x; });
    SETS.forEach((set, n) => set.forEach((i, j) => SPOTS[i].forEach((id, k) => { const colour = HOMES[homesAt[i]][(by[n][j] + k) % 3]; colours[id] = colour; read[look(spots[i][k])] = colour; })));
    return { cost: c, colours, read: read.join('') };
  });
  const same = all.filter(x => x.read === all[0].read && x.cost < best + SAME * 100), other = all.find(x => x.read !== all[0].read), own = d.flatMap(p => p.map(q => Math.min(...CS.map(c => q[c]))));
  const cubes = [...new Map(same.map(x => [oneName(x.colours), new Cube(x.colours)]).reverse()).values()], bent = [...all[0].read].map((c, i) => [Math.floor(i / 5), i % 5, c]).filter(([p, k, c]) => d[p][k][c] > own[p * 5 + k] + SAME);
  return { cubes, cost: best + middles, strain: best + middles - own.reduce((a, b) => a + b, 0), gap: other ? other.cost - best : NEAR, bent };
}
