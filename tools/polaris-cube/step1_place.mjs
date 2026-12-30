// Step 1 (the corners): which corner can be the working place? For every order of the corners that half turns can make, and every first white corner: where is the next corner, and which one half turn brings it, without moving the ones that are done? (#227)
//   node tools/polaris-cube/step1_place.mjs
import { CORNERS, cap, nameOf, solved, step } from '../../apps/polaris-cube/src/cube.js';
import { OPEN } from '../../apps/polaris-cube/src/way.js';
const names = CORNERS.map(nameOf), open = step(solved(), OPEN).next, places = c => Object.fromEntries(Object.keys(c.pose).filter(q => q.startsWith('corner')).map(q => [nameOf(cap(open.pose[q], q)), nameOf(cap(c.pose[q], q))]));
const after = (kind, what) => places(step(open, { kind, what }).next), TURN = Object.fromEntries(names.flatMap(n => [n, n + "'"]).map(t => [t, after('turn', t)]));
const all = new Map(), first = Object.fromEntries(names.map(n => [n, n])), key = p => names.map(n => p[n]).join(), list = [first]; all.set(key(first), first);      // {piece: place}
for (let i = 0; i < list.length; i++) for (const t of Object.values(TURN)) { const p = Object.fromEntries(names.map(n => [n, t[list[i][n]]])); if (!all.has(key(p))) { all.set(key(p), p); list.push(p); } }
const RING = ['DLF', 'DRF', 'DRB', 'DLB'], TOP = { DLF: 'ULF', DRF: 'URF', DRB: 'URB', DLB: 'ULB' }, spin = (n, k) => RING.includes(n) ? RING[(RING.indexOf(n) + k + 4) % 4] : TOP[RING[(RING.indexOf(RING.find(x => TOP[x] === n)) + k + 4) % 4]];
const HOLD = [after('hold', 'UR'), after('hold', 'FD')], ways = [first], had = new Set([key(first)]);      // the 24 ways to hold the puzzle
for (let i = 0; i < ways.length; i++) for (const h of HOLD) { const p = Object.fromEntries(names.map(n => [n, h[ways[i][n]]])); if (!had.has(key(p))) { had.add(key(p)); ways.push(p); } }
const kept = new Map(list.flatMap(p => ways.map(w => { const q = Object.fromEntries(names.map(n => [n, w[p[n]]])); return [key(q), q]; }))), starts = [...kept.values()], sameCube = p => ways.map(w => names.map(n => w[p[n]]).join()).sort()[0], ids = new Map(starts.map(p => [p, sameCube(p)]));
console.log(`${list.length} orders of the corners by half turns, ${ways.length} ways to hold the puzzle, ${starts.length} in all`);
for (const [target, by, way] of [['DRF', 'URF', -1], ['DLF', 'ULF', 1], ['DRF', 'ULB', -1], ['DLF', 'ULB', 1]]) {      // way: the whole puzzle goes so round after each corner
  const from = {}, bad = {}, good = new Set(), seen = new Set(); let turns = 0, n = 0;
  for (const start of starts) for (let k = 0; k < 4; k++) {      // the first corner: any white one; only the orders in which it is at the target after turning the whole puzzle
    const white = [0, 1, 2, 3].map(i => RING[(k + (way < 0 ? i : -i) + 8) % 4]); if (start[white[0]] !== target) continue; let p = { ...start }, ok = true; n++; const id = ids.get(start); seen.add(id);
    for (const next of white.slice(1)) {
      p = Object.fromEntries(names.map(x => [x, spin(p[x], way)])); const at = p[next]; if (at === target) { from.there = (from.there || 0) + 1; continue; }
      const t = [by, by + "'"].find(t => TURN[t][at] === target); if (!t) { bad[at] = (bad[at] || 0) + 1; ok = false; break; } from[`${at} with ${t}`] = (from[`${at} with ${t}`] || 0) + 1; turns++;
      const done = white.slice(0, white.indexOf(next)); if (done.some(w => TURN[t][p[w]] !== p[w])) bad[`moves a done one`] = 1; p = Object.fromEntries(names.map(x => [x, TURN[t][p[x]]]));
    }
    if (ok) good.add(id);
    if (ok && new Set(names.map(x => RING.includes(x) === RING.includes(p[x]))).size !== 1) bad['not all whites below'] = 1;
  }
  console.log(`target ${target}, turning round ${by}:`, `${n} starts, turns each ${(turns / n).toFixed(2)};`, JSON.stringify(from), Object.keys(bad).length ? `one half turn is not enough when the next corner is at ${JSON.stringify(bad)}` : 'always works', `; mixed cubes with a first corner that works: ${good.size} of ${seen.size}`);
}
