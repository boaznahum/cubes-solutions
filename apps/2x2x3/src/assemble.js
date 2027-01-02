// Six read photos, in any order and any way round -> one 2x2x3, or a clear reason why not. Two of them show a small face, two by two, four a side, two by three: nothing says which side a photo shows, which end of it is up, or in which light it was taken.
// So (1) the light: the one in which the 8 squares of the small faces are white and yellow, four each, and the 24 of the sides four colours, six each; (2) the faces: every photo in every place and every way round, and the pieces decide.
// A photo is {cols: 2 or 3, squares: [[red, green, blue], ...], glare: [0 to 1, ...]}, row by row: 4 squares, or 6, upright (2 in a row) or lying (3 in a row). glare: see readFace() in photos.js; without it there is none.
import { assign } from '../../shared/assign.js';
import { far, labOf, linear, under } from '../../shared/light.js';
import { CELLS, Cube } from './cube.js';
import { HOMES, PAIRS, RING, SPOTS } from './legal.js';

const PLAIN = { Y: [236, 222, 50], W: [226, 224, 222], B: [40, 100, 205], G: [50, 165, 80], R: [195, 40, 52], O: [244, 125, 38] }, CS = Object.keys(PLAIN), LIN = CS.map(c => linear(PLAIN[c])), NOMINAL = LIN.map(labOf);
const SIDES = [...'FRBL'], AROUND = ['11', '12', '22', '21'], TURNS = [0, 1, 2, 3];      // the squares of a small face clockwise; in a photo they are numbers 0, 1, 3, 2
const PLACE = [0, 1, 3, 2], homes = HOMES.map(h => h.map(c => CS.indexOf(c))), pairs = PAIRS.map(h => h.map(c => CS.indexOf(c)));
export const isSmall = f => f.squares.length === 4;
/** The squares of a side from top to bottom, as the side stands; a lying photo is turned clockwise for it. Numbers in the photo. */
export const upright = f => (isSmall(f) ? [0, 1, 2, 3] : f.cols === 3 ? [3, 0, 4, 1, 5, 2] : [0, 1, 2, 3, 4, 5]);
/** How bright red, green and blue can be at most in this photo: 1, or less when it was taken with too much light and made darker or another colour later. Then two or more squares stop at exactly the same value, the highest of all. */
const ceiling = f => [0, 1, 2].map(k => { const l = f.squares.map(q => q[k]), m = Math.max(...l); return l.filter(v => v > m - .5).length > 1 && m < 250 ? linear([m, m, m])[0] : 1; });
/** The six photos as one row of squares, each side upright: {sq: the colours, small: is it of a small face?, photo, from: where each photo begins, n: how many squares it has} */
function row(faces) { const sq = [], small = [], photo = [], from = [], glare = [], top = [], tops = faces.map(ceiling); faces.forEach((f, p) => { from.push(sq.length); for (const i of upright(f)) { sq.push(f.squares[i]); glare.push(f.glare?.[i] || 0); small.push(isSmall(f)); photo.push(p); top.push(tops[p]); } }); return { sq, glare, top, small, photo, from, n: faces.map(f => f.squares.length) }; }
/** Photos bent further than CAP are no reading at all: true ones bend 11 or less, but for a few, and photos of two cubes 24 or more (test/photos.py, made-up photos; real ones may move this). SAME: two cubes that fit the photos as well as each other. NEAR: so far away another reading of a square is still a doubt. */
export const CAP = 20, SAME = 1e-6, NEAR = 12;

