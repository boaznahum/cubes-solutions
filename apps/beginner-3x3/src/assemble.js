// Six read faces, in any order and any way round -> one cube. For a 3x3 every square must be right, so the reading is not square by square
// alone: of all real cubes (every piece once) the one is taken whose colours are nearest to the photos. The light and the colours: apps/shared/light.js.
import { colourReader, far, labOf, linear, mid, spun } from '../../shared/light.js';
import { CELLS, Cube, FACES } from './cube.js';
import { HOMES, NAMES, SPOTS, legal, pieceIn } from './legal.js';

const FACE_OF = { B: 'F', R: 'R', G: 'B', O: 'L', Y: 'U', W: 'D' }, CS = Object.keys(NAMES), spin = spun(3);
const PLAIN = { Y: [236, 222, 50], W: [226, 224, 222], B: [40, 90, 200], G: [55, 165, 80], R: [190, 40, 55], O: [242, 125, 40] };
const { NOMINAL, centres, inLight, ownLights, shining } = colourReader({ n: 3, plain: Object.fromEntries(CS.map(c => [c, PLAIN[c]])), middle: 2 });

/** How far two read faces are from each other, on average for a square, at the nearest of the four ways round. */
export function nearness(a, b) {
  const [A, B] = [a, b].map(f => f.squares.map(q => labOf(linear(q))));
  let at = [...Array(9).keys()], best = 1e9;
  for (let n = 0; n < 4; n++) { best = Math.min(best, at.reduce((t, to, k) => t + far(A[k], B[to]), 0) / 9); at = at.map(spin); }
  return best;
}
/** Two photos of one face are nearer than this; the nearest two faces of made-up cubes are not (test/near.mjs). */
const SAME = 9;
/** all: the squares of the six photos in plain light. How far each is from each colour: [photo][square]{colour: distance}. */
function distances(all, centre) {
  // what each colour looks like on this cube: from all six photos together, starting with the known centres
  let now = Object.fromEntries(CS.map(c => [c, all[centre.indexOf(c)][4].map((v, j) => (v + NOMINAL[c][j]) / 2)]));
  for (let n = 0; n < 6; n++) {
    const to = {};
    all.forEach((g, i) => g.forEach((v, k) => { const c = k === 4 ? centre[i] : CS.reduce((a, b) => (far(v, now[b]) < far(v, now[a]) ? b : a)); (to[c] = to[c] || []).push(v); }));
    now = Object.fromEntries(CS.map(c => [c, [0, 1, 2].map(j => (NOMINAL[c][j] * 2 + mid(to[c].map(v => v[j])) * to[c].length) / (2 + to[c].length))]));
  }
  return all.map((g, i) => g.map((v, k) => Object.fromEntries(CS.map(c => [c, k === 4 ? (c === centre[i] ? 0 : 45) : far(v, now[c])]))));
}

/** Each photo in its own light (issue 108): [{centre, look}, ...] */
const ownLooks = faces => ownLights(faces, 3).map(({ centre, lamps }) => ({ centre, look: distances(faces.map((f, i) => f.squares.map(q => labOf(linear(q).map((v, k) => v / lamps[i][k])))), centre) }));
/** The six centres first. Then for each photo, each square: how far it is from each colour. */
function colours(faces) {
  const { centre, lamp, own, twice } = centres(faces);
  // in the light of the six centres (1), in plain light (0), in between: a phone may colour each photo its own way
  const looks = [1, .5, 0].map(t => { const lampT = lamp.map(v => v ** t); return distances(faces.map((f, i) => inLight(f, centre[i], lampT)), centre); });
  // the same face photographed twice? Then its other squares look the same too. (A glare on one centre looks like it, and is not.)
  const again = twice.filter(i => faces.some((o, j) => j !== i && nearness(faces[i], o) < SAME));
  if (again.length) return { error: 'twice', twice: again.map(i => own[i]), missing: again.map(i => centre[i]) };
  return { centre, looks };
}

/** What each photo shows by itself, square by square, before a real cube is made of it (for the tests). */
export const seen = faces => { const { centre, looks } = colours(faces); return looks && looks[0].map((g, i) => g.map((d, k) => (k === 4 ? centre[i] : CS.reduce((a, b) => (d[b] < d[a] ? b : a)))).join('')); };

