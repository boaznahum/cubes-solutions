// Step 3, the last corner: its own three leaves are all there, but each one place round. Which rows put them right and change nothing else?   node tools/polaris-cube/leaves_round.mjs ULB URF,DLF 7   (turns, twists, up to so many moves; the corner is DLF)
import { NAMES, START, apply, kept, leaves, moves } from './leaves_rl_try.mjs';
const [turns, twists, most] = [process.argv[2].split(','), process.argv[3].split(','), +process.argv[4]], all = moves(turns, twists), t = NAMES.indexOf('DLF'), found = { 1: [], 2: [] }; let n = 0;
const go = (s, row, left) => {
  if (row.length > 2 && kept(s)) { const l = leaves(s), here = l.flatMap((x, c) => (x.some((v, j) => v !== 3 * c + j) ? [c] : [])); if (here.length === 1 && here[0] === t) found[[1, 2].find(k => l[t][0] === 3 * t + k)].push(row.map(m => m.name)); }
  if (left) for (const m of all) { const last = row.at(-1); n++; if (last && m.corner === last.corner && m.kind === last.kind) continue; if (last && last.kind === 'twist' && m.kind === 'twist' && m.name < last.name) continue; go(apply(s, m.p), [...row, m], left - 1); }
};
go(START, [], most); for (const k of [1, 2]) { const l = found[k].sort((a, b) => a.length - b.length), short = l.filter(r => r.length === l[0]?.length); console.log(`one way round (${k}): ${l.length} rows, the shortest ${l[0]?.length ?? '-'} moves: ${short.slice(0, 8).map(r => r.join(' ')).join('  |  ')}`); }
// With twists of BOTH corners in the row (Boaz: "try again to use corner 2 and 3"): between two turns any twists of the two, so it goes much further
if (process.argv[5] === 'both') {
  const T = moves(turns, []), pairs = [[null, null]], w = moves([], twists); const by = c => [null, ...w.filter(m => m.corner === c)]; pairs.pop(); for (const a of by(twists[0])) for (const b of by(twists[1])) pairs.push([a, b].filter(Boolean)); const hit = { 1: [], 2: [] }; let m2 = 0;
  const run = (s, row, left) => { m2++; if (row.length && kept(s)) { const l = leaves(s), here = l.flatMap((x, c) => (x.some((v, j) => v !== 3 * c + j) ? [c] : [])); if (here.length === 1 && here[0] === t && twists.every(c => row.some(m => m.corner === c && m.kind === 'twist'))) hit[[1, 2].find(k => l[t][0] === 3 * t + k)].push(row.map(m => m.name)); }
    if (left) for (const k of T) for (const p of pairs) { if (left > 1 && !p.length) continue; run([k, ...p].reduce((s, m) => apply(s, m.p), s), [...row, k, ...p], left - 1); } };
  for (const p of pairs) run(p.reduce((s, m) => apply(s, m.p), START), [...p], 4); for (const k of [1, 2]) { const l = hit[k].sort((a, b) => a.length - b.length); console.log(`both corners, way ${k}: ${l.length} rows, the shortest ${l[0]?.length ?? '-'}: ${l.filter(r => r.length === l[0].length).slice(0, 12).map(r => r.join(' ')).join('  |  ')}`); } console.log(m2, 'tried, up to 4 turns');
}
console.log(`${n} tried; K is the turn round ULB (T in side version 5)`);
// Only with the move that the reader knows, K' r K (from 2 to 3), and small twists of 2 and 3 between: the shortest way, by the number of moves.   ... ULB URF,DLF 3 known
if (process.argv[5] === 'known') {
  const M = Object.fromEntries(all.map(m => [m.name, m.p])), steps = [["K' r K", 3.01], ["K' r' K", 3.01], ['r', 1], ["r'", 1], ['f', 1], ["f'", 1]].map(([row, cost]) => ({ row, cost, go: s => row.split(' ').reduce((s, n) => apply(s, M[n]), s) })), key = s => leaves(s).flat().join(), seen = new Map([[key(START), 0]]), open = [{ s: START, cost: 0, row: [] }], done = {};
  while (open.length) { open.sort((a, b) => a.cost - b.cost); const x = open.shift(), l = leaves(x.s), here = l.flatMap((y, c) => (y.some((v, j) => v !== 3 * c + j) ? [c] : [])); if (here.length === 1 && here[0] === t) { const k = [1, 2].find(k => l[t][0] === 3 * t + k); if (k) done[k] ??= x.row; }
    for (const m of steps) { const s = m.go(x.s), at = [...s.slice(0, 54)].join(), cost = x.cost + m.cost; if ((seen.get(at) ?? 1e9) <= cost) continue; seen.set(at, cost); open.push({ s, cost, row: [...x.row, m.row] }); } }
  console.log(`with K' r K alone: ${seen.size} states; `, JSON.stringify(Object.fromEntries(Object.entries(done).map(([k, r]) => [k, [r.join('  ·  '), `${r.join(' ').split(' ').length} moves`]]))));
}
