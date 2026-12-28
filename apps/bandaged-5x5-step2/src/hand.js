// The cube entered by hand (#188): which squares a side has when the whole cube is held for it, where the long tiles lie, and whether what is there so far can be this cube. The page itself: apps/shared/byhand.js.
// Nobody is asked where the long tiles are: each one begins at a piece with yellow (4 corners, 4 edge middles, 8 edge halves) and leads away from its yellow square. So the colours tell it.
// The yellow side comes first: on a cube that is partly solved most yellow squares are there, and then one tap fills a whole tile on the sides after it.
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
/** What follows from the squares that are there: the other half of a long tile */
export const also = c => Object.fromEntries(tilesIn(c).flatMap(t => t.shows).filter(([a, b]) => !c[a] !== !c[b]).map(([a, b]) => (c[a] ? [b, c[a]] : [a, c[b]])));
/** For the drawing: only the tiles that have one colour so far, on each face where they are seen */
export const drawnTiles = c => tilesIn(c).filter(t => t.shows.every(([a, b]) => c[a] === c[b])).map(t => t.tile);

let joined = {};                                                   // {square: the other half of its long tile}, as the colours were at the last check
const half = c => Object.fromEntries(tilesIn(c).flatMap(t => t.shows).filter(([a, b]) => c[a] === c[b]).map(p => p));
const face = k => COLOUR_OF[k], HOW = n => { const at = heldAt(n), front = NAMES[face(at.F33[0])], up = NAMES[face(at.U33[0])], says = `the ${front} middle square comes to the front.`; return n ? `${MOVES[n] === 'y' ? 'Turn the whole cube to the left' : 'Tilt the whole cube away from you'}: ${says}` : `Hold your cube with the ${front} middle square in front and the ${up} one on top. A long tile is two squares.`; };
export const SIDES = MOVES.map((_, n) => {
  const at = heldAt(n), places = [1, 2, 3, 4, 5].flatMap(r => [1, 2, 3, 4, 5].map(k => [at[`F${r}${k}`], (k - 1) / 5, (r - 1) / 5])), where = Object.fromEntries(places.map(([id, x, y]) => [id, [x, y]]));
  /** A long tile is one field: its name is the square at the edge of the face, and one tap fills both. */
  return { how: HOW(n), get cells() { const second = new Set(Object.values(joined)); return places.filter(([id]) => !second.has(id)).map(([id, x, y]) => { const b = joined[id]; if (!b) return [id, x, y, .2, .2]; const [X, Y] = where[b]; return [id, Math.min(x, X), Math.min(y, Y), x === X ? .2 : .4, y === Y ? .2 : .4, '', [id, b]]; }); } };
});

const AWAY = Object.fromEntries(['FB', 'BF', 'UD', 'DU', 'LR', 'RL'].map(([a, b]) => [face(a), face(b)])), big = t => t[0].toUpperCase() + t.slice(1), PIECE = { corner: 'corner', midge: 'edge middle', wing: 'edge half' };
/** {wrong, why}: the squares that can't be so, and the first reason. An empty square is no fault. */
export function possible(c) {
  joined = half(c);
  const wrong = new Set(), why = [], bad = (ids, text) => { ids.forEach(id => CENTRES[id] || wrong.add(id)); why.push(text); }, seen = {}, pairs = {}; let pieces = 0;
  for (const k of Object.keys(NAMES)) {
    const ids = CELLS.filter(id => c[id] === k); if (ids.length > 25) bad(ids, `There are ${ids.length} ${NAMES[k]} squares. Each colour is there 25 times.`);
    for (const [t, name] of [['x', 'X'], ['t', 'T']]) { const l = ids.filter(id => kind(id) === t); if (l.length > 4) bad(l, `There are ${l.length} ${NAMES[k]} ${name}-centres. Each colour is there 4 times.`); }
  }
  for (const p of RING) {
    const { ids, type } = p, there = ids.filter(id => c[id]), say = there.map(id => NAMES[c[id]]).join('-');
    const pair = there.flatMap((a, i) => there.slice(0, i).map(b => [b, a])).find(([a, b]) => c[a] === c[b] || AWAY[c[a]] === c[b]);
    if (pair) { const [a, b] = pair.map(id => NAMES[c[id]]); pieces++; bad(pair, a === b ? `No ${PIECE[type]} has ${a} twice.` : `${big(a)} and ${b} are never on the same ${PIECE[type]}.`); continue; }
    if (there.length < ids.length) continue;
    const name = nameOf(p, c); if (!WANT[name]) { pieces++; bad(ids, `The ${say} corner is the wrong way round: two of its colours have changed places.`); continue; }
    if (type === 'wing') { const both = pairs[there.map(id => c[id]).sort().join('')] ||= []; both.push(ids); if (both.length > 2) { pieces++; bad(both.flat(), `There are ${both.length} ${say} edge halves. The cube has only two.`); continue; } }
    if (seen[name]) { pieces++; bad([...seen[name], ...ids], type === 'wing' ? `The two ${say} edge halves must mirror each other: one of them is the wrong way round.` : `The ${say} ${PIECE[type]} is there twice.`); } else seen[name] = ids;
  }
  const taken = {};
  for (const { shows, yellow } of tilesIn(c)) for (const [a, b] of shows) {
    if (c[a] && c[b] && c[a] !== c[b]) { pieces++; bad([a, b], `A long tile has one colour, but this one is ${NAMES[c[a]]} and ${NAMES[c[b]]}.`); }
    if (taken[b]) { pieces++; bad([...taken[b], a, b, yellow], 'Two long tiles can\'t share a square.'); } taken[b] = [a, b, yellow];
  }
  if (pieces > 1) why[0] += ' Was each side held as in the picture?';
  if (!why.length && CELLS.every(id => c[id])) {
    const tiles = tilesOf(c), r = tiles && !judge(new Cube(c, tiles)).unsure && unsolvable(new Cube(c, tiles));
    if (!r) bad([], "This cube can't be solved: at least one square is wrong. Compare, and tap the wrong ones.");
    else if (r.twisted || r.flipped || r.swapped) bad([], `${big([r.twisted && 'one corner is twisted', r.flipped && 'one edge middle is flipped', r.swapped && 'two pieces are swapped'].filter(Boolean).join(', and '))}: no turns can solve that. Compare all squares. Or was a piece once put in wrong?`);
  }
  return { wrong: [...wrong], why: why[0] || '' };
}