/** The cheapest way to give every row its own column (Hungarian method). cost[row][column] -> column of each row */
function assign(cost) {
  const n = cost.length, u = Array(n + 1).fill(0), v = Array(n + 1).fill(0), p = Array(n + 1).fill(0), way = Array(n + 1).fill(0);
  for (let i = 1; i <= n; i++) {
    p[0] = i; let j0 = 0; const least = Array(n + 1).fill(1e9), used = Array(n + 1).fill(false);
    do {
      used[j0] = true; let d = 1e9, j1 = 0;
      for (let j = 1; j <= n; j++) if (!used[j]) { const c = cost[p[j0] - 1][j - 1] - u[p[j0]] - v[j]; if (c < least[j]) { least[j] = c; way[j] = j0; } if (least[j] < d) { d = least[j]; j1 = j; } }
      for (let j = 0; j <= n; j++) if (used[j]) { u[p[j]] += d; v[j] -= d; } else least[j] -= d;
      j0 = j1;
    } while (p[j0]);
    do { p[j0] = p[way[j0]]; j0 = way[j0]; } while (j0);
  }
  const out = []; for (let j = 1; j <= n; j++) out[p[j] - 1] = j - 1; return out;
}
const KINDS = [2, 3].map(n => ({ spots: SPOTS.filter(p => p.length === n), homes: HOMES.filter(h => h.length === n) }));
/** The real cube that is nearest to these distances: far[square][colour]. */
function nearest(d) {
  const col = Object.fromEntries(CELLS.filter(id => id.endsWith('22')).map(id => [id, CS.find(c => d[id][c] === 0)]));
  let cost = 0;
  for (const { spots, homes } of KINDS) {
    const way = spots.map(p => homes.map(h => h.map((_, by) => [h.reduce((s, c, i) => s + d[p[(i + by) % p.length]][c], 0), by]).sort((a, b) => a[0] - b[0])[0]));
    assign(way.map(r => r.map(x => x[0]))).forEach((h, i) => { const [c, by] = way[i][h]; cost += c; homes[h].forEach((x, k) => { col[spots[i][(k + by) % spots[i].length]] = x; }); });
  }
  return { col, cost };
}

/** What the photos show when each colour must be there nine times, whatever the pieces are: {square: colour}. A square that is hard to read gets its colour from the count. */
function counted(d) {
  const ids = CELLS.filter(id => !id.endsWith('22')), to = assign(ids.map(id => ids.map((_, j) => d[id][CS[j >> 3]])));
  return Object.fromEntries(CELLS.map(id => [id, id.endsWith('22') ? CS.find(c => d[id][c] === 0) : CS[to[ids.indexOf(id)] >> 3]]));
}
/** faces: six of readFace(). Returns {error: 'twice', twice, missing}: a face is there twice; {error: 'misfit', photos}: no cube fits, these photos fit least; {error: 'moved'}: the photos are clear, but many stickers are in wrong places; or {cubes, unsure}: cubes = the cube, or several when the photos fit more than one;
 *  moved = with a few stickers in wrong places: these squares; the cube is then as the photos show it, and no real one;
 *  unsure = squares whose own colour looked different from what the cube must have. solvable = false: no real cube that can be solved fits. */