// ---- 1. the light and the colours
const FITS = small => CS.map(c => small === 'YW'.includes(c)), NEVER = 90;
/** White and yellow four times on the small faces, the others six times on the sides: the cheapest way. d[square][colour] -> {by: the colour of each square, cost} */
function shared(d, small) {
  const by = Array(d.length); for (const kind of [true, false]) { const at = d.map((_, i) => i).filter(i => small[i] === kind), cols = CS.map((_, c) => c).filter(c => FITS(kind)[c]), each = at.length / cols.length; assign(at.map(i => cols.flatMap(c => Array(each).fill(d[i][c])))).forEach((c, k) => { by[at[k]] = cols[Math.floor(c / each)]; }); }
  return { by, cost: by.reduce((s, c, i) => s + d[i][c], 0) };
}
/** The light in which these squares have these colours, near the light `all`; white: how much white light is on each. hold: how near, in its colour; how strong it is, is free: a photo may be much darker than the others. */
const lightOf = (sq, by, all, hold, white, top) => {
  const sure = (c, i, k, g) => c[k] <= FULL * top[i][k] || (LIN[by[i]][k] + white[i]) * g[k] <= FULL * top[i][k]; let near = all;
  if (hold) for (let n = 0; n < 3; n++) { let a = .05, b = .05; sq.forEach((c, i) => near.forEach((v, k) => { if (!sure(c, i, k, near)) return; const t = (LIN[by[i]][k] + white[i]) * all[k]; a += c[k] * t; b += t * t; })); near = all.map(v => v * a / b); }
  return [0, 1, 2].map(k => { let a = hold * near[k], b = hold; sq.forEach((c, i) => { if (!sure(c, i, k, near)) return; const p = LIN[by[i]][k] + white[i]; a += c[k] * p; b += p * p; }); return b ? Math.max(.01, a / b) : all[k]; });
};
/** Too much light: a photo has nothing brighter than FULL. So each colour as it looks then, in the same plain light as the squares. */
const FULL = .97, looked = (p, g, white, top) => labOf(p.map((v, k) => Math.min(v + white, top[k] / g[k])));
const tint = g => Math.abs(Math.log(g[0] / g[1])) + Math.abs(Math.log(g[2] / g[1]));
/** White light on a square (#311). A lamp that is mirrored in a sticker lies on a part of it, so its colour was taken beside that spot, but some of the white light is there too: up to SPOT of what the spot has more (glare) each part costs CHEAP, and above it DEAR. A pale photo has a VEIL over all its squares. All in parts of the white of this light. */
const SPOT = .9, CHEAP = 8, DEAR = 25, PARTS = [0, .03, .07, .12, .2, .3, .45, .6], VEILS = [0, .02, .04, .07, .11], VEIL = 60;
/** A square that is burnt to pure white, red, green and blue all at the end, has lost its colour: it is no witness against any (#311). So no colour is more than BURNT further than the nearest one; the pieces and the other squares say which it is. */
const BURNT = 3, lost = c => c.every(v => v > FULL), blind = (c, l) => { if (!lost(c)) return l; const low = Math.min(...l.map(x => x[0])); return l.map(([f, n]) => [f < NEVER ? Math.min(f, low + BURNT) : f, n]); };
/** How far the square c is from each colour in the light g: [[how far, how much white light is on it], ...]. off: how much the colours of this cube are other than the plain ones; veil: the white light on all the photo. */
const reach = (c, glare, top, g, fits, off, veil = 0) => { const x = labOf(under(c, g)), most = SPOT * glare / g[1]; return blind(c, LIN.map((p, k) => { if (!fits[k]) return [NEVER, 0]; let best = [Infinity, 0]; for (const n of PARTS) { const price = CHEAP * Math.min(n, most) + DEAR * Math.max(0, n - most); if (price >= best[0]) break; const t = looked(p, g, n + veil, top), f = far(x, off ? t.map((v, j) => v + off[k][j]) : t) + price; if (f < best[0]) best = [f, n + veil]; } return best; })); };
/** The likely readings of the six photos, the best first: {d[square][colour]: how far, by: the colour of each square by itself, cost}. The squares as in row(). */
export function readings(faces, most = 4) {
  const { sq: raw, glare, top, small, photo, from, n: size } = row(faces), sq = raw.map(q => linear(q).map(v => Math.max(v, .003))), fits = small.map(FITS), got = new Map(), burnt = sq.filter((c, i) => c.some((v, k) => v > FULL * top[i][k])).length > 3;
  for (let r = -.45; r < .7; r += .225) for (let b = -1.2; b < .6; b += .3) {
    // how strong this light is: the four squares of the small faces that are brightest in their weakest colour are the white ones
    const t = [Math.exp(r), 1, Math.exp(b)], white = sq.filter((_, i) => small[i]).map(c => Math.min(...under(c, t))).sort((x, y) => y - x)[2] / Math.min(...LIN[CS.indexOf('W')]);
    for (const more of burnt ? [1, 1.5, 2.2] : [1]) {
      let g = t.map(v => Math.max(.01, v * white * more)), now;
      for (let n = 0; n < 3; n++) { const l = sq.map((c, i) => reach(c, glare[i], top[i], g, fits[i])); now = shared(l.map(x => x.map(y => y[0])), small); g = lightOf(sq, now.by, g, 0, l.map((x, i) => x[now.by[i]][1]), top); }
      const k = now.by.join(''), cost = now.cost + 10 * tint(g); if (!got.has(k) || got.get(k).cost > cost) got.set(k, { by: now.by, g, cost });
    }
  }
  return [...got.values()].sort((a, b) => a.cost - b.cost).slice(0, most).map(({ by, g }) => inOwn(faces, by, g)).sort((a, b) => a.cost - b.cost);      // in their own light the order may be another one (#311)
}
/** Each photo in its own light, not far from that of all, g; and the colours of this very cube, not far from the plain ones. by: the colours to begin with. */
function inOwn(faces, by, g) {
  const { sq: raw, glare, top, small, photo, from, n: size } = row(faces), sq = raw.map(q => linear(q).map(v => Math.max(v, .003))), fits = small.map(FITS);
  let d, now = { by }, own = faces.map(() => g), veil = faces.map(() => 0), white = sq.map((c, i) => reach(c, glare[i], top[i], g, fits[i])[by[i]][1]);
  for (let n = 0; n < 5; n++) {
    own = faces.map((_, i) => {
      const mine = l => l.slice(from[i], from[i] + size[i]), [q, by, gl, w, t] = [sq, now.by, glare, white, top].map(mine); let best;
      for (const v of VEILS) { const o = lightOf(q, by, g, .6, w.map(x => Math.max(0, x - veil[i]) + v), t), cost = q.reduce((s, c, k) => s + reach(c, gl[k], t[k], o, FITS(isSmall(faces[i])), null, v)[by[k]][0], VEIL * v); if (!best || cost < best.cost) best = { cost, o, v }; }
      veil[i] = best.v; return best.o;
    });
    const off = NOMINAL.map(() => [0, 0, 0]); sq.forEach((c, i) => { const g = own[photo[i]], x = labOf(under(c, g)), t = looked(LIN[now.by[i]], g, white[i], top[i]); x.forEach((v, j) => { off[now.by[i]][j] += (v - t[j]) / ((small[i] ? 4 : 6) + 3); }); });      // the sum of its squares, held by three plain ones
    const all = sq.map((c, i) => reach(c, glare[i], top[i], own[photo[i]], fits[i], off, veil[photo[i]])); d = all.map(x => x.map(y => y[0])); now = shared(d, small); white = all.map((x, i) => x[now.by[i]][1]);
  }
  return { d, own, g, white, by: now.by, cost: now.cost + 10 * tint(g) + 6 * own.reduce((s, o) => s + tint(o.map((v, k) => v / g[k])), 0) / 6 };
}

