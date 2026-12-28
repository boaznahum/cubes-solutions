// Six read photos, in any order and any way round -> one 2x2, or a clear reason why not. No middle squares here: nothing says which face a photo shows, or in which light it was taken.
// So (1) the light: the one in which the 24 squares are six colours, four squares each; (2) the faces: every photo in every place and every way round, and the corners decide.
// A photo is what net.js reads: {squares: [[red, green, blue], ...]}, row by row.
import { assign } from '../../shared/assign.js';
import { far, labOf, linear, under } from '../../shared/light.js';
import { CELLS, Cube } from './cube.js';
import { HOMES, SPOTS } from './legal.js';

const PLAIN = { Y: [236, 222, 50], W: [226, 224, 222], B: [40, 100, 205], G: [50, 165, 80], R: [195, 40, 52], O: [244, 125, 38] }, CS = Object.keys(PLAIN), LIN = CS.map(c => linear(PLAIN[c])), NOMINAL = LIN.map(labOf);
const FACES = [...'FURLDB'], RING = ['11', '12', '22', '21'], TURNS = [0, 1, 2, 3];      // the squares of a face clockwise; in a photo they are numbers 0, 1, 3, 2
const PLACE = [0, 1, 3, 2], homes = HOMES.map(h => h.map(c => CS.indexOf(c)));
/** Photos bent further than CAP are no reading at all: true ones bend 11 or less, but for a few, and photos of two cubes 24 or more (test/photos.py, made-up photos; real ones may move this). SAME: two cubes that fit the photos as well as each other. NEAR: so far away another reading of a square is still a doubt. */
export const CAP = 20, SAME = 1e-6, NEAR = 12;

// ---- 1. the light and the colours
/** Six colours, four squares each: the cheapest way. d[square][colour] -> {colour of each square, cost} */
function fours(d) { const by = assign(d.map(r => r.flatMap(v => [v, v, v, v]))).map(c => c >> 2); return { by, cost: by.reduce((s, c, i) => s + d[i][c], 0) }; }
/** The light in which these squares have these colours, near the light `all`. */
const lightOf = (sq, by, all, hold) => [0, 1, 2].map(k => { let a = hold * all[k], b = hold; sq.forEach((c, i) => { const p = LIN[by[i]][k]; if (c[k] > FULL && p * all[k] > FULL) return; a += c[k] * p; b += p * p; }); return b ? Math.max(.01, a / b) : all[k]; });
/** Too much light: a photo has nothing brighter than FULL. So each colour as it looks then, in the same plain light as the squares. */
const FULL = .97, looks = g => LIN.map(p => labOf(p.map((v, k) => Math.min(v, 1 / g[k]))));
const tint = g => Math.abs(Math.log(g[0] / g[1])) + Math.abs(Math.log(g[2] / g[1]));
/** The likely readings of the six photos, the best first: {d[square][colour]: how far, by: the colour of each square by itself, cost}. Square = photo * 4 + its number in the photo. */
export function readings(faces, most = 4) {
  const sq = faces.flatMap(f => f.squares.map(q => linear(q).map(v => Math.max(v, .003)))), lab = g => sq.map(c => labOf(under(c, g))), dist = (l, to) => l.map(v => to.map(c => far(v, c))), got = new Map(), burnt = sq.filter(c => Math.max(...c) > FULL).length > 3;
  for (let r = -.45; r < .7; r += .225) for (let b = -1.2; b < .6; b += .3) {
    // how strong this light is: the four squares that are brightest in their weakest colour are the white ones
    const t = [Math.exp(r), 1, Math.exp(b)], white = sq.map(c => Math.min(...under(c, t))).sort((x, y) => y - x)[2] / Math.min(...LIN[CS.indexOf('W')]);
    for (const more of burnt ? [1, 1.5, 2.2] : [1]) {
      let g = t.map(v => Math.max(.01, v * white * more)), now;
      for (let n = 0; n < 3; n++) { now = fours(dist(lab(g), looks(g))); g = lightOf(sq, now.by, g, 0); }
      const k = now.by.join(''), cost = now.cost + 10 * tint(g); if (!got.has(k) || got.get(k).cost > cost) got.set(k, { by: now.by, g, cost });
    }
  }
  // each photo in its own light, not far from that of all; and the colours of this very cube, not far from the plain ones
  return [...got.values()].sort((a, b) => a.cost - b.cost).slice(0, most).map(({ by, g }) => {
    let d, now = { by }, own = faces.map(() => g);
    for (let n = 0; n < 5; n++) {
      own = faces.map((_, i) => lightOf(sq.slice(i * 4, i * 4 + 4), now.by.slice(i * 4, i * 4 + 4), g, .6)); const l = sq.map((c, i) => labOf(under(c, own[i >> 2])));
      const plain = own.map(looks), off = NOMINAL.map(() => [0, 0, 0]); l.forEach((x, i) => x.forEach((v, j) => { off[now.by[i]][j] += (v - plain[i >> 2][now.by[i]][j]) / 7; }));      // the sum of four squares, held by three plain ones
      d = l.map((x, i) => plain[i >> 2].map((c, k) => far(x, c.map((v, j) => v + off[k][j])))); now = fours(d);
    }
    return { d, own, g, by: now.by, cost: now.cost + 10 * tint(g) + 6 * own.reduce((s, o) => s + tint(o.map((v, k) => v / g[k])), 0) / 6 };
  });
}