export function assemble(faces) {
  const c = colours(faces); let r = c.error ? c : judged(c.looks.map(l => [l, c.centre]));
  if (c.error || !clean(r)) for (const o of ownLooks(faces)) { const x = judged([[o.look, o.centre]]); if (clean(x)) { r = x; break; } }
  if (c.error || (clean(r) && !r.strain)) return r;                  // every square by itself already says the same: nothing better to find
  const x = judged([[shining(faces, c.centre), c.centre]]);
  return clean(x) && x.strain <= SHINY && !(clean(r) && r.strain <= x.strain) ? x : r;
}
/** The reading with shine explains much, so it must need little bending. Made-up shine: with 40 a few more cubes are read, and still no false one (test/shine.mjs, test/turned.mjs). */
const SHINY = 30;
/** The photos show one real cube, or several, and nothing speaks against it. */
const clean = r => !r.error && !r.moved && r.solvable;
/** The best of these readings, and what is wrong with it. looks: [[distances, centres], ...] */
function judged(looks) {
  let best = null;
  for (const [look, centre] of looks) { const r = together(look, centre); if (!best || r.cost < best.cost - 1) best = r; }
  if (!best.cubes.length) return { error: 'misfit', photos: [] };
  if (best.off.length && best.over > OVER) {
    const sure = best.doubt < best.over / 2;                         // the photos are easy to read: then it is the cube that is wrong
    if (best.off.length < 5 && (sure || best.strain <= STRAIN)) return { cubes: [new Cube(best.shown)], solvable: false, moved: best.off, unsure: [] };
    if (sure) return { error: 'moved' };
  }
  if (best.strain > STRAIN) { const most = Math.max(...best.bent); return { error: 'misfit', strain: best.strain, photos: best.bent.map((v, i) => (v > most / 2 ? i : -1)).filter(i => i >= 0) }; }
  return best;
}
/** How far the photos must be bent to give a real cube. Made-up photos, 60 readings: right ones up to 89, wrong ones from 185; a face of another cube: mostly over 130. */
const STRAIN = 100;
/** Stickers in wrong places: a real cube is so much further from the photos than the same squares with each colour nine times. 77 readings of good cubes, also in bad light: up to 7; with two or more stickers moved: from 19 (test/stickers.mjs). */
const OVER = 15;
function together(look, centre) {
  const sides = {}, first = d => CS.reduce((a, b) => (d[b] < d[a] ? b : a));      // face -> its 4 ways round: {square: distances}
  look.forEach((squares, i) => {
    const face = FACE_OF[centre[i]];
    let at = [...Array(9).keys()];
    sides[face] = [0, 1, 2, 3].map(() => { const out = {}; squares.forEach((d, k) => { out[face + (Math.floor(at[k] / 3) + 1) + (at[k] % 3 + 1)] = d; }); at = at.map(spin); return out; });
  });
  // edges between two faces that no cube has: how many, for each way round of the two
  const meet = {}, edges = SPOTS.filter(p => p.length === 2);
  for (const p of edges) for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) if (!pieceIn([first(sides[p[0][0]][i][p[0]]), first(sides[p[1][0]][j][p[1]])])) meet[p[0][0] + i + p[1][0] + j] = 1;
  const corners = SPOTS.filter(p => p.length === 3), ways = [];
  // a face that looks the same when it is turned is tried only once: on a cube with a pattern the doubles pushed the reader's own cube out (issue 55)
  const looks = Object.fromEntries([...FACES].map(f => [f, sides[f].map(s => Object.keys(s).sort().map(id => first(s[id])).join(''))])), again = f => looks[f].map((l, i) => looks[f].indexOf(l) < i), double = Object.fromEntries([...FACES].map(f => [f, again(f)]));
  for (let n = 0; n < 4096; n++) {
    const w = Object.fromEntries([...FACES].map((f, i) => [f, (n >> (2 * i)) & 3])); if ([...FACES].some(f => double[f][w[f]])) continue;
    let bad = edges.reduce((s, [a, b]) => s + (meet[a[0] + w[a[0]] + b[0] + w[b[0]]] || 0), 0);
    if (bad < 7) { bad += corners.reduce((s, p) => s + !pieceIn(p.map(id => first(sides[id[0]][w[id[0]]][id]))), 0); ways.push([bad, w]); }
  }
  ways.sort((a, b) => a[0] - b[0]);
  let found = ways.filter(([bad], i) => i < 80 || !bad).map(([, w]) => { const d = Object.assign({}, ...[...FACES].map(f => sides[f][w[f]])), { col, cost } = nearest(d); return { col, cost, d, ok: legal(col).ok }; });
  if (!found.length) return { cubes: [], cost: 1e9, unsure: [] };
  // a cube that can be solved wins, unless another one fits the photos much better
  const least = Math.min(...found.map(f => f.cost)), good = found.filter(f => f.ok && f.cost < least + 25), top = good.length ? good : found, low = Math.min(...top.map(f => f.cost));
  found = top.filter(f => f.cost < low + .5);
  const seen = new Set(), cubes = found.filter(f => { const k = CELLS.map(id => f.col[id]).join(''); return !seen.has(k) && seen.add(k); });
  const { d, col } = cubes[0], bend = id => d[id][col[id]] - d[id][first(d[id])], total = ids => Math.round(ids.reduce((t, id) => t + bend(id), 0));
  const shown = counted(d), off = CELLS.filter(id => shown[id] !== col[id]), more = (a, b) => Math.round(CELLS.reduce((t, id) => t + d[id][a[id]] - d[id][b[id]], 0));
  return { shown, over: more(col, shown), doubt: more(shown, Object.fromEntries(CELLS.map(id => [id, first(d[id])]))), off, cubes: cubes.map(f => new Cube(f.col)), solvable: good.length > 0, cost: low, strain: total(CELLS), bent: centre.map(c => total(CELLS.filter(id => id[0] === FACE_OF[c]))), unsure: CELLS.filter(id => bend(id) > 0), unsures: cubes.map(f => CELLS.filter(id => f.d[id][f.col[id]] > f.d[id][first(f.d[id])])) };
}