/** A lamp that shines on some stickers (#134): each square may be a colour darker or brighter, with white light on top; the more of it, the dearer. In the light g of all photos, or in each photo's own. */
const DARKER = [], SHINE = []; for (let a = -.9; a < .91; a += .3) DARKER.push(a); for (let s = 0; s < 1.01; s += .08) SHINE.push(s);
export function shining(faces, { g, own }, each) {
  const lamps = faces.map((_, i) => (each ? own[i] : g)), looks = lamps.map(l => LIN.map((p, c) => DARKER.flatMap(a => (CS[c] === 'W' ? [0] : SHINE).map(s => [labOf(p.map((v, k) => Math.min(1 / l[k], v * Math.exp(a) + s))), 4 * Math.abs(a) + 14 * s]))));
  const { sq, small, photo } = row(faces), d = sq.map((q, i) => { const v = labOf(under(linear(q), lamps[photo[i]])); return looks[photo[i]].map((l, k) => (FITS(small[i])[k] ? l.reduce((m, [x, price]) => Math.min(m, price + far(v, x)), 45) : NEVER)); }), now = shared(d, small); return { d, by: now.by, cost: now.cost + 10 * tint(g) };
}

// ---- 2. the faces
/** The same for one cube, however it is held: eight ways, it stands on one of its two small faces. */
const HOLDS = ['', 'z2'].flatMap(a => ['', ' y', ' y2', " y'"].map(b => (a + b).trim())), NAMED = HOLDS.map(m => { const c = new Cube(Object.fromEntries(CELLS.map(id => [id, id]))).turn(m).colours; return CELLS.map(id => c[id]); });
export const oneName = colours => NAMED.map(ids => ids.map(id => colours[id]).join('')).sort()[0];
const spot = id => ('UD'.includes(id[0]) ? [id[0], AROUND.indexOf(id.slice(1))] : [id[0], (+id[1] - 1) * 2 + +id[2] - 1]), corners = SPOTS.map(s => s.map(spot)), middles = RING.map(s => s.map(spot));
const ORDERS = (() => { const all = l => (l.length < 2 ? [l] : l.flatMap((x, i) => all([...l.slice(0, i), ...l.slice(i + 1)]).map(r => [x, ...r]))); return { 2: all([0, 1]), 3: all([0, 1, 2]), 4: all([0, 1, 2, 3]) }; })();
/** d as in readings(), small: for each photo, does it show a small face? Every photo in every place; the first side stays in front as it was taken. {cubes, cost, bend: how much further than each square by itself, solvable, read: the colour of each square, gap: how much worse the next other cube is; the same cube read in another way is no rival, for example when a square is burnt to white, and white or yellow (#311)}; null: nothing within CAP.
 *  cubes: more than one when they fit the photos equally well. solvable: false when all pieces are there but a middle piece is the wrong way round. */