/** A lamp that shines on some stickers (#134): each square may be a colour darker or brighter, with white light on top; the more of it, the dearer. In the light g of all photos, or in each photo's own. */
const DARKER = [], SHINE = []; for (let a = -.9; a < .91; a += .3) DARKER.push(a); for (let s = 0; s < 1.01; s += .08) SHINE.push(s);
export function shining(faces, { g, own }, each) {
  const lamps = faces.map((_, i) => (each ? own[i] : g)), looks = lamps.map(l => LIN.map((p, c) => DARKER.flatMap(a => (CS[c] === 'W' ? [0] : SHINE).map(s => [labOf(p.map((v, k) => Math.min(1 / l[k], v * Math.exp(a) + s))), 4 * Math.abs(a) + 14 * s]))));
  const d = faces.flatMap((f, i) => f.squares.map(q => { const v = labOf(under(linear(q), lamps[i])); return looks[i].map(l => l.reduce((m, [x, price]) => Math.min(m, price + far(v, x)), 45)); })), now = fours(d); return { d, by: now.by, cost: now.cost + 10 * tint(g) };
}

// ---- 2. the faces
/** The same for one cube, however it is held. */
const HOLDS = ['', 'x', 'x2', "x'", 'z', "z'"].flatMap(a => ['', ' y', ' y2', " y'"].map(b => (a + b).trim())), NAMED = HOLDS.map(m => { const c = new Cube(Object.fromEntries(CELLS.map(id => [id, id]))).turn(m).colours; return CELLS.map(id => c[id]); });
export const oneName = colours => NAMED.map(ids => ids.map(id => colours[id]).join('')).sort()[0];
const order = SPOTS.map(s => s.map(id => [FACES.indexOf(id[0]), RING.indexOf(id.slice(1))])), READY = FACES.map((_, n) => order.filter(s => Math.max(...s.map(x => x[0])) === n));
/** d as in readings(). Every photo in every place, the first one stays in front as it was taken. {cubes, cost, bend: how much further than each square by itself, solvable, read: the colour of each square, gap: how much worse the next other reading is}; null: nothing within CAP.
 *  cubes: more than one when they fit the photos equally well. solvable: false when all eight corners are there but one is twisted. */
