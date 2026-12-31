// The cube entered by hand (#188): which fields a side has when the whole cube is held for it, whether what is there so far can be a Polaris, and the cube itself. The rest of the page is apps/shared/byhand.js.
// The cube has its cube shape. A place is named by the piece that is at home there, a field by its place and its side in the first hold: 'leaf:URF.R|F'. A colour is a letter: O orange ...
import { AXIS, ONE, PIECES, corner, dot, on, solved, spin, step, times } from './cube.js';
import { GUIDE } from './guide.js';
import { CLOSE, way } from './way.js';
import { unpacked } from './pack.js';
import { NAMES } from './say.js';
import { COLOUR } from './see.js';

const back = m => [0, 3, 6, 1, 4, 7, 2, 5, 8].map(i => m[i]), whole = m => m.map(v => Math.round(v) + 0), faceOf = v => Object.keys(AXIS).find(f => dot(AXIS[f], v) > .9), FACE = Object.fromEntries(Object.entries(COLOUR).map(([f, k]) => [k, f]));
const LEFT = spin(AXIS.U, -90), TOWARDS = spin(AXIS.R, 90), kind = q => q.split(':')[0];
/** The turns of the whole cube from one side to the next, what the reader does, and the same as a hold. */
export const TURNS = [
  [[], 'Hold your cube any way you like. This is the side in front.'],
  ...Array(3).fill([[LEFT], 'Turn the whole cube to the left: the side on the right comes to the front.', 'UR']),
  [[TOWARDS], 'Tilt the whole cube towards you: the top comes to the front.', 'BU'],
  [[TOWARDS, TOWARDS], 'Tilt it towards you twice more: the back comes to the front.', 'DB']];
/** How the cube is held for this side: the matrix from the first hold. */
export const heldFor = n => whole(TURNS.slice(0, n + 1).flatMap(t => t[0]).reduce((m, t) => times(t, m), ONE));
export const FIELDS = PIECES.flatMap(q => Object.keys(GUIDE.pieces[q].faces).map(f => `${q}|${f}`));
export const OUTLINE = {};      // of each field on its side, from 0 to 1
const pct = v => `${Math.round(v * 1000) / 10}%`;
/** For byhand.js: the 13 fields of each side, a star, 4 corners and 8 leaves, with their shapes from the model. */
export const SIDES = TURNS.map(([, how], n) => {
  const m = heldFor(n);
  return { how, cells: FIELDS.filter(id => faceOf(on(m, AXIS[id.split('|')[1]])) === 'F').map(id => {
    const [q, f] = id.split('|'), l = GUIDE.pieces[q].faces[f], p = l.flatMap((_, i) => (i % 3 ? [] : [on(m, l.slice(i, i + 3))])).map(([x, y]) => [(x + 1) / 2, (1 - y) / 2]), xs = p.map(v => v[0]), ys = p.map(v => v[1]), x = Math.min(...xs), y = Math.min(...ys), w = Math.max(...xs) - x, h = Math.max(...ys) - y;
    OUTLINE[id] = p; return [id, x, y, w, h, `polygon(${p.map(v => `${pct((v[0] - x) / w)} ${pct((v[1] - y) / h)}`).join(', ')})`];
  }).sort((a, b) => a[2] - b[2] || a[1] - b[1]) };
});

/** The field of this side that a point is in, or the nearest one: a finger often meets the gap between two leaves. */
export function nearest(side, x, y) {
  const far = p => { let best = 9, inside = false; p.forEach(([ax, ay], i) => { const [bx, by] = p[(i + 1) % p.length], [ux, uy] = [bx - ax, by - ay], t = Math.max(0, Math.min(1, ((x - ax) * ux + (y - ay) * uy) / (ux * ux + uy * uy))); best = Math.min(best, Math.hypot(x - ax - t * ux, y - ay - t * uy)); if ((ay > y) !== (by > y) && x < ax + ux * (y - ay) / uy) inside = !inside; }); return inside ? 0 : best; };
  return side.cells.map(([id]) => [far(OUTLINE[id]), id]).sort((a, b) => a[0] - b[0])[0][1];
}