export function together(d, small, cap = CAP) {
  const from = []; small.reduce((n, s) => (from.push(n), n + (s ? 4 : 6)), 0);
  const own = d.map(r => Math.min(...r)), base = own.reduce((a, b) => a + b, 0), sides = small.flatMap((s, p) => (s ? [] : [p])), ends = small.flatMap((s, p) => (s ? [p] : [])), put = {}, look = ([f, k]) => { const [p, w] = put[f]; return from[p] + (f === 'U' || f === 'D' ? PLACE[(k + w) % 4] : w ? 5 - k : k); };
  const cost = (at, h) => at.reduce((s, q, i) => s + d[q][h[i]] - own[q], 0), two = (at, h, back) => cost(at, back ? [h[1], h[0]] : h), memo = new Map(), cheap = at => { const k = at.join(); if (!memo.has(k)) memo.set(k, Math.min(...homes.map(h => cost(at, h)))); return memo.get(k); };
  const tries = [];
  for (const o of ORDERS[3]) for (let w = 0; w < 8; w++) {
    put.F = [sides[0], 0]; o.forEach((n, i) => { put[SIDES[i + 1]] = [sides[n + 1], w >> i & 1]; });
    const mid = middles.map(s => s.map(look)), low = mid.reduce((s, at) => s + Math.min(...pairs.flatMap(h => [two(at, h, 0), two(at, h, 1)])), 0); if (low > cap) continue;
    for (const [a, b] of ORDERS[2]) for (const wa of TURNS) for (const wb of TURNS) { put.U = [ends[a], wa]; put.D = [ends[b], wb]; const at = corners.map(s => s.map(look)); let bend = low; for (const c of at) { bend += cheap(c); if (bend > cap) break; } if (bend <= cap) tries.push([bend, at, mid]); }
  }
  tries.sort((a, b) => a[0] - b[0]);
  const best = [cap, cap], found = [];
  for (const [low, at, mid] of tries) {
    if (low > Math.min(...best) + NEAR) break;
    // which corner is where: each of the eight once. The two best ways: the second one may be another cube that is nearly as likely (#311)
    let now = new Map([[0, [[0, []]]]]);
    for (const a of at) { const next = new Map(), c = homes.map(h => cost(a, h)); for (const [k, l] of now) homes.forEach((_, n) => { if (k & 1 << n) return; const to = k | 1 << n; for (const [sum, by] of l) { const all = sum + c[n], was = next.get(to) || []; if (all <= cap && !(was[1]?.[0] <= all)) next.set(to, [...was, [all, [...by, n]]].sort((x, y) => x[0] - y[0]).slice(0, 2)); } }); now = next; }
    const tops = now.get(255); if (!tops) continue;
    // the middle pieces: each of the four once; all look the same way round (legal.js), or the cube can't be solved. Here too the two best ways
    const fit = {}; for (const o of ORDERS[4]) for (let w = 0; w < 16; w++) { const way = o.map((h, k) => (h + k + (w >> k & 1)) % 2), s = way.every(v => v === way[0]) ? 'ok' + way[0] : 'odd', c = tops[0][0] + o.reduce((t, h, k) => t + two(mid[k], pairs[h], w >> k & 1), 0), was = fit[s] || []; if (c <= cap && !(was[1]?.[0] <= c)) fit[s] = [...was, [c, o, w]].sort((x, y) => x[0] - y[0]).slice(0, 2); }
    for (const [kind, top, [sum, o, w]] of Object.entries(fit).flatMap(([kind, l]) => [...l.map(m => [kind, tops[0], m]), ...tops.slice(1).map(t => [kind, t, [l[0][0] + t[0] - tops[0][0], ...l[0].slice(1)]])])) {
      const s = kind === 'odd' ? 1 : 0; if (sum > cap || sum > best[s] + NEAR) continue; best[s] = Math.min(best[s], sum); const read = Array(d.length), colours = {}, where = {}, set = (q, id, c) => { read[q] = c; colours[id] = CS[c]; where[id] = q; };
      at.forEach((a, i) => a.forEach((q, j) => set(q, SPOTS[i][j], homes[top[1][i]][j]))); mid.forEach((a, k) => a.forEach((q, j) => set(q, RING[k][j], pairs[o[k]][w >> k & 1 ? 1 - j : j]))); found.push({ s, cost: sum, read: read.join(''), colours, where });
    }
  }
  // a cube that can be solved, if there is one that fits about as well
  const s = found.some(f => !f.s) && best[0] <= best[1] + NEAR * 2 ? 0 : 1, all = found.filter(f => f.s === s && f.cost <= best[s] + NEAR).sort((a, b) => a.cost - b.cost); if (!all.length) return null;
  const same = all.filter(f => f.read === all[0].read && f.cost < all[0].cost + SAME), one = [...new Map(same.map(f => [oneName(f.colours), f])).values()], mine = new Set(one.map(f => oneName(f.colours))), other = all.find(f => f.read !== all[0].read && !mine.has(oneName(f.colours)));
  return { cubes: one.map(f => new Cube(f.colours)), where: one.map(f => new Cube(f.where)), cost: base + all[0].cost, bend: all[0].cost, solvable: !s, read: [...all[0].read].map(Number), gap: other ? other.cost - all[0].cost : NEAR };
}