export function together(d, cap = CAP) {
  const D = d.flat(), own = d.map(r => Math.min(...r)), piece = (a, h, t) => D[a[0] * 6 + h[t]] + D[a[1] * 6 + h[(t + 1) % 3]] + D[a[2] * 6 + h[(t + 2) % 3]], base = own.reduce((a, b) => a + b, 0);
  const least = new Float64Array(13824).fill(-1), cheap = a => { const k = (a[0] * 24 + a[1]) * 24 + a[2]; if (least[k] < 0) { let m = 1e9; for (const h of homes) for (let t = 0; t < 3; t++) m = Math.min(m, piece(a, h, t)); least[k] = m - own[a[0]] - own[a[1]] - own[a[2]]; } return least[k]; };
  const put = [], used = [], tries = [], look = ([f, k]) => put[f][0] * 4 + PLACE[(k + put[f][1]) % 4];
  const go = (n, bend) => {
    if (n === 6) { tries.push([bend, order.map(s => s.map(look))]); return; }
    for (let p = n ? 1 : 0; p < (n ? 6 : 1); p++) if (!used[p]) { used[p] = true; for (const w of n ? TURNS : [0]) { put[n] = [p, w]; let b = bend; for (const s of READY[n]) b += cheap(s.map(look)); if (b <= cap) go(n + 1, b); } used[p] = false; }
  };
  go(0, 0); tries.sort((a, b) => a[0] - b[0]);
  // which corner is where: each of the eight once, and the twists add up (sum 0), or not
  const best = [cap, cap, cap], found = [];
  for (const [low, at] of tries) {
    if (low > Math.min(...best) + NEAR) break;
    let now = new Map([[0, [0, []]]]);
    for (const a of at) { const next = new Map(); for (const [k, [c, by]] of now) homes.forEach((h, n) => { if (k >> 2 & 1 << n) return; for (let t = 0; t < 3; t++) { const cost = c + piece(a, h, t) - own[a[0]] - own[a[1]] - own[a[2]], to = (k >> 2 | 1 << n) << 2 | ((k & 3) + t) % 3, was = next.get(to); if (cost <= cap && (!was || was[0] > cost)) next.set(to, [cost, [...by, [n, t]]]); } }); now = next; }
    for (const [k, [cost, by]] of now) { const s = k & 3 ? 1 : 0; if (cost <= best[s] + NEAR) { best[s] = Math.min(best[s], cost); const read = Array(24), colours = {}; at.forEach((a, i) => a.forEach((q, j) => { const c = homes[by[i][0]][(by[i][1] + j) % 3]; read[q] = c; colours[SPOTS[i][j]] = CS[c]; })); found.push({ s, cost, read: read.join(''), colours }); } }
  }
  // a cube that can be solved, if there is one that fits about as well
  const s = found.some(f => !f.s) && best[0] <= best[1] + NEAR * 2 ? 0 : 1, all = found.filter(f => f.s === s && f.cost <= best[s] + NEAR).sort((a, b) => a.cost - b.cost); if (!all.length) return null;
  const same = all.filter(f => f.read === all[0].read && f.cost < all[0].cost + SAME), other = all.find(f => f.read !== all[0].read);
  return { cubes: [...new Map(same.map(f => [oneName(f.colours), new Cube(f.colours)])).values()], cost: base + all[0].cost, bend: all[0].cost, solvable: !s, read: [...all[0].read].map(Number), gap: other ? other.cost - all[0].cost : NEAR };
}

// ---- all of it
/** Two photos of one face: nearer than this at the best way round, for one square on average. One light may be stronger than the other, and warmer by LAMPS: red never becomes orange by it. */
/** With shine much can be explained, so it must need little bending. */
const LAMP = 6;
const TWICE = 6, BENT = 12, LAMPS = .3, mid = l => l.slice().sort((x, y) => x - y).slice(1, 3).reduce((a, b) => a + b, 0) / 2;
function nearness(a, b) {
  const [A, B] = [a, b].map(f => PLACE.map(i => linear(f.squares[i]).map(v => Math.max(v, .004))));
  return Math.min(...TURNS.map(w => { const pairs = TURNS.map(k => [A[k], B[(k + w) % 4]]), log = [0, 1, 2].map(k => mid(pairs.map(([x, y]) => Math.log(x[k] / y[k])))), all = (log[0] + log[1] + log[2]) / 3, g = log.map(v => Math.exp(all + Math.max(-LAMPS, Math.min(LAMPS, v - all)))); return pairs.reduce((s, [x, y]) => s + far(labOf(x), labOf(y.map((v, k) => v * g[k]))), 0) / 4; }));
}
/** Which photo says how to hold the cube, when more than one cube fits (they all have the same six faces): the first whose face looks different at every turn and is there once. clear: 'yes'; 'half': it looks the same after half a turn; 'no': after any turn, or the face is there twice. */
export function holding(read) {
  const face = p => TURNS.map(k => read[p * 4 + PLACE[k]]), like = (a, b, w) => TURNS.every(k => a[k] === b[(k + w) % 4]), clear = FACES.map((_, p) => {
    const a = face(p); if (FACES.some((__, q) => q !== p && TURNS.some(w => like(a, face(q), w))) || like(a, a, 1)) return 'no'; return like(a, a, 2) ? 'half' : 'yes'; });
  for (const c of ['yes', 'half', 'no']) if (clear.includes(c)) return { photo: clear.indexOf(c), clear: c };
}
/** The cube held with the face of this photo in front, as it was taken. */
export const inFront = (c, read, p) => HOLDS.map(m => c.copy().turn(m)).find(t => RING.every((k, i) => t.colours['F' + k] === CS[read[p * 4 + PLACE[i]]]));
/** faces: six of readFace(). {cubes, front: the photo whose face is in front, see holding(), unsures: for each cube its squares that were hard to read, moved, solvable, cost, bend};
 *  or {error: 'twice', photos: these two show one face}, 'moved': the colours are plain, and yet no cube is like that, 'fit': the photos that are the least clear. */
