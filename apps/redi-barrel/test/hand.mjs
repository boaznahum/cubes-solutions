// The page by hand without a page (#328): what can be entered, and that a barrel comes back as it was.   node test/hand.mjs [HOWMANY]
import assert from 'node:assert';
import { CORNERS, EDGES, PLACES, kind } from '../src/barrel.js';
import { SIDES, GIVEN, MANY, barrelOf, check, colourOf, named, packed, put, soFar, unpacked, values, whole } from '../src/hand.js';
import { scramble } from '../src/bank.js';
import { numbers } from './sentences.mjs';
const N = +process.argv[2] || 400, rnd = numbers(5), any = l => l[Math.floor(rnd() * l.length)], cells = SIDES.flatMap(s => s.cells.map(c => c[0])), mine = cells.filter(c => !(c in GIVEN)), said = {};
assert.deepEqual([...mine].sort(), [...PLACES].sort(), 'every place is on one page, and on one only'); assert.equal(MANY, 3);
for (let k = 0; k < N; k++) {
  const b = scramble(rnd), c = whole(b); assert(PLACES.every(p => values(p).includes(c[p])), 'a piece that the page can not enter'); assert.equal(check(c).wrong.length, 0);
  for (const side of [0, 1, 2, 3]) { const back = barrelOf(c, side); for (const e of soFar(c, side).entries) { assert.deepEqual([kind(e.piece), e.colour], [back.shape(e.at), back.colour(e.at)], 'another piece is drawn'); if (kind(e.piece) !== 'edge') assert.deepEqual([e.piece, e.how], [back.at(e.at), back.how[PLACES.indexOf(e.piece)]], 'drawn another way than it is'); } assert.deepEqual(whole(back), c, 'held another way it is the same barrel'); { const u = unpacked(packed(c, side)); assert.deepEqual([u.c, u.side], [c, side]); } }
  const half = Object.fromEntries(PLACES.filter(() => rnd() < .5).map(p => [p, c[p]])); assert.equal(check(half).wrong.length, 0, 'a half barrel is refused: ' + check(half).why); assert(!barrelOf(half, 0) || Object.keys(half).length === 20); assert.deepEqual(Object.entries(unpacked(packed(half, 2)).c).filter(([, v]) => v).length, Object.keys(half).length);
  // one piece lies another way: that is said, or it is still a barrel that can be solved
  const p = any(PLACES), other = { ...c, [p]: any(values(p).filter(v => v !== c[p])) }, r = check(other); if (r.wrong.length || r.why) said[r.why] = (said[r.why] || 0) + 1; else assert(barrelOf(other, 0), 'nothing is said, and there is no barrel');
}
// tapping: a corner goes through its three ways and is then empty again; an edge takes the colour that was chosen, and with another tap it is a middle edge
for (const p of CORNERS) { let v; const seen = []; for (let i = 0; i < 4; i++) seen.push(v = put(p, null, v)); assert(new Set(seen.slice(0, 3)).size === 3 && seen[3] === null, `${p}: ${seen}`); }
for (const p of EDGES) for (const col of ['blue', 'yellow', 'green', 'red']) { let v; const seen = []; while (seen.length < 9 && (v = put(p, col, v))) seen.push(v); assert(seen.every(x => colourOf(x, p) === col), `${p} ${col}: ${seen}`); assert.deepEqual([...seen].sort(), values(p).filter(x => colourOf(x, p) === col).sort()); }
for (const p of PLACES) for (const v of values(p)) for (const t of [named(p, v)].flat()) assert(t && !/undefined/.test(JSON.stringify(t)));
console.log(`ok  ${N} barrels entered, held in four ways, half entered and with one wrong piece\n${Object.entries(said).map(([t, n]) => `${String(n).padStart(5)}  ${t}`).join('\n')}`);