// ---- all of it
/** So far the photos may be bent before the light is looked for again with what the pieces say. RIVAL: another cube that is so little worse is as likely: then the page asks for new photos (#311). Of 459 sets, with other numbers above too, the true cube was 22 or more ahead, a wrong one 14 at most. */
const AGAIN = 40, RIVAL = 20;
/** Two photos of one face: nearer than this at the best way round, for one square on average. One light may be stronger than the other, and warmer by LAMPS: red never becomes orange by it. The two small faces often look alike on a good cube, so two sides that are as near go before them. */
const TWICE = 6, BENT = 12, LAMPS = .3, mid = l => { const s = l.slice().sort((x, y) => x - y).slice(1, -1); return s.reduce((a, b) => a + b, 0) / s.length; };
/** A cube that is not to be trusted: the light is hard (the colours are far from any light, all squares together by more than HARD), and the photos fit no cube unless they are bent by more than UNSURE. Then another cube may be the true one: the page asks for new photos (#304). HARD was 300 until the white light of a lamp counted (#311); the same squares cost less than half since then. Measured on made-up cubes, test/photos.py, and with a strange photo in every set, tools/2x2x3/photo_mixed.mjs. */
const HARD = 110, UNSURE = 8;
/** With shine much can be explained, so it must need little bending. */
const LAMP = 6;
/** Every way round that a photo can be: which of its squares (as in row()) comes where. */
const ROUND = small => (small ? TURNS.map(w => TURNS.map(k => [PLACE[k], PLACE[(k + w) % 4]])) : [0, 1].map(w => [0, 1, 2, 3, 4, 5].map(k => [k, w ? 5 - k : k])));
function nearness(a, b) {
  if (isSmall(a) !== isSmall(b)) return 99; const [A, B] = [a, b].map(f => upright(f).map(i => linear(f.squares[i]).map(v => Math.max(v, .004))));
  return Math.min(...ROUND(isSmall(a)).map(w => { const two = w.map(([i, j]) => [A[i], B[j]]), log = [0, 1, 2].map(k => mid(two.map(([x, y]) => Math.log(x[k] / y[k])))), all = (log[0] + log[1] + log[2]) / 3, g = log.map(v => Math.exp(all + Math.max(-LAMPS, Math.min(LAMPS, v - all)))); return two.reduce((s, [x, y]) => s + far(labOf(x), labOf(y.map((v, k) => v * g[k]))), 0) / two.length; }));
}
const sliced = (read, small) => { let n = 0; return small.map(s => read.slice(n, n += s ? 4 : 6)); };
/** Which photo says how to hold the cube, when more than one cube fits (they all have the same six faces): a side that looks different when it is turned over and is there once. clear: 'yes'; 'half': it looks the same after half a turn, 'no': this side is there twice. */
export function holding(read, small) {
  const all = sliced(read, small), sides = small.flatMap((s, p) => (s ? [] : [p])), over = l => [...l].reverse(), like = (a, b) => a.join() === b.join(), clear = sides.map(p => (sides.some(q => q !== p && (like(all[p], all[q]) || like(all[p], over(all[q])))) ? 'no' : like(all[p], over(all[p])) ? 'half' : 'yes'));
  for (const c of ['yes', 'half', 'no']) if (clear.includes(c)) return { photo: sides[clear.indexOf(c)], clear: c };
}
/** How to turn the cube so that the face of this photo is in front, upright; a small face: on top, as it was taken. */
function held(c, read, small, p) { const l = sliced(read, small)[p], ids = small[p] ? ['U11', 'U12', 'U21', 'U22'] : ['F11', 'F12', 'F21', 'F22', 'F31', 'F32']; return HOLDS.find(m => { const t = c.copy().turn(m); return ids.every((id, i) => t.colours[id] === CS[l[i]]); }); }
export const inFront = (c, read, small, p) => { const m = held(c, read, small, p); return m === undefined ? undefined : c.copy().turn(m); };
/** faces: the six photos. {cubes, front: the photo whose face is in front, see holding(), unsures: for each cube its squares that were hard to read, moved, solvable, cost, bend};
 *  or {error: 'kinds', small: how many show a small face}, {error: 'twice', photos: these two show one face}, 'moved': the colours are plain, and yet no cube is like that, 'fit': the photos that are the least clear. */