// ---- the pieces
export const SPOTS = PIECES.map(q => { const c = kind(q) === 'star' ? null : corner(q.split(':')[1].slice(0, 3)), l = Object.keys(GUIDE.pieces[q].faces); return { q, kind: kind(q), fields: (kind(q) === 'corner' ? round(l, c) : kind(q) === 'leaf' && round(l.concat([...q.slice(5, 8)].filter(f => !l.includes(f))), c).indexOf(l[0]) >= 0 ? pair(l, c) : l).map(f => `${q}|${f}`), group: c ? +(c[0] * c[1] * c[2] > 0) : 0 }; });
/** The sides of a corner, clockwise as you look straight at it. */
function round(l, c) { const [a, b, d] = l.map(f => AXIS[f]), det = a[0] * (b[1] * d[2] - b[2] * d[1]) - a[1] * (b[0] * d[2] - b[2] * d[0]) + a[2] * (b[0] * d[1] - b[1] * d[0]); return det * 1 < 0 ? l : [l[0], l[2], l[1]]; }
/** The two sides of a leaf in the same direction round. */
function pair(l, c) { const r = round([...Object.keys(AXIS).filter(f => dot(AXIS[f], c) > 0)], c), i = r.indexOf(l[0]); return r[(i + 1) % 3] === l[1] ? l : [l[1], l[0]]; }
const SPOT = Object.fromEntries(SPOTS.map(s => [s.q, s])), WHERE = Object.fromEntries(SPOTS.flatMap(s => s.fields.map(id => [id, s])));
const turned = cols => (cols.length < 3 ? [cols] : [0, 1, 2].map(i => cols.map((_, k) => cols[(k + i) % 3])));
export const HOME = new Map(SPOTS.flatMap(s => turned(s.fields.map(id => COLOUR[id.split('|')[1]])).map(c => [s.kind + c.join(''), s.q])));      // the colours of a place, always in the same direction round -> the piece
const AWAY = Object.fromEntries([['U', 'D'], ['F', 'B'], ['R', 'L']].flatMap(([a, b]) => [[COLOUR[a], COLOUR[b]], [COLOUR[b], COLOUR[a]]])), big = t => t[0].toUpperCase() + t.slice(1), words = l => l.map(k => NAMES[k]).join('-');
/** Is this order of numbers made by an even number of swaps? */
export const even = l => { let n = 0; for (let i = 0; i < l.length; i++) for (let j = 0; j < i; j++) n += l[j] > l[i]; return n % 2 === 0; };
const QUARTER = whole(spin(AXIS.U, 90));
export const away = Object.fromEntries(PIECES.map(q => { const v = on(QUARTER, GUIDE.pieces[q].middle); return [q, PIECES.filter(x => kind(x) === kind(q)).reduce((a, b) => (near(b, v) < near(a, v) ? b : a))]; }));      // where each place goes when the whole cube is turned once to the side
function near(q, v) { return GUIDE.pieces[q].middle.reduce((s, x, i) => s + (x - v[i]) ** 2, 0); }

/** {wrong, why}: the fields that can't be so, and the first reason. An empty field is no fault.
 *  A turn takes three corners of one group round, three stars, and leaves in threes; so corners stay in their two groups of 4 and leaves in their two of 12 (the whole cube turned to the side changes both), and every group is mixed by an even number of swaps. A corner may be twisted in its place: a twist does that. */
