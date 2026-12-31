// Six read photos, in any order and any way round -> one Polaris. The stars change places, so a star doesn't say which side its photo shows: every order and every way round is tried, and the corners and leaves decide.
// Of all cubes that turning can give, the one is taken whose colours are nearest to the photos. The first photo is in front, as it was taken. A photo has 13 fields, in the order of PLACES in photos.js, the star first.
import { assign } from '../../shared/assign.js';
import { colourReader, far, labOf, linear, mid } from '../../shared/light.js';
import { FIELDS, HOME, ROTATIONS, SIDES, SPOTS, away, carried, even } from './hand.js';
import { PLACES, SPUN } from './photos.js';

const N = PLACES.length, CS = ['Y', 'W', 'B', 'G', 'R', 'O'], TURNS = [0, 1, 2, 3], NEAR = 40, CLEAR = 10, SAME = 1e-6, NUM = Object.fromEntries(CS.map((c, i) => [c, i]));
/** The field of each side at each place, and back: field -> [side, place]. */
const SHOWN = SIDES.map(s => PLACES.map(([u, v], i) => (i ? s.cells.filter(c => !c[0].startsWith('star')) : s.cells.filter(c => c[0].startsWith('star'))).map(([id, x, y, w, h]) => [Math.hypot(x + w / 2 - u, y + h / 2 - v), id]).sort((a, b) => a[0] - b[0])[0][1])), AT = Object.fromEntries(SHOWN.flatMap((l, s) => l.map((id, i) => [id, [s, i]])));
/** ROUND[turns][place]: which place of the photo is there when the photo was turned so many quarters clockwise. */
const ROUND = TURNS.map(n => PLACES.map((_, i) => { for (let k = 0; k < n; k++) i = SPUN[i]; return i; }));
const PLACE = SPOTS.map(s => s.fields.map(id => AT[id])), KINDS = ['corner', 'leaf'];
/** The colours of each piece, read in the direction round from each of its fields: {q, cols}. */
const WAYS = Object.fromEntries(KINDS.map(k => [k, [...HOME].filter(([key]) => key.startsWith(k)).map(([key, q]) => ({ q, cols: [...key.slice(k.length)].map(c => NUM[c]) }))]));
/** The corners and the leaves stay in their groups; held a quarter turn round, the two groups change places: [side][group] = {to: the spots, where each piece is at home when the cube is held so, from: the pieces}. The spots and the pieces have the same order in a solved cube, so an even order can be made by turning. */
const GROUPS = [0, 1].map(side => [['corner', 0], ['corner', 1], ['leaf', 0], ['leaf', 1]].map(([k, n]) => { const from = SPOTS.filter(s => s.kind === k && s.group === n).map(s => s.q), to = from.map(q => (side ? away[q] : q)); return { k, from, to: to.map(q => SPOTS.findIndex(s => s.q === q)), ways: from.map(q => WAYS[k].filter(w => w.q === q).map(w => w.cols)) }; }));
const STARS = [0, 1].map(side => { const from = SPOTS.filter(s => s.kind === 'star').map(s => s.q); return { of: from.map(q => [...HOME].find(([key, p]) => key.startsWith('star') && p === q)[0].slice(4)), side: from.map(q => AT[SPOTS.find(s => s.q === (side ? away[q] : q)).fields[0]][0]) }; });

/** The cheapest even way to give every row its own column: [cost, the column of each row]. The cheapest way of all is nearly always even; if not, the next ones are looked at, one after the other. */
export function evenly(cost) {
  const BIG = 1e5, price = (m, to) => to.reduce((s, c, r) => s + m[r][c], 0), first = assign(cost), list = [{ m: cost, to: first, v: price(cost, first), from: 0 }];
  for (let n = 0; list.length && n < 80; n++) {
    list.sort((a, b) => a.v - b.v); const { m, to, v, from } = list.shift(); if (v >= BIG) break; if (even(to)) return [v, to];
    for (let r = from; r < to.length; r++) { const x = m.map((row, i) => row.map((c, j) => (i < r ? (j === to[i] ? c : BIG) : i === r && j === to[i] ? BIG : c))), t = assign(x); list.push({ m: x, to: t, v: price(x, t), from: r }); }
  }
  return [1e6, first];
}

const HOLDS = ROTATIONS.map(r => carried(r));
/** The same for one cube, whichever way it is held. */
export const oneName = colours => HOLDS.map(to => { const c = {}; for (const id of FIELDS) c[to[id]] = colours[id]; return FIELDS.map(id => c[id]).join(''); }).sort()[0];