export function assemble(faces) {
  const small = faces.map(isSmall), ends = small.filter(Boolean).length; if (ends !== 2) return { error: 'kinds', small: ends, photos: [] };
  const all = readings(faces, 12), worth = (r, t) => r.cost + 3 * t.bend + (t.solvable ? 0 : 25), look = (l, cap) => l.map(r => { const t = together(r.d, small, cap); return t && { ...t, d: r.d, worth: worth(r, t) }; }).filter(Boolean).sort((a, b) => a.worth - b.worth);
  // the pieces say more about the colours than each square by itself: with what they say the light is looked for again
  const again = l => l.flatMap(r => { const out = [r]; for (let n = 0, now = r; n < 3; n++) { const t = together(now.d, small, AGAIN); if (!t || t.read.join() === now.by.join()) break; now = inOwn(faces, t.read, r.g); if (out.some(o => o.by.join() === now.by.join() && Math.abs(o.cost - now.cost) < .1)) break; out.push(now); } return out; });
  let found = look(again(all.slice(0, 4)), CAP), shine = false; if (!found.length) { shine = true; found = look([true, false].flatMap(each => all.map(r => shining(faces, r, each))), LAMP).filter(f => f.solvable); }
  // a cube may truly have two faces that look alike: only when the colours must be bent for it, or no cube fits, is it one face twice
  if (!found.length || shine || found[0].bend > BENT) { const two = faces.flatMap((_, i) => faces.slice(0, i).map((__, j) => [nearness(faces[j], faces[i]) + (small[i] ? TWICE / 2 : 0), j, i])).sort((a, b) => a[0] - b[0]); if (two[0][0] < TWICE) return { error: 'twice', photos: two[0].slice(1), cost: all[0].cost }; }
  const other = found.slice(1).find(f => f.solvable && f.cubes.every(c => found[0].cubes.every(o => oneName(o.colours) !== oneName(c.colours)))), rival = found.length ? Math.min(3 * found[0].gap, other ? other.worth - found[0].worth : Infinity) : 0;
  const doubt = found.length > 0 && (found[0].cost > HARD && found[0].bend > UNSURE || rival < RIVAL);
  if (!found.length || doubt) {
    const { d, cost } = all[0], bad = sliced(d.map(r => Math.min(...r)), small).map(l => Math.max(...l)), most = Math.max(...bad), [a, b] = [found[0], other].map(f => f && sliced(f.read, small).map(l => l.join())), two = b ? a.flatMap((l, i) => (l === b[i] ? [] : [i])) : [];
    return most < 14 && !doubt ? { error: 'moved', photos: [], cost } : { error: 'fit', photos: rival < RIVAL && two.length ? two : bad.map((v, i) => (v > most * .7 ? i : -1)).filter(i => i >= 0), cost, rival };
  }
  const f = found[0], hard = f.d.map((r, i) => { const mine = r[f.read[i]]; return mine > 24 || r.some((v, c) => c !== f.read[i] && v < mine + 6 + f.bend); });      // the further the photos had to be bent, the more squares are in doubt
  const front = f.cubes.length > 1 ? holding(f.read, small) : { photo: small.indexOf(false), clear: 'yes' };
  f.cubes.forEach((c, i) => { const m = held(c, f.read, small, front.photo); c.turn(m); f.where[i].turn(m); });
  const unsures = f.where.map(w => CELLS.filter(id => hard[w.colours[id]]));
  return { cubes: f.cubes, front, unsures, unsure: unsures[0], moved: [], shine, solvable: f.solvable, cost: f.cost, bend: f.bend, gap: f.gap, rival, read: f.read.map(c => CS[c]).join('') };
}
/** The same without photos: six faces of colours that are known, each from top to bottom, in any order and any way round (entered by hand, #203). {cubes, front, read, small}, as assemble(); odd: every piece is there, but a middle piece is the wrong way round, so no turns can solve it. */
export function exactly(faces) {
  const small = faces.map(f => f.length === 4), r = together(faces.flatMap(f => f.map(k => CS.map(c => (c === k ? 0 : 100)))), small, 1); if (!r) return { cubes: [], odd: false }; if (!r.solvable) return { cubes: [], odd: true };
  const front = r.cubes.length > 1 ? holding(r.read, small) : { photo: small.indexOf(false), clear: 'yes' }; return { cubes: r.cubes.map(c => inFront(c, r.read, small, front.photo)), front, read: r.read, small, odd: false };
}
/** What each photo shows by itself, as in row(): for the tests. */
export const seen = faces => { const { by } = readings(faces, 1)[0]; return sliced(by.map(c => CS[c]), faces.map(isSmall)).map(l => l.join('')); };
/** What the true cube costs in a reading, held in the best way: {bend, read}. For the tests. */
export function truthIn(d, small, truth) {
  const from = [], own = d.reduce((s, r) => s + Math.min(...r), 0); small.reduce((n, s) => (from.push(n), n + (s ? 4 : 6)), 0); const sides = small.flatMap((s, p) => (s ? [] : [p])), ends = small.flatMap((s, p) => (s ? [p] : []));
  const at = (p, f) => { let best = null; const ids = f === 'U' || f === 'D' ? AROUND.map(a => f + a) : CELLS.filter(c => c[0] === f); for (const w of small[p] ? TURNS : [0, 1]) { const l = ids.map((id, k) => [from[p] + (small[p] ? PLACE[(k + w) % 4] : w ? 5 - k : k), CS.indexOf(truth[id])]), c = l.reduce((s, [q, k]) => s + d[q][k], 0); if (!best || c < best.c) best = { c, l }; } return best; };
  const ways = [[ends, ['U', 'D'], ORDERS[2]], [sides, SIDES, ORDERS[4]]].flatMap(([ps, fs, os]) => os.map(o => ps.map((p, i) => at(p, fs[o[i]]))).sort((a, b) => a.reduce((s, x) => s + x.c, 0) - b.reduce((s, x) => s + x.c, 0))[0]), read = []; ways.forEach(x => x.l.forEach(([q, k]) => { read[q] = k; }));
  return { bend: ways.reduce((s, x) => s + x.c, 0) - own, read };
}
