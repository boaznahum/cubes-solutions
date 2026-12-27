// The buttons without a page: node player.mjs. No step is ever missed, however fast somebody taps.
import assert from 'node:assert';
import { Player } from '../src/player.js';
const wait = ms => new Promise(r => setTimeout(r, ms)), steps = Array(5).fill({ ms: 60 });
const made = () => { const seen = [], p = new Player({ steps, show: (i, f) => seen.push([i, f]) }); p.begin(); return { p, seen, whole: () => [...new Set(seen.filter(([, f]) => f === 1).map(([i]) => i))], parts: i => seen.filter(([k, f]) => k === i && f > 0 && f < 1).length }; };
{ const { p, whole, parts } = made(); await p.next(); assert.deepEqual([p.at, p.busy, whole()], [1, false, [0]]); assert(parts(0) > 2, 'the step is played, not jumped'); }
{ const { p, whole, parts } = made(); for (let i = 0; i < 9; i++) p.next(); while (p.busy) await wait(20); assert.deepEqual([p.at, p.end, whole()], [5, true, [0, 1, 2, 3, 4]]); for (const i of whole()) assert(parts(i) > 0, `step ${i} was jumped`); }
{ const { p, whole } = made(); p.next(); await wait(10); p.fast(); while (p.busy) await wait(20); assert.deepEqual([p.at, p.rush, whole()], [5, false, [0, 1, 2, 3, 4]]); }
{ const { p, seen } = made(); p.fast(); await wait(30); p.begin(); await wait(100); assert.deepEqual([p.at, p.busy, seen.at(-1)], [0, false, [0, 0]]); }
{ const { p } = made(); p.fast(); await wait(5); p.fast(); while (p.busy) await wait(20); assert.equal(p.at, 1); }
{ const time = async pace => { const { p } = made(); p.pace = pace; const t = performance.now(); await p.next(); return performance.now() - t; }; assert(await time('slow') > await time('fast') * 1.5); }
console.log('the buttons: ok');