export function assemble(faces) {
  const all = readings(faces, 12), look = (l, cap) => l.map(r => { const t = together(r.d, cap); return t && { ...t, d: r.d, worth: r.cost + 3 * t.bend + (t.solvable ? 0 : 25) }; }).filter(Boolean).sort((a, b) => a.worth - b.worth);
  let found = look(all.slice(0, 4)), shine = false; if (!found.length) { shine = true; found = look([true, false].flatMap(each => all.map(r => shining(faces, r, each))), LAMP).filter(f => f.solvable); }
  // a cube may truly have two faces that look alike: only when the colours must be bent for it, or no cube fits, is it one face twice
  if (!found.length || shine || found[0].bend > BENT) { const pairs = faces.flatMap((_, i) => faces.slice(0, i).map((__, j) => [nearness(faces[j], faces[i]), j, i])).sort((a, b) => a[0] - b[0]); if (pairs[0][0] < TWICE) return { error: 'twice', photos: pairs[0].slice(1), cost: all[0].cost }; }
  if (!found.length) {
    const { d, cost } = all[0], bad = faces.map((_, i) => Math.max(...d.slice(i * 4, i * 4 + 4).map(r => Math.min(...r)))), most = Math.max(...bad); return most < 14 ? { error: 'moved', photos: [], cost } : { error: 'fit', photos: bad.map((v, i) => (v > most * .7 ? i : -1)).filter(i => i >= 0), cost };
  }
  const f = found[0], hard = f.d.map((r, i) => { const mine = r[f.read[i]]; return mine > 24 || r.some((v, c) => c !== f.read[i] && v < mine + 6); });
  const front = f.cubes.length > 1 ? holding(f.read) : { photo: 0, clear: 'yes' }; if (front.photo) f.cubes = f.cubes.map(c => inFront(c, f.read, front.photo));
  // where each square of the cube is in the photos: by its reading, face by face
  const unsures = f.cubes.map(c => CELLS.filter(id => { const face = FACES.map(g => RING.map(k => CS.indexOf(c.colours[g + k]))), g = FACES.indexOf(id[0]), k = RING.indexOf(id.slice(1)); return faces.some((_, p) => TURNS.some(w => TURNS.every(n => f.read[p * 4 + PLACE[(n + w) % 4]] === face[g][n]) && hard[p * 4 + PLACE[(k + w) % 4]])); }));
  return { cubes: f.cubes, front, unsures, unsure: unsures[0], moved: [], shine, solvable: f.solvable, cost: f.cost, bend: f.bend, gap: f.gap, read: f.read.map(c => CS[c]).join('') };
}
/** The same without photos: six sides of four colours that are known, row by row, in any order and any way round (entered by hand, #203). {cubes, front, read}, as assemble(); twisted: every piece is there, but one corner is twisted, so no turns can solve it. */
export function exactly(sides) {
  const r = together(sides.flatMap(f => f.map(k => CS.map(c => (c === k ? 0 : 100)))), 1); if (!r) return { cubes: [], twisted: false }; if (!r.solvable) return { cubes: [], twisted: true };
  const front = r.cubes.length > 1 ? holding(r.read) : { photo: 0, clear: 'yes' }; return { cubes: r.cubes.map(c => inFront(c, r.read, front.photo)), front, read: r.read, twisted: false };
}
/** What each photo shows by itself, row by row: for the tests. */
export const seen = faces => { const { by } = readings(faces, 1)[0]; return faces.map((_, i) => by.slice(i * 4, i * 4 + 4).map(c => CS[c]).join('')); };