export function possible(colours) {
  const wrong = new Set(), why = [], bad = (ids, text) => { ids.forEach(id => wrong.add(id)); why.push(text); }, at = new Map(), twice = [];
  for (const s of SPOTS) {
    const there = s.fields.filter(id => colours[id]), cols = there.map(id => colours[id]), two = there.flatMap((a, i) => there.slice(0, i).map(b => [b, a])).find(([a, b]) => colours[a] === colours[b] || AWAY[colours[a]] === colours[b]);
    if (two) { const [a, b] = two.map(id => NAMES[colours[id]]); bad(two, a === b ? `No ${s.kind} has ${a} twice.` : `${big(a)} and ${b} are never on the same ${s.kind}.`); continue; }
    if (there.length < s.fields.length) continue;
    const p = HOME.get(s.kind + cols.join('')); if (!p) { bad(there, `The ${words(cols)} corner: two of its colours are swapped.`); continue; }
    if (at.has(p)) twice.push([p, at.get(p), s.q]); else at.set(p, s.q);
  }
  // which way the whole cube is held against the pieces: every corner and every leaf must say the same
  const other = (p, q) => +(SPOT[p].group !== SPOT[q].group), says = [...at].filter(([p]) => kind(p) !== 'star' && !twice.some(t => t[0] === p)).map(([p, q]) => ({ p, q, side: other(p, q) })), one = says.filter(x => x.side), most = one.length * 2 > says.length ? 1 : 0, fewer = says.filter(x => x.side !== most), tie = one.length * 2 === says.length && one.length, flipped = l => `The ${l} leaf: its two colours are swapped.`;
  for (const [p, a, b] of twice) {
    const k = kind(p), cols = SPOT[b].fields.map(id => colours[id]), off = says.length > 2 && !tie && k !== 'star' ? [a, b].filter(q => other(p, q) !== most) : [], l = off.length === 1 ? off : [a, b];
    bad(l.flatMap(q => SPOT[q].fields), k === 'star' ? `There are two ${NAMES[cols[0]]} stars.` : k === 'leaf' && off.length === 1 ? flipped(words(cols)) : `The same ${words(cols)} ${k} is there twice.`);
  }
  if (!why.length) for (const k of Object.keys(AWAY)) { const ids = FIELDS.filter(id => colours[id] === k); if (ids.length > 13) bad(ids, `${big(NAMES[k])} is there ${ids.length} times. Each colour is there 13 times.`); }
  if (why.length) return { wrong: [...wrong], why: why[0] };
  if (fewer.length) {
    const l = tie ? says : fewer, s = SPOT[l[0].q], cols = words(s.fields.map(id => colours[id])); bad(l.flatMap(x => SPOT[x.q].fields), tie ? 'These pieces are never together like this. Look at them again.' : s.kind === 'leaf' ? flipped(cols) : `The ${cols} corner can't be here. Is it swapped with another one?`); return { wrong: [...wrong], why: why[0] };
  }
  if (at.size < PIECES.length) return { wrong: [], why: '' };
  const side = most, sits = Object.fromEntries([...at]), groups = [['star', 0], ['corner', 0], ['corner', 1], ['leaf', 0], ['leaf', 1]].map(([k, n]) => SPOTS.filter(s => s.kind === k && s.group === n).map(s => s.q));
  for (const g of groups) {
    const home = g.map(p => (side ? away[p] : p)), order = g.map(p => home.indexOf(sits[p])); if (even(order)) continue;
    const k = kind(g[0]); bad(home.flatMap(q => SPOT[q].fields), { star: 'Two stars are swapped.', corner: 'Two of these corners are swapped.', leaf: 'Two of these leaves are swapped.' }[k]);
  }
  return { wrong: [...wrong], why: why.length ? `${why[0]} Is it so on your cube? Then it was taken apart once.` : '' };
}

// ---- a side may be held any way round (#203): the colours of each side are right, how the side was turned is found here
/** Where each field goes when the whole cube is turned like this: field -> field. */
export const carried = r => Object.fromEntries(FIELDS.map(id => { const [q, f] = id.split('|'), v = on(r, GUIDE.pieces[q].middle); return [id, `${PIECES.filter(x => kind(x) === kind(q)).reduce((a, b) => (near(b, v) < near(a, v) ? b : a))}|${faceOf(on(r, AXIS[f]))}`]; }));
/** ROUND[side][n]: the whole cube turned n quarters clockwise, as the reader sees that side. */
const ROUND = SIDES.map((_, side) => { const m = heldFor(side); return [0, 1, 2, 3].map(n => carried(whole(times(back(m), times(spin(AXIS.F, -90 * n), m))))); });
const move = (colours, to, ids = FIELDS) => Object.fromEntries(ids.filter(id => colours[id]).map(id => [to[id], colours[id]])), IDS = SIDES.map(s => s.cells.map(c => c[0]));
/** The six sides, each turned so many quarters clockwise. */
export const placed = (colours, turns) => Object.assign({}, ...turns.map((n, side) => move(colours, ROUND[side][n], IDS[side])));
/** The turns of each side that look different: a side of one colour has only one. */
const differ = colours => SIDES.map((_, side) => { const seen = new Set(); return [0, 1, 2, 3].filter(n => { const c = move(colours, ROUND[side][n], IDS[side]), k = IDS[side].map(id => c[id]).join(''); return !seen.has(k) && seen.add(k); }); });
/** Every cube that has exactly these six sides, each turned any way round: [{colours, turns}], first the one with the fewest turned sides. All fields are there. Nearly always one; a cube of 3 to 5 moves has two now and then. */
export function cubes(colours) {
  let l = [[]]; for (const some of differ(colours)) l = l.flatMap(t => some.map(n => [...t, n])).filter(t => !possible(placed(colours, t)).why);
  const all = new Map(); for (const turns of l) { const c = placed(colours, turns), key = FIELDS.map(id => c[id]).join(''); if (!all.has(key)) all.set(key, { colours: c, turns }); } return [...all.values()].sort((a, b) => a.turns.filter(Boolean).length - b.turns.filter(Boolean).length);
}
/** The cube as the reader holds it now, with this side in front the way round it was entered. */
export const asHeld = ({ colours, turns }, side) => move(colours, ROUND[side][(4 - turns[side]) % 4]);
let last = {};
/** What the page says after each tap. While fields are missing: only what is wrong however the sides are held. All there, and no cube has them: the faults with the sides turned so that the fewest are left. */
export function check(colours) {
  const key = FIELDS.map(id => colours[id] || '-').join(''); if (last.key === key) return last.says;
  const says = key.includes('-') ? simple(colours) : cubes(colours).length ? { wrong: [], why: '' } : fewest(colours); last = { key, says }; return says;
}
function simple(colours) {
  const many = Object.keys(AWAY).map(k => [k, FIELDS.filter(id => colours[id] === k)]).find(([, l]) => l.length > 13); if (many) return { wrong: many[1], why: `${big(NAMES[many[0]])} is there ${many[1].length} times. Each colour is there 13 times.` };
  return possible(Object.fromEntries(FIELDS.filter(id => kind(id) === 'star' && colours[id]).map(id => [id, colours[id]])));
}
/** How many pieces there are that no Polaris has. More sides never make it fewer, and each is at least two wrong fields. */
const broken = c => SPOTS.filter(s => s.fields.length > 1 && s.fields.every(id => c[id]) && !HOME.has(s.kind + s.fields.map(id => c[id]).join(''))).length;
function fewest(colours) {
  const some = differ(colours); let best = { ...possible(colours), turns: [0, 0, 0, 0, 0, 0] };
  const go = turns => { const c = placed(colours, turns); if (broken(c) * 2 >= best.wrong.length) return; if (turns.length === SIDES.length) { const r = possible(c); if (r.wrong.length < best.wrong.length) best = { ...r, turns }; return; } for (const n of some[turns.length]) go([...turns, n]); }; go([]);
  const from = Object.fromEntries(best.turns.flatMap((n, side) => IDS[side].map(id => [ROUND[side][n][id], id]))); return { wrong: best.wrong.map(id => from[id]), why: best.why };
}

