// A barrel that the reader enters: what lies in each place -> the barrel, or the reason why there is no such one. Used by hand, and later for photos.
// What lies in a place: {shape: 'corner', 'end edge' or 'long edge', colour, flat: where its flat side looks, or null}. A colour alone isn't enough: two end edges have the same one, and a corner lies in three ways.
import { Barrel, CORNERS, EDGES, PLACES } from './barrel.js';

/** The barrel upright: each way to hold it, as the barrel that was only turned whole. By the colours of its columns from the front left on, clockwise from above. */
const COLUMNS = ['FL', 'BL', 'BR', 'FR'], HELD = {};
for (const over of ['', 'flip']) for (const y of ['', 'y', 'y2', 'yi']) { const b = new Barrel().turn(`${over} ${y}`); HELD[COLUMNS.map(c => b.colour('U' + c)).join()] = b; }
/** In a barrel held like this: everything that can lie in each place. {place: [[piece, its rotation, {shape, colour, flat}]]} */
function table(held) {
  const all = Object.fromEntries(PLACES.map(p => [p, []])), known = new Set(), todo = [held];      // turns from there, until nothing new comes
  const note = b => { let fresh = false; PLACES.forEach((piece, i) => { const id = piece + b.how[i]; if (!known.has(id)) { known.add(id); fresh = true; const place = b.where(piece); all[place].push([piece, b.how[i], look(b, place)]); } }); return fresh; };
  note(held); while (todo.length) { const b = todo.pop(); for (const c of CORNERS) { const n = b.copy().turn(c); if (note(n)) todo.push(n); } }
  return all;
}
export const look = (b, place) => ({ shape: b.shape(place), colour: b.colour(place), flat: b.flat(place) });
const same = (a, b) => a.shape === b.shape && a.colour === b.colour && a.flat === b.flat, TABLES = {};
const tableOf = key => (TABLES[key] ||= table(HELD[key]));
/** Where the flat side of a piece can look in this place, in a fixed order: a corner three ways, an end edge two, a long edge none. */
export const ways = (place, shape) => (shape === 'long edge' ? [null] : (shape === 'corner') !== (place.length === 3) ? [] : [...place].map(l => ({ U: 'up', D: 'down', F: 'front', B: 'back', L: 'left', R: 'right' })[l]));

export const WHY = {
  pair: 'The two corners of a column, one above the other, always have the same colour.', twice: 'Each colour has only one column of corners.', order: 'The colours of the corners don\'t follow each other as on a real barrel.',
  way: 'No piece can lie like this here.', edge: 'This edge is there twice.', long: 'Each colour has only one long edge.', end: 'Each colour has only two end edges.', swap: 'Two edges are exchanged. No turns can do that: look at each edge again.',
};
/** entered: {place: what lies there}, places can be missing. -> {barrel: null while something is missing or wrong, wrong: [places], why: '' or one of WHY}. */
export function check(entered) {
  const no = (why, wrong) => ({ barrel: null, wrong, why: WHY[why] }), has = p => entered[p];
  // the corners first: they never change their places, so they say how the barrel is held
  const colours = COLUMNS.map(c => { const l = ['U' + c, 'D' + c].filter(has); return l.length ? entered[l[0]].colour : null; });
  for (const c of COLUMNS) { const l = ['U' + c, 'D' + c]; if (l.every(has) && entered[l[0]].colour !== entered[l[1]].colour) return no('pair', l); }
  const places = f => COLUMNS.flatMap((c, i) => (f(i) ? ['U' + c, 'D' + c].filter(has) : []));
  const two = colours.find((c, i) => c && colours.indexOf(c) !== i); if (two) return no('twice', places(i => colours[i] === two));
  const holds = Object.keys(HELD).filter(k => k.split(',').every((c, i) => !colours[i] || c === colours[i])); if (!holds.length) return no('order', places(() => true));
  // then the edges that are there more often than on a barrel
  const edges = EDGES.filter(has), count = (shape, most, why) => { for (const c of new Set(edges.map(p => entered[p].colour))) { const l = edges.filter(p => entered[p].shape === shape && entered[p].colour === c); if (l.length > most) return no(why, l); } return null; };
  const many = count('long edge', 1, 'long') || count('end edge', 2, 'end'); if (many) return many;
  // and now each piece, in each way to hold it that is left
  let fault = null;
  for (const key of holds) {
    const all = tableOf(key), found = PLACES.filter(has).map(p => [p, all[p].find(([, , l]) => same(l, entered[p]))]), bad = found.filter(([, f]) => !f).map(([p]) => p);
    if (bad.length) { fault ||= no('way', bad); continue; }
    const at = {}; for (const [p, [piece]] of found) (at[piece] ||= []).push(p);
    const double = Object.values(at).find(l => l.length > 1); if (double) { fault ||= no('edge', double); continue; }
    if (found.length < PLACES.length) return { barrel: null, wrong: [], why: '' };
    const how = {}; for (const [, [piece, rotation]] of found) how[piece] = rotation;
    const barrel = new Barrel(PLACES.map(p => how[p])), held = HELD[key];
    if (odd(Object.fromEntries(EDGES.map(p => [held.where(p), barrel.where(p)])))) { fault ||= no('swap', []); continue; }
    return { barrel, wrong: [], why: '' };
  }
  return fault;
}
/** An odd number of exchanges: a turn moves three edges round, that is two exchanges. */
function odd(to) { const left = new Set(Object.keys(to)); let n = 0; while (left.size) { let p = left.values().next().value; while (left.delete(p)) { p = to[p]; n++; } n--; } return n % 2 === 1; }
