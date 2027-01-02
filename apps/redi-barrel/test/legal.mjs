// A barrel that is entered: each mixed one is found again from what one sees of it, also while it is half entered; one that can't be is refused, with its reason.   node test/legal.mjs [HOWMANY]
import { Barrel, COLOURS, CORNERS, EDGES, PLACES, ROTATIONS } from '../src/barrel.js';
import { WHY, WHY_HE, check, look, ways } from '../src/legal.js';
import { scramble } from '../src/bank.js';
import assert from 'node:assert';
let seed = 5; const random = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }, one = l => l[Math.floor(random() * l.length)];
const N = +process.argv[2] || 1500, HOLD = ['', 'y', 'y2', 'yi', 'flip', 'flip y', 'flip y2', 'flip yi'], entered = b => Object.fromEntries(PLACES.map(p => [p, look(b, p)])), met = {};
const refused = (e, why, what) => { const r = check(e); assert(!r.barrel, what + ': taken'); const said = l => (why === 'edge' ? l.edge(e[r.wrong[0]].colour) : l[why]); if (why) assert.deepEqual([r.why, r.he], [said(WHY), said(WHY_HE)], what); assert(!/undefined/.test(r.why + r.he)); assert(r.why, what + ': no reason'); met[r.why] = (met[r.why] || 0) + 1; return r; };
for (let n = 0; n < N; n++) {
  const b = scramble(random).turn(HOLD[n % 8]), e = entered(b), r = check(e);
  assert.deepEqual([r.barrel?.key, r.wrong, r.why], [b.key, [], ''], 'scramble ' + n);
  for (const p of PLACES) assert(ways(p, e[p].shape).includes(e[p].flat), 'a way to lie that ways() doesn\'t know');
  if (n < 200) { const part = {}; for (const p of [...PLACES].sort(() => random() - .5)) { part[p] = e[p]; const k = check(part); assert.equal(k.why, '', 'a good barrel is blamed while it is entered'); assert.equal(!!k.barrel, Object.keys(part).length === 20); } }
  const change = (more, why, what) => refused({ ...e, ...more }, why, what), other = c => one(COLOURS.filter(x => x !== c));
  // one corner in another colour; a whole column too; two columns exchanged
  const c = one(CORNERS), low = (c[0] === 'U' ? 'D' : 'U') + c.slice(1), col = other(e[c].colour); change({ [c]: { ...e[c], colour: col } }, 'pair', 'one corner'); change({ [c]: { ...e[c], colour: col }, [low]: { ...e[low], colour: col } }, 'twice', 'a column');
  const d = 'U' + one(['FL', 'BR'].includes(c.slice(1)) ? ['BL', 'FR'] : ['FL', 'BR']), dl = 'D' + d.slice(1), cu = 'U' + c.slice(1), cl = 'D' + c.slice(1); change({ [cu]: { ...e[cu], colour: e[d].colour }, [cl]: { ...e[cl], colour: e[d].colour }, [d]: { ...e[d], colour: e[cu].colour }, [dl]: { ...e[dl], colour: e[cu].colour } }, 'order', 'two columns');
  // one edge in another colour, or lying the other way: then a piece is there twice, or nothing lies so
  const g = one(EDGES), l = e[g]; change({ [g]: { ...l, colour: other(l.colour) } }, l.shape === 'long edge' ? 'long' : 'end', 'the colour of an edge');
  if (l.flat) { const t = refused({ ...e, [g]: { ...l, flat: ways(g, 'end edge').find(w => w !== l.flat) } }, 'edge', 'an end edge the other way'); assert(t.wrong.includes(g) && t.wrong.length === 2); }
  // two edges exchanged: every other way to lie for the two is tried; none may be taken
  const h = one(EDGES.filter(p => p !== g && (e[p].shape !== l.shape || e[p].colour !== l.colour))), m = e[h]; let could = 0;
  for (const u of ways(g, m.shape)) for (const v of ways(h, l.shape)) { const k = check({ ...e, [g]: { ...m, flat: u }, [h]: { ...l, flat: v } }); if (k.barrel) could++; else { assert(k.why); met[k.why] = (met[k.why] || 0) + 1; } } assert.equal(could, 0, 'two exchanged edges are taken');
  // a corner twisted alone is a real barrel: any corner can lie in any way
  const q = { ...e, [c]: { ...e[c], flat: one(ways(c, 'corner')) } }, k = check(q); assert(k.barrel, 'a twisted corner is refused'); assert.deepEqual(entered(k.barrel), q);
}
const never = Object.entries(WHY).filter(([, w]) => !met[typeof w === 'function' ? w('blue') : w]).map(([k]) => k); for (const [w, n] of Object.entries(met)) console.log(`${String(n).padStart(7)}  ${w}`);
console.log(`ok  ${N} barrels are found again in all 8 ways to hold them; each spoiled one is refused${never.length ? '. Never needed: ' + never : ''}`);
