// Six read photos, in any order and any way round -> one Skewb. The centres move, so a centre doesn't say which face its photo shows: every order and every way round is tried, and the corners decide.
// Of all Skewbs that turning can give, the one is taken whose colours are nearest to the photos.
// A photo has five squares: [the centre, the triangle top left, top right, bottom right, bottom left].
import { colourReader, far, labOf, linear, mid } from '../../shared/light.js';
import { AXIS, CELLS, CORNERS, Cube, FACES, SOLVED, square } from './cube.js';

const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], sum = c => [0, 1, 2].map(i => [...c].reduce((s, f) => s + AXIS[f][i], 0));
/** The squares of each corner, clockwise seen from outside. */
export const SPOTS = CORNERS.map(c => { const [a, b, d] = [...c]; return (dot(cross(AXIS[a], AXIS[b]), AXIS[d]) > 0 ? [a, b, d] : [a, d, b]).map(f => square(c, f)); }), HOMES = SPOTS.map(s => s.map(id => SOLVED[id]));
/** The four triangles of each face, clockwise seen from outside; those of the front begin at the top left. */
const RINGS = Object.fromEntries([...FACES].map(f => {
  const n = AXIS[f], ring = [f === 'F' ? 'ULF' : CORNERS.find(c => c.includes(f))];
  while (ring.length < 4) { const v = sum(ring[ring.length - 1]), side = cross(v, n), to = side.map((x, i) => x + n[i] * dot(v, n)).join(); ring.push(CORNERS.find(c => sum(c).join() === to)); }
  return [f, ring.map(c => square(c, f))];
}));

/** What turning can do with the corners: 288 ways to place them; for each one the twists of four corners, none beside another, have one sum (counted in thirds), those of the others too, and the centres are an even or an odd exchange. */
export const SETS = [true, false].map(e => CORNERS.map((_, i) => i).filter(i => even(i) === e));
export function even(i) { const s = sum(CORNERS[i]); return s[0] * s[1] * s[2] > 0; }
export const odd = p => p.reduce((s, x, i) => s + p.slice(0, i).filter(y => y > x).length, 0) % 2;
export const PLACED = (() => {
  const named = new Cube(Object.fromEntries(CELLS.map(id => [id, id])));
  const moves = ['R', 'L', 'y', 'side'].map(m => { const c = named.copy().turn(m).colours, from = SPOTS.map(s => SPOTS.findIndex(h => h.includes(c[s[0]]))); return { from, twist: SPOTS.map((s, i) => SPOTS[from[i]].indexOf(c[s[0]])), swap: odd([...FACES].map(f => FACES.indexOf(c[f]))) }; });
  const all = new Map(), out = [{ at: CORNERS.map((_, i) => i), twist: CORNERS.map(() => 0), swap: 0 }]; all.set(out[0].at.join(), 1);
  for (const a of out) for (const m of moves) { const b = { at: m.from.map(x => a.at[x]), twist: m.from.map((x, i) => (a.twist[x] + m.twist[i]) % 3), swap: a.swap ^ m.swap }, k = b.at.join(); if (!all.has(k)) { all.set(k, 1); out.push(b); } }
  return out.map(p => ({ ...p, sums: SETS.map(set => set.reduce((s, i) => s + p.twist[i], 0) % 3) }));
})();
const HALVES = SETS.map((set, h) => { const all = new Map(); for (const p of PLACED) { const at = set.map(i => p.at[i]), k = at.join() + p.sums[h]; if (!all.has(k)) all.set(k, { at, sum: p.sums[h] }); p[h] = k; } return [...all]; });
const TWISTS = [0, 1, 2].map(s => { const l = []; for (let n = 0; n < 81; n++) { const t = [n % 3, Math.floor(n / 3) % 3, Math.floor(n / 9) % 3, Math.floor(n / 27)]; if ((t[0] + t[1] + t[2] + t[3]) % 3 === s) l.push(t); } return l; });
/** Can turning give these colours? {ok} or {ok: false, squares: the ones that can't be so, unsolvable: every piece is there, and yet it can't}. */
export function possible(colours) {
  const at = [], twist = [], bad = new Set(), centre = [...FACES].map(f => colours[f]);
  SPOTS.forEach((s, i) => { const c = s.map(id => colours[id]); at[i] = HOMES.findIndex(h => { twist[i] = h.indexOf(c[0]); return twist[i] >= 0 && c.every((x, k) => h[(twist[i] + k) % 3] === x); }); });
  SPOTS.forEach((s, i) => { if (at[i] < 0 || at.indexOf(at[i]) !== at.lastIndexOf(at[i])) s.forEach(id => bad.add(id)); }); [...FACES].forEach(f => { if (centre.filter(c => c === colours[f]).length > 1) bad.add(f); });
  if (bad.size) return { ok: false, squares: CELLS.filter(id => bad.has(id)) };
  const swap = odd([...FACES].map(f => [...FACES].findIndex(g => SOLVED[g] === colours[f]))), key = at.join(), sums = SETS.map(set => set.reduce((s, i) => s + twist[i], 0) % 3);
  return PLACED.some(p => p.at.join() === key && p.swap === swap && p.sums.every((s, h) => s === sums[h])) ? { ok: true, squares: [] } : { ok: false, squares: [], unsolvable: true };
}
const TURNS = [0, 1, 2, 3], NEAR = 20, SAME = 1e-6;

