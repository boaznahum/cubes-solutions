// Six read faces, in any order and any way round -> one cube. For a 3x3 every square must be right, so the reading is not square by square
// alone: of all real cubes (every piece once) the one is taken whose colours are nearest to the photos. The light and the colours: apps/shared/light.js.
import { assign } from '../../shared/assign.js';
import { colourReader, far, labOf, linear, mid, spun } from '../../shared/light.js';
import { CELLS, Cube, FACES } from './cube.js';
import { HOMES, NAMES, SPOTS, legal, pieceIn } from './legal.js';

const FACE_OF = { B: 'F', R: 'R', G: 'B', O: 'L', Y: 'U', W: 'D' }, CS = Object.keys(NAMES), spin = spun(3);
const PLAIN = { Y: [236, 222, 50], W: [226, 224, 222], B: [40, 90, 200], G: [55, 165, 80], R: [190, 40, 55], O: [242, 125, 40] };
const { NOMINAL, centres, inLight, named, ownLights, shining } = colourReader({ n: 3, plain: Object.fromEntries(CS.map(c => [c, PLAIN[c]])), middle: 2 });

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
/** Red and orange the wrong way round? In any one light, also with shine on it, orange has more green for its blue than red has: true on every cube, also where orange is nearly red (issue 134). */
const redOrange = (C, p) => { const green = c => { const [, g, b] = C[p.indexOf(c)]; return Math.log((g + .003) / (b + .003)); }; return green('O') < green('R'); };
/** The same with all nine of each, where they shine least: how much lighter the orange ones are than the red ones, 2 to 6 on real photos in every light. One middle square alone can mislead, and a cube with a pattern is often a real one with both colours exchanged too. look: [photo][square]{colour: distance}; no `deep`: nothing is known, 9. */
function lighter(faces, look) {
  if (!faces.every(f => f.deep)) return 9;
  const red = c => { const l = look.flatMap((g, i) => g.map((d, k) => (CS.every(x => d[c] <= d[x]) ? linear(faces[i].deep[k]) : null)).filter(Boolean)).map(([r, , b]) => Math.max(0, r - b)); return l.length ? mid(l) : 0; };
  return (red('O') + .002) / (red('R') + .002);
}
const swapped = p => p.map(c => ({ R: 'O', O: 'R' }[c] || c));
/** The six centres first. Then for each photo, each square: how far it is from each colour. */
function colours(faces) {
  const { centre, lamp, own, twice } = centres(faces);
  // in the light of the six centres (1), in plain light (0), in between: a phone may colour each photo its own way
  const looks = [1, .5, 0].map(t => { const lampT = lamp.map(v => v ** t); return distances(faces.map((f, i) => inLight(f, centre[i], lampT)), centre); });
  // the same face photographed twice? Then its other squares look the same too. (A glare on one centre looks like it, and is not.)
  const again = twice.filter(i => faces.some((o, j) => j !== i && nearness(faces[i], o) < SAME));
  if (again.length) {
    const other = i => faces.map((_, j) => j).filter(j => j !== i).reduce((a, b) => (nearness(faces[i], faces[b]) < nearness(faces[i], faces[a]) ? b : a));
    return { error: 'twice', twice: [...new Set(again.map(i => own[i]))], missing: again.map(i => centre[i]), photos: [...new Set([...again, ...again.map(other)])].sort((a, b) => a - b) };
  }
  return { centre, looks };
}

/** What each photo shows by itself, square by square, before a real cube is made of it (for the tests). */
export const seen = faces => { const { centre, looks } = colours(faces); return looks && looks[0].map((g, i) => g.map((d, k) => (k === 4 ? centre[i] : CS.reduce((a, b) => (d[b] < d[a] ? b : a)))).join('')); };

/** Every piece, any way round: how the colours can stand on an edge, and on a corner (clockwise). */
const ANYWAY = Object.fromEntries([2, 3].map(n => [n, HOMES.filter(h => h.length === n).flatMap(h => h.map((_, by) => h.map((_, i) => h[(i + by) % n])))]));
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
/** faces: six of readFace(). Returns {error: 'twice', twice, missing, photos}: a face is there twice, in these photos; {error: 'misfit', photos}: no cube fits, these photos fit least; {error: 'moved'}: the photos are clear, but many stickers are in wrong places; or {cubes, unsure}: cubes = the cube, or several when the photos fit more than one;
 *  moved = with a few stickers in wrong places: these squares; the cube is then as the photos show it, and no real one;
 *  unsure = squares whose own colour looked different from what the cube must have. solvable = false: no real cube that can be solved fits. */
