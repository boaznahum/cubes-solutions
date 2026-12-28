// The buttons of the cube without a page: node live.mjs. Every tap is played, undo goes all the way back, a scramble or a reset in the middle of a turn leaves nothing behind.
import assert from 'node:assert';
import { Live, mix } from '../src/live.js';
import { PIECES, solved, step } from '../src/cube.js';
const wait = ms => new Promise(r => setTimeout(r, ms)), OPEN = { kind: 'all', what: 60 }, CLOSE = { kind: 'all', what: -60 }, turn = what => ({ kind: what[0] === what[0].toUpperCase() ? 'turn' : 'twist', what });
const seeded = s => () => { s = Math.imul(s ^ s >>> 15, 1 | s); s ^= s + Math.imul(s ^ s >>> 7, 61 | s); return ((s ^ s >>> 14) >>> 0) / 2 ** 32; };
const same = (a, b, what) => { for (const q of PIECES) a[q].forEach((v, i) => assert(Math.abs(v - b[q][i]) < 1e-6, `${what}: ${q}`)); };
const made = (ms = 20) => { const seen = [], l = new Live({ ms: () => ms, show: p => seen.push(p) }); return { l, seen, rest: async () => { while (l.busy) await wait(5); } }; };
const after = list => list.reduce((c, s) => step(c, s).next, solved());
{ const { l } = made(); assert.equal(l.do(turn('URF')), false); assert.equal(l.do(CLOSE), false); assert.equal(l.undo(), false); assert.equal(l.busy, false); same(l.cube.pose, solved().pose, 'nothing happens in the cube shape'); }
{ const { l, seen, rest } = made(), list = [OPEN, ...mix(12, seeded(5))]; for (const s of list) assert(l.do(s)); assert.equal(l.do(OPEN), false); await rest();      // 13 taps at the same moment
  assert.deepEqual(l.done, list, 'a tap is missing'); same(l.cube.pose, after(list).pose, 'quick taps'); assert(seen.length > 13 * 2, 'a step was jumped');
  for (let i = 0; i < 20; i++) l.undo(); await rest(); same(l.cube.pose, solved().pose, 'all undone'); assert(!l.cube.open && !l.canUndo); }
{ const { l, rest } = made(); l.do(OPEN); l.do(turn('URF')); l.undo(); l.do(turn("ulb'")); l.undo(); l.undo(); assert.equal(l.can(OPEN), true); assert(l.do(OPEN)); await rest(); assert.equal(l.done.length, 7); same(l.cube.pose, after([OPEN]).pose, 'steps and undo mixed'); }
{ const { l, seen } = made(60); l.do(OPEN); l.do(turn('URF')); await wait(20); l.reset(); const n = seen.length; await wait(150); assert.equal(seen.length, n, 'the old turn goes on after a reset'); assert(!l.busy && !l.canUndo); same(l.cube.pose, solved().pose, 'reset'); assert(l.do(OPEN)); await l.idle; assert(l.cube.open); }
{ const { l, rest } = made(); const text = l.scramble(30, seeded(9)); assert.equal(l.state().moves, text); assert(!l.canUndo && l.cube.open); const was = l.cube.pose; l.do(turn('DLB')); l.do(CLOSE); l.undo(); l.undo(); await rest(); same(l.cube.pose, was, 'undo stops at the scramble'); assert.equal(text.split(' ').length, 30); assert(text !== made().l.scramble(30, seeded(10))); }
{ const { l, rest } = made(40), again = () => made().l, copy = k => JSON.parse(JSON.stringify(k)); l.scramble(30, seeded(3)); for (const s of [turn('URF'), turn("dlb'"), { kind: 'cube', what: 90 }, turn('ULB'), CLOSE]) l.do(s); l.undo(); l.do(turn('drf'));      // kept in the middle of a movement, written down and read again
  const k = copy(l.keep()), a = again(); assert(l.busy && a.open(k)); await rest(); same(a.cube.pose, l.cube.pose, 'kept'); assert.deepEqual([a.cube.whole, a.cube.open, a.keep()], [l.cube.whole, l.cube.open, k]); assert.equal(k.plan.length, 5);
  for (const c of [l, a]) while (c.undo()); await rest(); await a.idle; same(a.cube.pose, l.cube.pose, 'kept, then undone to the scramble'); assert(a.cube.open && !a.canUndo); assert.deepEqual(a.keep().from, k.from);
  for (const bad of [null, {}, 7, { from: [], plan: 'URF' }, { from: [], plan: ['URF'] }, { from: [], plan: [60, 60] }, { from: [60], plan: ['UUU'] }, { from: [60], plan: ['URf'] }, { from: [60], plan: ["URF''"] }, { from: [60], plan: [45] }, { from: [60, null], plan: [] }]) { const b = again(); assert.equal(b.open(bad), false, `taken: ${JSON.stringify(bad)}`); same(b.cube.pose, solved().pose, 'after a bad one'); assert(b.do(OPEN)); await b.idle; }
  const long = again(), many = Array.from({ length: 2000 }, (_, i) => (i % 3 ? 'URF' : 'dlb')), t = performance.now(); assert(long.open({ from: [60], plan: many })); console.log(`2000 steps are back in ${Math.round(performance.now() - t)} ms`); }
console.log("the cube's buttons: ok");