/** d[photo][place]{colour: how far it is from this colour}; centre[photo]: the colour of its star, six different ones.
 *  {cubes: [{colours, at}], cost, strain, gap, bent}: the cube, or several when the same photos fit more than one. at: field -> [photo, place]. cost: how far it is from the photos; strain: how much further than each field by itself, 0 when the photos show it as it is.
 *  gap: how much further the next way is to put the photos together that reads a field otherwise (NEAR = that far or more). bent: [photo, place, colour], the fields that by themselves look like another colour.
 *  cap: a cube that bends the photos more than this is not looked for; null when there is no other. */
export function together(d, centre, cap = 1e6) {
  const M = 6 * N, D = new Float64Array(M * 6); d.forEach((p, i) => p.forEach((q, k) => CS.forEach((c, n) => { D[(i * N + k) * 6 + n] = q[c]; })));
  const own = d.flatMap(p => p.map(q => Math.min(...CS.map(c => q[c])))), plain = own.reduce((s, v, i) => s + (i % N ? v : 0), 0), kept = { corner: new Float64Array(M ** 3).fill(-1), leaf: new Float64Array(M * M).fill(-1) };
  const price = (a, cols) => { let s = 0; for (let i = 0; i < cols.length; i++) s += D[a[i] * 6 + cols[i]]; return s; };
  /** How much this place bends the photos at least, whatever piece is there. */
  const least = (k, a) => { const l = kept[k], key = a.reduce((s, v) => s * M + v, 0); if (l[key] < 0) { let m = 1e9; for (const w of WAYS[k]) m = Math.min(m, price(a, w.cols)); l[key] = Math.max(0, m - a.reduce((s, v) => s + own[v], 0)); } return l[key]; };
  const put = [], used = [], order = [0, 1, 4, 3, 5, 2], look = ([f, i]) => put[f][0] * N + ROUND[put[f][1]][i], pieces = SPOTS.map((s, i) => [s.kind, PLACE[i]]).filter(([k]) => k !== 'star');
  const ready = order.map((f, n) => pieces.filter(([, l]) => l.some(x => x[0] === f) && l.every(x => order.indexOf(x[0]) <= n)).sort(([a], [b]) => (a === b ? 0 : a === 'corner' ? -1 : 1)));
  // a side that looks the same another way round, a finished one say, is tried once: every field is clearly one colour, and the colours are the same
  const seen = d.map(p => p.map(q => { const l = CS.map(c => [q[c], c]).sort((x, y) => x[0] - y[0]); return l[1][0] - l[0][0] > CLEAR ? l[0][1] : '?'; })), ways = seen.map(p => TURNS.filter(w => !TURNS.slice(0, w).some(v => PLACES.every((_, i) => p[ROUND[w][i]] !== '?' && p[ROUND[w][i]] === p[ROUND[v][i]]))));
  const tries = [], go = (n, bend) => {
    if (n === 6) { tries.push([plain + bend, put.map(x => x.slice())]); return; }
    for (let p = n ? 1 : 0; p < (n ? 6 : 1); p++) if (!used[p]) {
      used[p] = true;
      for (const w of n ? ways[p] : [0]) { put[order[n]] = [p, w]; let b = bend; for (const [k, l] of ready[n]) { b += least(k, l.map(look)); if (b > cap + NEAR) break; } if (b <= cap + NEAR) go(n + 1, b); }
      used[p] = false;
    }
  };
  go(0, 0); tries.sort((a, b) => a[0] - b[0]);
  const stars = centre.reduce((s, c, i) => s + d[i][0][c], 0), found = []; let best = plain + cap;
  for (const [low, at] of tries) {
    if (low > best + NEAR) break;
    at.forEach((x, f) => { put[f] = x; }); const here = PLACE.map(l => l.map(look));
    for (const side of [0, 1]) {
      const s = STARS[side]; if (!even(s.of.map(c => s.side.findIndex(f => centre[at[f][0]] === c)))) continue;
      const by = GROUPS[side].map(({ ways: of, to }) => of.map(l => to.map(q => l.reduce((m, cols) => { const v = price(here[q], cols); return v < m[0] ? [v, cols] : m; }, [1e9])))), cost = by.map(g => g.map(r => r.map(x => x[0]))), floor = cost.map(g => Math.max(g.reduce((s, r) => s + Math.min(...r), 0), g[0].reduce((s, _, c) => s + g.reduce((m, r) => Math.min(m, r[c]), 1e9), 0)));      // floor: what each group costs at least; often it is too much already, and the slow part isn't needed
      let sum = floor.reduce((s, v) => s + v, 0); const sits = []; for (let g = 0; g < 4 && sum <= best + NEAR; g++) { const [v, t] = evenly(cost[g]); sum += v - floor[g]; t.forEach((c, r) => sits.push([GROUPS[side][g].to[c], by[g][r][c][1]])); }
      if (sum <= best + NEAR) { best = Math.min(best, sum); found.push([sum, at, sits]); }
    }
  }
  if (!found.some(f => f[0] <= plain + cap)) return null;
  const all = found.filter(f => f[0] <= best + NEAR).sort((a, b) => a[0] - b[0]).map(([cost, at, sits]) => {
    const colours = {}, read = Array(M), where = {}; at.forEach((x, f) => { put[f] = x; const id = SHOWN[f][0]; colours[id] = read[x[0] * N] = centre[x[0]]; where[id] = [x[0], 0]; });
    for (const [q, cols] of sits) SPOTS[q].fields.forEach((id, i) => { const n = look(PLACE[q][i]); colours[id] = read[n] = CS[cols[i]]; where[id] = [Math.floor(n / N), n % N]; });
    return { cost, read: read.join(''), cube: { colours, at: where } };
  });
  const same = all.filter(x => x.read === all[0].read && x.cost < best + SAME * 100), other = all.find(x => x.read !== all[0].read), once = (l, name) => [...new Map(l.map(x => [name(x.colours), x]).reverse()).values()].reverse(), cubes = once(once(same.map(x => x.cube), c => FIELDS.map(id => c[id]).join('')), oneName);
  return { cubes, cost: best + stars, strain: best + stars - own.reduce((a, b) => a + b, 0), gap: other ? other.cost - best : NEAR, bent: [...all[0].read].map((c, i) => [Math.floor(i / N), i % N, c]).filter(([p, k, c]) => d[p][k][c] > own[p * N + k] + SAME) };
}