export function assemble(faces) {
  const c = colours(faces); let r = c.error ? c : judged(c.looks.map(l => [l, c.centre])); const middles = [c.centre], right = x => clean(x) && lighter(faces, x.look) >= 1;
  if (c.error || !right(r)) for (const o of ownLooks(faces)) { middles.push(o.centre); if (!right(r)) { const x = judged([[o.look, o.centre]]); if (right(x)) r = x; } }
  if (c.error || (right(r) && !r.strain && middles.length < 2)) return r;                  // every square by itself already says the same: nothing better to find
  // Which photo has which middle square? In strong light the first guess can be wrong, so the others are tried too. Each colour is only compared with its own middle square here,
  // so a cube with two names exchanged fits as well as the right one: how good the names are counts too.
  const C = faces.map(f => linear(f.squares[4])), names = new Map(middles.map(m => (redOrange(C, m) ? swapped(m) : m)).map(m => [m.join(''), m])); let best = null, least = 1e9;
  for (const m of names.values()) { const x = judged([[shining(faces, m), m]]), all = x.cost + named(C, m)[0]; if (right(x) && x.cost < BAD && all < least) { best = x; least = all; } }
  if (!right(r) && faces.every(f => f.deep) && !(best && !best.strain)) { const x = underShine(faces); if (x && !(best && best.strain < x.strain)) return x; }      // both read a cube: the one that needs less bending
  if (best && best.strain <= SHINY && !(right(r) && r.strain <= best.strain && r.cost < best.cost + 200)) return best;
  return clean(r) && (r.cost > POOR || !right(r)) ? misfit(r) : r;                  // it is a real cube, but hardly any square looks like it: better new photos than a false cube
}
// Shine on most of the stickers, on the middle squares too: only where nothing else reads the photos. Each square is read where it shines least (`deep`, photos.js), and is a middle square's colour, darker or lighter, with white light on top;
// here the middle square may itself have white light on it, so a part of that is also taken away.
const DARK = Array.from({ length: 21 }, (_, i) => -1.8 + i * .15), WHITE = Array.from({ length: 21 }, (_, i) => i * .04), LESS = [0, .5, .8, .95];
/** All that a colour can look like: [[lightness and colour, what it costs to believe it], ...] */
const looksOf = (bases, white, shines) => bases.flatMap(b => DARK.flatMap(a => (shines ? WHITE : [0]).map(g => [labOf(b.map((v, k) => Math.min(1, v * Math.exp(a) + g * white[k]))), 4 * Math.abs(a) + 10 * g])));
const nearestLook = (p, l) => l.reduce((s, [q, price]) => (price < s ? Math.min(s, price + Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2])) : s), 45);
const orders = l => (l.length < 2 ? [l] : l.flatMap((x, i) => orders([...l.slice(0, i), ...l.slice(i + 1)]).map(p => [x, ...p])));
/** So many ways to name the six middle squares are tried. */
const NAMED = 4;
/** ... and it must need hardly any bending: with 12 or 30, two swapped stickers in extreme light became a cube more often than before (test/deep_wrong.mjs, issue 255); Boaz's photos need 0 or 1. */
const HARDLY = 5;
function underShine(faces) {
  const all = faces.map(f => f.deep.map(linear)), plain = CS.map(c => looksOf([linear(PLAIN[c])], [1, 1, 1], c !== 'W')), like = all.map(f => plain.map(l => nearestLook(labOf(f[4]), l)));
  const names = orders(CS).map(p => [p.reduce((s, c, i) => s + like[i][CS.indexOf(c)], 0), p]).sort((a, b) => a[0] - b[0]).slice(0, NAMED).flatMap(([off, p]) => [[off, p], [off, swapped(p)]]).filter(([, p], i, l) => l.findIndex(n => n[1].join('') === p.join('')) === i);      // red and orange both ways: `lighter` says which
  let best = null, least = 1e9;
  for (const [off, centre] of names) {
    const w = all[centre.indexOf('W')][4], top = Math.max(...w, .05), white = w.map(v => Math.max(.02, v / top));
    const could = CS.map(c => { const m = all[centre.indexOf(c)][4], most = Math.min(...m.map((v, k) => v / white[k])); return c === 'W' ? looksOf([m], white, false) : looksOf(LESS.map(t => m.map((v, k) => Math.max(0, v - t * most * white[k]))), white, true); });
    const look = all.map((f, i) => f.map((v, k) => { const p = labOf(v); return Object.fromEntries(CS.map((c, n) => [c, k === 4 ? (c === centre[i] ? 0 : 45) : nearestLook(p, could[n])])); }));
    if (lighter(faces, look) < 1.4) continue;
    const x = judged([[look, centre]]);
    if (clean(x) && x.strain <= HARDLY && x.cost < BAD && x.cost + off < least) { best = x; least = x.cost + off; }
  }
  return best;
}
/** 1400 readings in every light: right cubes cost up to 750 (one in 30 more), nine of ten false ones more (issue 134). */
const POOR = 750;
/** No cube fits; these photos fit least. */
function misfit(r) { const most = Math.max(...r.bent); return { error: 'misfit', strain: r.strain, photos: r.bent.map((v, i) => (v > most / 2 ? i : -1)).filter(i => i >= 0) }; }
/** The reading with shine explains much, so it must need little bending. Made-up shine: with 40 a few more cubes are read, and still no false one (test/shine.mjs, test/turned.mjs). */
const SHINY = 30;
/** ... and the squares must look like its colours: 180 to 340 in the photos of issue 134, in any light; 540 when one of the photos was no face at all. */
const BAD = 450;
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
  if (best.strain > STRAIN) return misfit(best);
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
  // Which way round is each photo? For each edge and corner between faces: how much its squares must at least be bent to be a real piece. The sum can only grow when each piece may be there once.
  const bent = (ds, homes) => Math.min(...homes.map(h => h.reduce((s, c, i) => s + ds[i][c], 0))) - ds.reduce((s, d) => s + d[first(d)], 0);
  const meet = {}, edges = SPOTS.filter(p => p.length === 2), corners = SPOTS.filter(p => p.length === 3);
  for (const [a, b] of edges) for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) meet[a[0] + i + b[0] + j] = bent([sides[a[0]][i][a], sides[b[0]][j][b]], ANYWAY[2]);
  const tops = corners.map(p => Array.from({ length: 64 }, (_, n) => bent(p.map((id, k) => sides[id[0]][(n >> (2 * k)) & 3][id]), ANYWAY[3]))), ways = [];
  // a face that looks the same when it is turned is tried only once: on a cube with a pattern the doubles pushed the reader's own cube out (issue 55)
  const looks = Object.fromEntries([...FACES].map(f => [f, sides[f].map(s => Object.keys(s).sort().map(id => first(s[id])).join(''))])), again = f => looks[f].map((l, i) => looks[f].indexOf(l) < i), double = Object.fromEntries([...FACES].map(f => [f, again(f)]));
  for (let n = 0; n < 4096; n++) {
    const w = Object.fromEntries([...FACES].map((f, i) => [f, (n >> (2 * i)) & 3])); if ([...FACES].some(f => double[f][w[f]])) continue;
    ways.push([edges.reduce((s, [a, b]) => s + meet[a[0] + w[a[0]] + b[0] + w[b[0]]], 0) + corners.reduce((s, p, i) => s + tops[i][w[p[0][0]] + 4 * w[p[1][0]] + 16 * w[p[2][0]]], 0), w]);
  }
  ways.sort((a, b) => a[0] - b[0]);
  // the nearest first, and as long as a way can still be better than the best cube so far (issue 134: a fixed number left the right cube out)
  const alone = look.reduce((s, g) => s + g.reduce((t, d) => t + d[first(d)], 0), 0); let found = [], best = 1e9, right = 1e9;
  for (const [bad, w] of ways) {
    if (alone + bad > Math.min(right + .5, best + 25) || found.length >= 400) break;
    const d = Object.assign({}, ...[...FACES].map(f => sides[f][w[f]])), { col, cost } = nearest(d), ok = legal(col).ok; found.push({ col, cost, d, ok });
    best = Math.min(best, cost); if (ok) right = Math.min(right, cost);
  }
  if (!found.length) return { cubes: [], cost: 1e9, unsure: [] };
  // a cube that can be solved wins, unless another one fits the photos much better
  const least = Math.min(...found.map(f => f.cost)), good = found.filter(f => f.ok && f.cost < least + 25), top = good.length ? good : found, low = Math.min(...top.map(f => f.cost));
  found = top.filter(f => f.cost < low + .5).sort((a, b) => a.cost - b.cost);
  // the same six faces the other ways round: every real cube that has them (counted without the light: a square that is hard to read must not hide one)
  if (good.length) {
    const letter = new Map(CELLS.map(id => [found[0].d[id], found[0].col[id]]));
    for (const [bad, w] of ways) {
      if (alone + bad > low + .5) break;
      const at = id => letter.get(sides[id[0]][w[id[0]]][id]); if (!SPOTS.every(p => pieceIn(p.map(at)))) continue;
      const col = Object.fromEntries(CELLS.map(id => [id, at(id)])); if (legal(col).ok) found.push({ col, cost: low, d: Object.assign({}, ...[...FACES].map(f => sides[f][w[f]])), ok: true });
    }
  }
  const seen = new Set(), cubes = found.filter(f => { const k = CELLS.map(id => f.col[id]).join(''); return !seen.has(k) && seen.add(k); });
  const { d, col } = cubes[0], bend = id => d[id][col[id]] - d[id][first(d[id])], total = ids => Math.round(ids.reduce((t, id) => t + bend(id), 0));
  const shown = counted(d), off = CELLS.filter(id => shown[id] !== col[id]), more = (a, b) => Math.round(CELLS.reduce((t, id) => t + d[id][a[id]] - d[id][b[id]], 0));
  return { look, shown, over: more(col, shown), doubt: more(shown, Object.fromEntries(CELLS.map(id => [id, first(d[id])]))), off, cubes: cubes.map(f => new Cube(f.col)), solvable: good.length > 0, cost: low, strain: total(CELLS), bent: centre.map(c => total(CELLS.filter(id => id[0] === FACE_OF[c]))), unsure: CELLS.filter(id => bend(id) > 0), unsures: cubes.map(f => CELLS.filter(id => f.d[id][f.col[id]] > f.d[id][first(f.d[id])])) };
}
