// The cube entered by hand (#188): which squares a side has when the whole cube is held for it, where the long tiles lie, and whether what is there so far can be this cube. The page itself: apps/shared/byhand.js.
// Nobody is asked where the long tiles are: each one begins at a piece with yellow (4 corners, 4 edge middles, 8 edge halves) and leads away from its yellow square. So the colours tell it.
// Nobody has to hold a side as in the picture (#203): when all squares are there, cubes() finds how each side was held, as with photos. Until then nothing is sure of where a long tile lies, so each of its two squares gets its own tap.
import { why as unsolvable } from './analyse.js';
import { COLOUR_OF, judge, NAMES, nameOf, RING, WANT } from './assemble.js';
import { CELLS, Cube, FACES, kind, PIECES, PLACE, SPIN } from './cube.js';

/** The middle squares: they name the faces, nobody has to enter them. */
export const CENTRES = Object.fromEntries([...FACES].map(f => [f + '33', COLOUR_OF[f]]));
const MOVES = ["x'", 'x', 'y', 'y', 'y', 'x'], names = new Cube(Object.fromEntries(CELLS.map(id => [id, id])), []);
/** All turns of the whole cube from the squares as they are named (yellow on top, blue in front) to this side */
export const upTo = n => MOVES.slice(0, n + 1).join(' ');
/** The turn from the side before to this one */
export const turnTo = n => MOVES[n];
/** Where each square is when the cube is held for side n: {name of the place: name of the square} */
export const heldAt = n => names.copy().turn(upTo(n)).colours;

const AT = Object.fromEntries(CELLS.map(id => [PLACE[id] + '|' + SPIN[id], id]));
/** The long tiles that the yellow squares tell: [{tile: [the edge or corner square, the next one], shows: the same tile on each face where it is seen, yellow}] */
export function tilesIn(c) {
  return PIECES.flatMap(p => { const yellow = p.find(id => c[id] === 'Y'); if (!yellow) return []; const shows = p.filter(id => id !== yellow).map(id => [id, AT[PLACE[id].map((v, i) => v - SPIN[yellow][i]) + '|' + SPIN[id]]]); return [{ tile: shows[0], shows, yellow }]; });
}
/** The long tiles of a full cube, as Cube wants them; null: there is something wrong with them. */
export function tilesOf(c) {
  const l = tilesIn(c), used = l.flatMap(t => t.shows.flat()); return l.length === 16 && new Set(used).size === used.length && l.every(t => t.shows.every(([a, b]) => c[a] === c[b])) ? l.map(t => t.tile) : null;
}
const big = t => t[0].toUpperCase() + t.slice(1);
const face = k => COLOUR_OF[k], HOW = n => { const at = heldAt(n), front = NAMES[face(at.F33[0])], up = NAMES[face(at.U33[0])]; return n ? `${MOVES[n] === 'y' ? 'Turn the whole cube to the left' : 'Tilt the whole cube away from you'}: ${front} middle square in front.` : `${big(front)} middle square in front, ${up} on top. A long tile is two squares.`; };
export const SIDES = MOVES.map((_, n) => { const at = heldAt(n); return { how: HOW(n), cells: [1, 2, 3, 4, 5].flatMap(r => [1, 2, 3, 4, 5].map(k => [at[`F${r}${k}`], (k - 1) / 5, (r - 1) / 5, .2, .2])) }; });

const AWAY = Object.fromEntries(['FB', 'BF', 'UD', 'DU', 'LR', 'RL'].map(([a, b]) => [face(a), face(b)])), PIECE = { corner: 'corner', midge: 'edge middle', wing: 'edge half' };
/** A colour that is there too often: [[squares, text], ...]. This is so however the sides were held. */
const tooMany = c => Object.keys(NAMES).flatMap(k => {
  const ids = CELLS.filter(id => c[id] === k), out = ids.length > 25 ? [[ids, `There are ${ids.length} ${NAMES[k]} squares. Each colour is there 25 times.`]] : [];
  for (const [t, name] of [['x', 'X'], ['t', 'T']]) { const l = ids.filter(id => kind(id) === t); if (l.length > 4) out.push([l, `There are ${l.length} ${NAMES[k]} ${name}-centres. Each colour is there 4 times.`]); }
  return out;
});
/** {wrong, why, faults}: the squares that can't be so with each side held as in the picture, the first reason, and how many. An empty square is no fault. */
export function possible(c) {
  const wrong = new Set(), why = [], bad = (ids, text) => { ids.forEach(id => CENTRES[id] || wrong.add(id)); why.push(text); }, seen = {}, pairs = {};
  for (const [ids, text] of tooMany(c)) bad(ids, text);
  for (const p of RING) {
    const { ids, type } = p, there = ids.filter(id => c[id]), say = there.map(id => NAMES[c[id]]).join('-');
    const pair = there.flatMap((a, i) => there.slice(0, i).map(b => [b, a])).find(([a, b]) => c[a] === c[b] || AWAY[c[a]] === c[b]);
    if (pair) { const [a, b] = pair.map(id => NAMES[c[id]]); bad(pair, a === b ? `No ${PIECE[type]} has ${a} twice.` : `${big(a)} and ${b} are never on the same ${PIECE[type]}.`); continue; }
    if (there.length < ids.length) continue;
    const name = nameOf(p, c); if (!WANT[name]) { bad(ids, `The ${say} corner is the wrong way round: two of its colours have changed places.`); continue; }
    if (type === 'wing') { const both = pairs[there.map(id => c[id]).sort().join('')] ||= []; both.push(ids); if (both.length > 2) { bad(both.flat(), `There are ${both.length} ${say} edge halves. The cube has only two.`); continue; } }
    if (seen[name]) { bad([...seen[name], ...ids], type === 'wing' ? `The two ${say} edge halves must mirror each other: one of them is the wrong way round.` : `The ${say} ${PIECE[type]} is there twice.`); } else seen[name] = ids;
  }
  const taken = {};
  for (const { shows, yellow } of tilesIn(c)) for (const [a, b] of shows) {
    if (c[a] && c[b] && c[a] !== c[b]) { bad([a, b], `A long tile has one colour, but this one is ${NAMES[c[a]]} and ${NAMES[c[b]]}.`); }
    if (taken[b]) { bad([...taken[b], a, b, yellow], 'Two long tiles can\'t share a square.'); } taken[b] = [a, b, yellow];
  }
  const faults = why.length;
  if (!why.length && CELLS.every(id => c[id])) {
    const tiles = tilesOf(c), r = tiles && !judge(new Cube(c, tiles)).unsure && unsolvable(new Cube(c, tiles));
    if (!r) bad([], "This cube can't be solved: at least one square is wrong. Compare, and tap the wrong ones.");
    else if (r.twisted || r.flipped || r.swapped) bad([], `${big([r.twisted && 'one corner is twisted', r.flipped && 'one edge middle is flipped', r.swapped && 'two pieces are swapped'].filter(Boolean).join(', and '))}: no turns can solve that. Compare all squares. Or was a piece once put in wrong?`);
  }
  return { wrong: [...wrong], why: why[0] || '', faults };
}