// ---- the colours: what each field of the photos is, whatever the light
const PLAIN = { Y: [236, 222, 50], W: [226, 224, 222], B: [40, 100, 205], G: [50, 165, 80], R: [195, 40, 52], O: [244, 125, 38] };
const { NOMINAL, centres, inLight, named, ownLights, shining } = colourReader({ fields: N, centre: 0, plain: PLAIN, middle: 2 });
/** all: the fields of the six photos in plain light. How far each is from each colour as it looks on this cube: [photo][place]{colour: distance}. */
function distances(all, centre) {
  let now = Object.fromEntries(CS.map(c => [c, all[centre.indexOf(c)][0].map((v, j) => (v + NOMINAL[c][j]) / 2)]));
  for (let n = 0; n < 6; n++) {
    const to = Object.fromEntries(CS.map(c => [c, []])); all.forEach((g, i) => g.forEach((v, k) => to[k ? CS.reduce((a, b) => (far(v, now[b]) < far(v, now[a]) ? b : a)) : centre[i]].push(v)));
    now = Object.fromEntries(CS.map(c => [c, [0, 1, 2].map(j => (NOMINAL[c][j] * 2 + mid(to[c].map(v => v[j])) * to[c].length) / (2 + to[c].length))]));
  }
  return all.map((g, i) => g.map((v, k) => Object.fromEntries(CS.map(c => [c, k ? far(v, now[c]) : c === centre[i] ? 0 : 45]))));
}
/** Every way to read the photos, the simplest first: {way, centre, d, extra}: one light for all of them, more or less of it taken away; each photo in its own light; a lamp that shines on some fields. extra: how unlikely the names of the stars are. */
export function readings(faces) {
  const { centre, lamp, own } = centres(faces), C = faces.map(f => linear(f.squares[0]));
  const one = () => [1, .5, 0].map(t => { const l = lamp.map(v => v ** t); return { way: 'one', centre, d: distances(faces.map((f, i) => inLight(f, centre[i], l)), centre) }; });
  const each = () => ownLights(faces, 3).map(({ centre: c, lamps }) => ({ way: 'each', centre: c, d: distances(faces.map((f, i) => f.squares.map(q => labOf(linear(q).map((v, k) => v / lamps[i][k])))), c) }));
  const shine = list => [...new Map(list.map(c => [c.join(), c])).values()].map(c => ({ way: 'shine', centre: c, d: shining(faces, c), extra: named(C, c)[0] }));
  return { one, each, shine, centre, own, lights: c => faces.map((f, i) => inLight(f, c[i], lamp)) };
}
/** How far two read sides are from each other at the nearest of the four ways round, on average for a field, when one light more or less is allowed between them: red never becomes orange by it. */
export function nearness(a, b) {
  const [A, B] = [a, b].map(f => f.squares.map(q => linear(q).map(v => Math.max(v, .004)))), log = (x, y, k) => Math.log(x[k] / y[k]);
  return Math.min(...TURNS.map(w => {
    const pairs = A.map((x, i) => [x, B[ROUND[w][i]]]), light = [0, 1, 2].map(k => mid(pairs.map(([x, y]) => log(x, y, k)))), all = mid(light), g = light.map(v => Math.exp(all + Math.max(-LAMPS, Math.min(LAMPS, v - all))));
    return pairs.reduce((s, [x, y]) => s + far(labOf(x), labOf(y.map((v, k) => v * g[k]))), 0) / N;
  }));
}
/** Two photos of one side are nearer than this; and how much one light can be warmer than the other. */
const TWICE = 7, LAMPS = .35;
/** Photos bent further than CAP are no reading at all; up to CLEAN they show the cube nearly by themselves. Another cube that is not CLEARLY worse, or that bends its own reading by hardly more (CLOSE), is shown too, and the reader chooses. */
const CAP = 200, CLEAN = 8, CLEARLY = 60, CLOSE = 15;
/** faces: six of readFace(). {error: 'twice', photos}: these two show one side; {error: 'misfit', photos}: no cube fits, and these photos fit least;
 *  or {cubes, unsures}: cubes: [{colours, at}], the cube, or several when more than one fits, the likeliest first; unsures: for each one its fields that were hard to read. */