/** The same for one Skewb, whichever way its front is turned round: a front of one colour looks alike four times, and that is no second Skewb. */
const HOLDS = ['', 'side', 'side side', 'side side side', 'y side', "y' side"].flatMap(a => ['', ' y', ' y2', " y'"].map(b => (a + b).trim()));      // all 24
const oneName = colours => HOLDS.map(m => { const c = new Cube(colours).turn(m).colours; return CELLS.map(id => c[id]).join(''); }).sort()[0];

/** d[photo][square]{colour: how far it is from this colour}; centre[photo]: the colour of its centre, six different ones.
 *  {cubes, cost, strain, gap, bent}: cubes = the Skewb, or several when the same photos fit more than one; the first photo is in front, as it was taken. cost: how far it is from the photos. strain: how much further than each square by itself, 0 when the photos show it as it is.
 *  gap: how much further the next Skewb is that reads a square otherwise (NEAR = that far or more). places: [{cube, at: [[square of the Skewb, [photo, square of the photo]], ...]}, ...]. bent: [photo, square, colour], the squares that by themselves look like another colour.
 *  cap: a Skewb that bends the photos more than this is not looked for; null when there is no other. That is much quicker. */
export function together(d, centre, cap = 1e6) {
  const CS = Object.keys(d[0][0]), num = Object.fromEntries(CS.map((c, i) => [c, i])), homes = HOMES.map(h => h.map(c => num[c]));
  const D = new Float64Array(180); d.forEach((p, i) => p.forEach((q, k) => CS.forEach((c, n) => { D[(i * 5 + k) * 6 + n] = q[c]; })));      // photo * 5 + square = one square
  const spots = SPOTS.map(s => s.map(id => { const f = id[0]; return [FACES.indexOf(f), RINGS[f].indexOf(id)]; }));
  const piece = (a, h, t) => D[a[0] * 6 + homes[h][t]] + D[a[1] * 6 + homes[h][(t + 1) % 3]] + D[a[2] * 6 + homes[h][(t + 2) % 3]];
  const least = new Float64Array(27000).fill(-1), cheapest = a => { const k = (a[0] * 30 + a[1]) * 30 + a[2]; if (least[k] < 0) { let m = 1e9; for (let h = 0; h < 8; h++) for (let t = 0; t < 3; t++) m = Math.min(m, piece(a, h, t)); least[k] = m; } return least[k]; };
  // every order and way round, the first photo stays in front: how much its corners bend at least, whatever goes where. Too much already with some of the faces: the rest isn't tried
  const own = d.flatMap(p => p.map(q => Math.min(...CS.map(c => q[c])))), plain = own.reduce((s, v, i) => s + (i % 5 ? v : 0), 0), tries = [], put = [], used = [], order = [...'FURLDB'].map(f => FACES.indexOf(f));
  const look = ([f, k]) => { const [p, w] = put[f]; return p * 5 + 1 + (k + w) % 4; }, corners = () => spots.map(s => s.map(look)), ready = order.map((f, n) => spots.filter(s => s.some(x => x[0] === f) && s.every(x => order.indexOf(x[0]) <= n)));
  const ways = d.map(p => TURNS.filter(w => !TURNS.slice(0, w).some(v => TURNS.every(k => CS.every(c => p[1 + (k + w) % 4][c] === p[1 + (k + v) % 4][c])))));      // a side that looks the same another way round, a finished one say, is tried once (squares entered by hand; in photos no two are quite the same)
  const go = (n, bend) => {
    if (n === 6) { tries.push([plain + bend, put.map(x => x.slice())]); return; }
    for (let p = n ? 1 : 0; p < (n ? 6 : 1); p++) if (!used[p]) {
      used[p] = true;
      for (const w of n ? ways[p] : [0]) { put[order[n]] = [p, w]; let b = bend; for (const s of ready[n]) { const a = s.map(look); b += cheapest(a) - own[a[0]] - own[a[1]] - own[a[2]]; } if (b <= cap + NEAR) go(n + 1, b); }
      used[p] = false;
    }
  };
  go(0, 0); tries.sort((a, b) => a[0] - b[0]);
  const middles = centre.reduce((s, c, i) => s + d[i][0][c], 0), found = []; let best = plain + cap;
  for (const [low, at] of tries) {
    if (low > best + NEAR) break;
    at.forEach((x, f) => { put[f] = x; }); const here = corners(), cost = here.map(a => homes.map((_, h) => [0, 1, 2].map(t => piece(a, h, t)))), swap = odd(at.map(([p]) => [...FACES].findIndex(f => SOLVED[f] === centre[p])));
    const half = HALVES.map((all, n) => new Map(all.map(([k, { at: to, sum: s }]) => { let m = 1e9, by = null; const c = SETS[n].map((i, j) => cost[i][to[j]]); for (const t of TWISTS[s]) { const v = c[0][t[0]] + c[1][t[1]] + c[2][t[2]] + c[3][t[3]]; if (v < m) { m = v; by = t; } } return [k, [m, by]]; })));
    for (const p of PLACED) if (p.swap === swap) { const a = half[0].get(p[0]), b = half[1].get(p[1]), c = a[0] + b[0]; if (c <= best + NEAR) { best = Math.min(best, c); found.push([c, at, p.at, [a[1], b[1]]]); } }
  }
  if (!found.some(f => f[0] <= plain + cap)) return null;
  const all = found.filter(f => f[0] <= best + NEAR).sort((a, b) => a[0] - b[0]).map(([c, at, homesAt, by]) => {
    const colours = {}, read = Array(30); at.forEach(([p], f) => { colours[FACES[f]] = centre[p]; read[p * 5] = centre[p]; }); at.forEach((x, f) => { put[f] = x; });
    SETS.forEach((set, n) => set.forEach((i, j) => SPOTS[i].forEach((id, k) => { const colour = HOMES[homesAt[i]][(by[n][j] + k) % 3]; colours[id] = colour; read[look(spots[i][k])] = colour; })));
    const place = [...at.map(([p], f) => [FACES[f], [p, 0]]), ...SPOTS.flatMap((s, i) => s.map((id, k) => { const n = look(spots[i][k]); return [id, [Math.floor(n / 5), n % 5]]; }))];
    return { cost: c, colours, read: read.join(''), at: place };
  });
  const same = all.filter(x => x.read === all[0].read && x.cost < best + SAME * 100), other = all.find(x => x.read !== all[0].read);
  const places = [...new Map(same.map(x => [oneName(x.colours), { cube: new Cube(x.colours), at: x.at }]).reverse()).values()], cubes = places.map(p => p.cube), bent = [...all[0].read].map((c, i) => [Math.floor(i / 5), i % 5, c]).filter(([p, k, c]) => d[p][k][c] > own[p * 5 + k] + SAME);
  return { cubes, places, cost: best + middles, strain: best + middles - own.reduce((a, b) => a + b, 0), gap: other ? other.cost - best : NEAR, bent };
}