// ---- each side held any way round (#203)
/** FROM[by][square]: the square of the same face that comes to its place when the face is turned `by` quarters */
const FROM = [0, 1, 2, 3].map(by => Object.fromEntries(CELLS.map(id => { let r = +id[1], k = +id[2]; for (let n = by; n--;) [r, k] = [6 - k, r]; return [id, id[0] + r + k]; }))), OF = Object.fromEntries([...FACES].map(f => [f, CELLS.filter(id => id[0] === f)]));
const turned = (c, way) => Object.fromEntries(CELLS.map(id => [id, c[FROM[way[id[0]]][id]]]));
let last = {};
/** A full cube: {all: the cubes that have exactly these squares, best: if there is none, the way to hold the sides with the fewest faults, and those} */
function held(c) {
  const key = CELLS.map(id => c[id]).join(''); if (last.key === key) return last;
  const ways = Object.fromEntries([...FACES].map(f => [f, [0, 1, 2, 3].filter((by, _, l) => { const look = n => OF[f].map(id => c[FROM[n][id]]).join(''); return !l.slice(0, by).some(n => look(n) === look(by)); })])), meet = {};
  // the pieces between the same faces together: how many of them the cube doesn't have, for each way to hold these faces
  for (const p of RING) { const fs = p.ids.map(id => id[0]), m = meet[fs.join('')] ||= {}; for (let n = 0; n < 4 ** fs.length; n++) { const by = fs.map((_, i) => (n >> (2 * i)) & 3); if (!WANT[nameOf(p, Object.fromEntries(p.ids.map((id, i) => [id, c[FROM[by[i]][id]]])))]) m[by.join('')] = (m[by.join('')] || 0) + 1; } }
  let list = [{}]; for (const f of FACES) list = list.flatMap(w => ways[f].map(by => ({ ...w, [f]: by })));
  const off = list.map(way => ({ way, off: Object.entries(meet).reduce((s, [fs, m]) => s + (m[[...fs].map(f => way[f]).join('')] || 0), 0), by: [...FACES].filter(f => way[f]).length })).sort((a, b) => a.off - b.off || a.by - b.by);
  const all = []; let best = null;
  for (const [n, o] of off.entries()) {
    if (o.off && (all.length || n >= 40)) break;
    const x = turned(c, o.way), r = possible(x); if (!r.why) all.push(new Cube(x, tilesOf(x))); else if (!best || r.faults < best.faults) best = { ...r, way: o.way };
  }
  return last = { key, all, best };
}
/** The cubes that have exactly these squares, whichever way round each side was held: none, one, or several to choose from. */
export const cubes = c => (CELLS.some(id => !c[id]) || tooMany(c).length ? [] : held(c).all);
/** {wrong, why} after each tap: while squares are missing only a colour that is there too often. All there and no cube has them: what is wrong, with the sides turned as they fit best. */
export function check(c) {
  const [many] = tooMany(c); if (many) return { wrong: many[0].filter(id => !CENTRES[id]), why: many[1] };
  if (CELLS.some(id => !c[id]) || cubes(c).length) return { wrong: [], why: '' };
  const { best } = held(c); return { wrong: best.wrong.map(id => FROM[best.way[id[0]]][id]), why: best.why };
}
/** For the drawing: the long tiles, as soon as it is sure where they lie */
export const drawnTiles = c => { const [one, two] = cubes(c); return one && !two && CELLS.every(id => one.colours[id] === c[id]) ? one.tiles : []; };