export const ROTATIONS = Object.values(AXIS).flatMap(u => Object.values(AXIS).filter(f => !dot(u, f)).map(f => [u[1] * f[2] - u[2] * f[1], u[2] * f[0] - u[0] * f[2], u[0] * f[1] - u[1] * f[0], ...u, ...f]).map(back));
/** The cube with these colours, held for this side, as every other cube of the app: with the moves that lead to it from the solved one. They come from the guide's own way to solve it, backwards. */
export function entered(colours, n = 0) {
  const pose = {}, m = heldFor(n);
  for (const s of SPOTS) { const p = HOME.get(s.kind + s.fields.map(id => colours[id]).join('')); pose[p] = times(m, ROTATIONS.find(r => s.fields.every(id => faceOf(on(r, AXIS[FACE[colours[id]]])) === id.split('|')[1]) && near(s.q, on(r, GUIDE.pieces[p].middle)) < 1e-3)); }
  const cube = { ...solved(), pose }, end = way(cube).at(-1).after, home = whole(times(back(end.whole), step(end, CLOSE).next.pose['leaf:URF.R'])), name = l => faceOf(on(back(home), AXIS[l]));      // home: how the solved cube is held in the letters of these moves
  const undo = end.moves.map(t => { const low = t[0] === t[0].toLowerCase(), l = [...t.replace("'", '').toUpperCase()].map(name), c = [['U', 'D'], ['R', 'L'], ['F', 'B']].map(p => p.find(f => l.includes(f))).join(''); return (low ? c.toLowerCase() : c) + (t.endsWith("'") ? '' : "'"); }).reverse();
  const text = `${undo.join('_')}~${name('U')}${name('F')}~0`, made = unpacked(text); if (!same(read(made), read(cube))) throw new Error('This cube can not be made.');
  return made;
}
/** The same colours everywhere? A star may lie turned in its place: nobody sees it. */
export const same = (a, b) => FIELDS.every(id => a[id] === b[id]);
/** The colours of a cube in the cube shape, as a reader enters them who holds it like this. */
export function read(cube) {
  const out = {}; for (const q of PIECES) for (const f of Object.keys(GUIDE.pieces[q].faces)) { const v = on(cube.pose[q], GUIDE.pieces[q].middle), s = SPOTS.filter(x => x.kind === kind(q)).reduce((a, b) => (near(b.q, v) < near(a.q, v) ? b : a)); out[`${s.q}|${faceOf(on(cube.pose[q], AXIS[f]))}`] = COLOUR[f]; }
  return out;
}
/** For the drawing: the colour of a field (as a letter of the guide), or nothing: still empty. */
export const paint = colours => (q, f) => FACE[colours[`${q}|${f}`]];