// ---- the colours: what each square of the photos is, whatever the light
const PLAIN = { Y: [236, 222, 50], W: [226, 224, 222], B: [40, 100, 205], G: [50, 165, 80], R: [195, 40, 52], O: [244, 125, 38] }, CS = Object.keys(PLAIN);
const { NOMINAL, centres, inLight, named, ownLights, shining } = colourReader({ fields: 5, centre: 0, plain: PLAIN, middle: 2 });
/** all: the squares of the six photos in plain light. How far each is from each colour as it looks on this Skewb: [photo][square]{colour: distance}. */
function distances(all, centre) {
  let now = Object.fromEntries(CS.map(c => [c, all[centre.indexOf(c)][0].map((v, j) => (v + NOMINAL[c][j]) / 2)]));
  for (let n = 0; n < 6; n++) {
    const to = Object.fromEntries(CS.map(c => [c, []])); all.forEach((g, i) => g.forEach((v, k) => to[k ? CS.reduce((a, b) => (far(v, now[b]) < far(v, now[a]) ? b : a)) : centre[i]].push(v)));
    now = Object.fromEntries(CS.map(c => [c, [0, 1, 2].map(j => (NOMINAL[c][j] * 2 + mid(to[c].map(v => v[j])) * to[c].length) / (2 + to[c].length))]));
  }
  return all.map((g, i) => g.map((v, k) => Object.fromEntries(CS.map(c => [c, k ? far(v, now[c]) : c === centre[i] ? 0 : 45]))));
}
/** Every way to read the photos, the simplest first: {centre, d, extra}: one light for all of them, more or less of it taken away; each photo in its own light; a lamp that shines on some squares. extra: how unlikely the names of the centres are. */
export function readings(faces) {
  const { centre, lamp, own, twice } = centres(faces), C = faces.map(f => linear(f.squares[0]));
  const one = () => [1, .5, 0].map(t => { const l = lamp.map(v => v ** t); return { way: 'one', centre, d: distances(faces.map((f, i) => inLight(f, centre[i], l)), centre) }; });
  const each = () => ownLights(faces, 3).map(({ centre: c, lamps }) => ({ way: 'each', centre: c, d: distances(faces.map((f, i) => f.squares.map(q => labOf(linear(q).map((v, k) => v / lamps[i][k])))), c) }));
  const shine = list => [...new Map(list.map(c => [c.join(), c])).values()].map(c => ({ way: 'shine', centre: c, d: shining(faces, c), extra: named(C, c)[0] }));
  return { one, each, shine, centre, own, twice, lights: c => faces.map((f, i) => inLight(f, c[i], lamp)) };
}
/** How far two read faces are from each other at the nearest of the four ways round, on average for a square, when one light more or less is allowed between them: red never becomes orange by it. */
export function nearness(a, b) {
  const [A, B] = [a, b].map(f => f.squares.map(q => linear(q).map(v => Math.max(v, .004)))), log = (x, y, k) => Math.log(x[k] / y[k]);
  return Math.min(...TURNS.map(w => {
    const pairs = [[A[0], B[0]], ...TURNS.map(k => [A[k + 1], B[(k + w) % 4 + 1]])], light = [0, 1, 2].map(k => mid(pairs.map(([x, y]) => log(x, y, k)))), all = mid(light), g = light.map(v => Math.exp(all + Math.max(-LAMPS, Math.min(LAMPS, v - all))));
    return pairs.reduce((s, [x, y]) => s + far(labOf(x), labOf(y.map((v, k) => v * g[k]))), 0) / 5;
  }));
}
/** Two photos of one face are nearer than this; and how much one light can be warmer than the other. */
const TWICE = 7, LAMPS = .35;
/** Photos bent further than CAP are no reading at all; up to CLEAN they show the Skewb nearly by themselves. Another Skewb that is not CLEARLY worse is shown too, and the reader chooses. (Drawn photos, test/read_photos.mjs; real ones will move these numbers, #130.) */
const CAP = 55, CLEAN = 3, CLEARLY = 45;
/** faces: six of readFace(). {error: 'twice', photos}: these two show one face; {error: 'misfit', photos}: no Skewb fits, and these photos fit least;
 *  or {cubes, unsures}: the Skewb, or several when more than one fits, the likeliest first; unsures: for each one its squares that were hard to read. */