export function assemble(faces) {
  let pair = null, least = TWICE; faces.forEach((f, i) => faces.slice(0, i).forEach((o, j) => { const n = nearness(f, o); if (n < least) { least = n; pair = [j, i]; } })); if (pair) return { error: 'twice', photos: pair };
  const R = readings(faces), found = [], ask = list => list.forEach(x => { const t = together(x.d, x.centre, CAP); if (t) found.push({ ...t, way: x.way, worth: t.cost + (x.extra || 0) + 3 * t.strain, d: x.d, lab: R.lights(x.centre) }); });
  const one = R.one(); ask(one); if (!found.some(f => f.strain <= CLEAN && f.gap >= NEAR) || R.own.join() !== R.centre.join()) { const each = R.each(); ask(each); ask(R.shine([R.centre, ...each.map(e => e.centre)])); }
  if (!found.length) { const bends = one[0].d.map((_, i) => worst(one[0].d, i)), most = Math.max(...bends); return { error: 'misfit', photos: bends.map((v, i) => (v > most * .6 ? i : -1)).filter(i => i >= 0) }; }
  found.sort((a, b) => a.worth - b.worth); const cubes = [], unsures = [], has = new Set();
  for (const f of found) if (f.worth < found[0].worth + CLEARLY || f.strain < found[0].strain + CLOSE) for (const c of f.cubes) { const k = oneName(c.colours); if (!has.has(k)) { has.add(k); cubes.push(c); unsures.push(hard(f, c)); } }
  return { cubes, unsures, found };
}
/** How unclear photo i is by itself: its fields that are far from every colour. */
const worst = (d, i) => d[i].reduce((s, q) => s + Math.min(...Object.values(q)), 0);
/** The fields of c that were hard to read: bent, or nearly as near to another colour. A star is compared with the other fields of its colour: a lamp that shines on it can give it another one's name. */
function hard(f, { colours, at }) {
  const bent = new Set(f.bent.map(([p, k]) => p * N + k)), of = Object.fromEntries(CS.map(x => { const l = FIELDS.filter(id => at[id][1] && colours[id] === x).map(id => f.lab[at[id][0]][at[id][1]]); return [x, [0, 1, 2].map(j => mid(l.map(v => v[j])))]; }));
  const strange = id => { const v = f.lab[at[id][0]][0], to = far(v, of[colours[id]]); return to > 25 || CS.some(x => x !== colours[id] && far(v, of[x]) < to + 4); };
  const clear = f.strain <= CLEAN && f.gap >= NEAR;      // the whole cube fits so well, and any other one so badly, that a pale field here and there is no doubt: then only the stars are looked at
  return FIELDS.filter(id => { const [p, k] = at[id], l = Object.values(f.d[p][k]).sort((a, b) => a - b); return k ? !clear && (bent.has(p * N + k) || l[1] - l[0] < 6) : strange(id); });
}