export function assemble(faces) {
  let pair = null, least = TWICE; faces.forEach((f, i) => faces.slice(0, i).forEach((o, j) => { const n = nearness(f, o); if (n < least) { least = n; pair = [j, i]; } })); if (pair) return { error: 'twice', photos: pair };
  const R = readings(faces);
  const found = [], ask = list => list.forEach(x => { const t = together(x.d, x.centre, CAP); if (t) found.push({ ...t, worth: t.cost + (x.extra || 0) + 3 * t.strain, d: x.d, lab: R.lights(x.centre) }); });
  const one = R.one(); ask(one); if (!found.some(f => f.strain <= CLEAN && f.gap >= NEAR) || R.own.join() !== R.centre.join()) { const each = R.each(); ask(each); ask(R.shine([R.centre, ...each.map(e => e.centre)])); }
  if (!found.length) { const bends = one[0].d.map((_, i) => worst(one[0].d, i)), most = Math.max(...bends); return { error: 'misfit', photos: bends.map((v, i) => (v > most * .6 ? i : -1)).filter(i => i >= 0) }; }
  found.sort((a, b) => a.worth - b.worth); const cubes = [], unsures = [], has = new Set();
  for (const f of found) if (f.worth < found[0].worth + CLEARLY) for (const c of f.cubes) { const k = oneName(c.colours); if (!has.has(k)) { has.add(k); cubes.push(c); unsures.push(hard(f, c)); } }
  return { cubes, unsures };
}
/** How unclear photo i is by itself: its squares that are far from every colour. */
const worst = (d, i) => d[i].reduce((s, q) => s + Math.min(...Object.values(q)), 0);
/** The squares of c that were hard to read: bent, or nearly as near to another colour. A centre is compared with the triangles of its colour: a lamp that shines on it can give it another one's name. */
function hard(f, c) {
  const at = Object.fromEntries(f.places.find(p => p.cube === c).at), bent = new Set(f.bent.map(([p, k]) => p * 5 + k)), of = Object.fromEntries(CS.map(x => { const l = CELLS.filter(id => id.length > 1 && c.colours[id] === x).map(id => f.lab[at[id][0]][at[id][1]]); return [x, [0, 1, 2].map(j => mid(l.map(v => v[j])))]; }));
  const strange = id => { const v = f.lab[at[id][0]][0], to = far(v, of[c.colours[id]]); return to > 20 || CS.some(x => x !== c.colours[id] && far(v, of[x]) < to + 4); };
  return CELLS.filter(id => { const [p, k] = at[id], l = Object.values(f.d[p][k]).sort((a, b) => a - b); return k ? bent.has(p * 5 + k) || l[1] - l[0] < 6 : strange(id); });
}
