// The solution (src/engine.js, with the cases of the guide's page) against EVERY 2x2x3 there is: 241,920 positions, both ways, and a referee after every case.
//   node test/stress.mjs            all of them, about half a minute
//   node test/stress.mjs broken     spoiled pages and spoiled engines: each one must be found
// The referee doesn't use engine.js: it counts whites, pairs and pieces that fit by itself, and knows what the guide promises for each case: what it is for, and what there is after it.
import fs from 'node:fs';
import os from 'node:os';
import { Worker, isMainThread, parentPort, workerData } from 'node:worker_threads';
import { CELLS, Cube, MIDDLES, SOLVED, carry, square } from '../src/cube.js';
import { HOMES, PAIRS, RING, SPOTS, legal } from '../src/legal.js';
import { readPage } from '../src/page.js';

const N = CELLS.length, IX = Object.fromEntries(CELLS.map((id, i) => [id, i])), FROM = {}, WHOLE = /^[xyz]/;
const from = m => FROM[m] ??= (() => { const t = carry(m), f = Array(N); for (const id of CELLS) f[IX[t[id]]] = IX[id]; return f; })();
const turn = (c, m) => { const f = from(m), o = Array(N); for (let i = 0; i < N; i++) o[i] = c[f[i]]; return o; };
const SQ = {}; for (const p of ['UFR', 'UBR', 'UBL', 'UFL', 'DFR', 'DBR', 'DBL', 'DFL', ...MIDDLES]) for (const f of p) SQ[p + f] = IX[square(p, f)];
const on = (c, at, f) => c[SQ[at + f]];

// ---- the referee's eyes
const CIRCLE = ['FR', 'BR', 'BL', 'FL'], SIDE = [['F', 'FL', 'FR'], ['R', 'FR', 'BR'], ['B', 'BR', 'BL'], ['L', 'BL', 'FL']];
const whites = (c, l) => CIRCLE.filter(p => on(c, l + p, l) === 'W').length, pairs = (c, l) => SIDE.filter(([f, a, b]) => on(c, l + a, f) === on(c, l + b, f)).map(([f]) => f).join('');
const fits = c => CIRCLE.filter(p => [...p].every(f => on(c, p, f) === on(c, 'U' + p, f) && on(c, p, f) === on(c, 'D' + p, f))).join(' ');
const match = c => CIRCLE.every(p => [...p].every(f => on(c, 'U' + p, f) === on(c, 'D' + p, f))), some = c => ['', 'E', 'E2', "E'"].some(m => fits(m ? turn(c, m) : c));
const W = (c, ...l) => l.every(p => on(c, p, p[0]) === 'W'), together = (c, l) => CIRCLE.some((p, i) => W(c, l + p, l + CIRCLE[(i + 1) % 4])) && whites(c, l) === 2;
/** What the page says: [when this case is, what there is after it]. */
const SAYS = {
  '1 over': [c => whites(c, 'U') < 2, c => whites(c, 'U') > 2],
  '1 side/side': [c => whites(c, 'U') === 2 && W(c, 'UFL', 'UBL', 'DFR', 'DBR'), c => whites(c, 'U') === 4],
  '1 side/across': [c => whites(c, 'U') === 2 && W(c, 'UFL', 'UBL') && !together(c, 'D'), c => whites(c, 'U') === 3],
  '1 across/side': [c => whites(c, 'U') === 2 && !together(c, 'U') && W(c, 'DFR', 'DBR'), c => whites(c, 'U') === 3],
  '1 across/across': [c => whites(c, 'U') === 2 && !together(c, 'U') && CIRCLE.every(p => W(c, 'U' + p) === W(c, 'D' + p)), c => together(c, 'U') && together(c, 'D')],
  '1 three': [c => whites(c, 'U') === 3 && !W(c, 'UFR') && W(c, 'DFL'), c => whites(c, 'U') === 4],
  '2 one pair': [c => pairs(c, 'U') === 'L', c => pairs(c, 'U') === 'FRBL'], '2 no pair': [c => pairs(c, 'U') === '', c => pairs(c, 'U').length === 1], 'adv across': [c => pairs(c, 'U') === '', c => pairs(c, 'U') === 'FRBL'],
  '3 two side': [c => fits(c) === 'BL FL', c => fits(c) === 'FR BR BL FL'], '3 two across': [c => fits(c) === 'FR BL', c => fits(c) === 'FR BR BL FL'],
  '3 one': [c => fits(c) === 'BL', c => fits(c).split(' ').length === 2], 'adv circle': [c => fits(c) === 'BL', c => ['BL', 'FR BR BL FL'].includes(fits(c))], '3 none': [c => !some(c), some],
};
/** What every moment of a step must keep, once the step before is done. */
const KEEPS = { white: () => true, first: c => whites(c, 'U') === 4, last: c => whites(c, 'U') === 4 || whites(c, 'D') === 4 && pairs(c, 'D') === 'FRBL', middle: c => whites(c, 'D') === 4 && pairs(c, 'D') === 'FRBL' && pairs(c, 'U') === 'FRBL' };

/** One cube from the start to the end: {turns, used}, or an error with its reason. */
function solve(engine, cases, c, way) {
  let turns = 0; const used = new Set(), see = (at, f) => c[SQ[at + f]], many = {};
  for (const step of engine.STEPS) for (let n = 0; ; n++) {
    if (n > 20) throw new Error(`no end in ${step}`); if (!KEEPS[step](c)) throw new Error(`${step}: what was done is broken`);
    const a = engine.next(step, cases, see, way); if (a.do === 'none') throw new Error(`no answer in ${step}`); if (a.do === 'done') break;
    if (a.do !== 'case' && a.moves.length !== 1) throw new Error(`${step}: ${a.do} with ${a.moves.length} moves`);
    if (a.do === 'hold' && !/^y|^z2$/.test(a.moves[0]) || a.do === 'set' && !/^[UDE]/.test(a.moves[0])) throw new Error(`${step}: ${a.do} ${a.moves[0]}`);
    const says = a.rule && SAYS[a.rule.case]; if (says && !says[0](c)) throw new Error(`${a.rule.case}: not this case`);
    for (const m of a.moves) { c = turn(c, m); if (!WHOLE.test(m)) turns++; }
    if (a.find && !fits(c) || a.match && !match(c)) throw new Error(`${step}: ${a.moves[0]} is not the turn that was meant`);
    if (says) { if (!says[1](c)) throw new Error(`${a.rule.case}: not what the page promises`); used.add(a.rule.case); many[a.rule.case[0]] = (many[a.rule.case[0]] || 0) + 1; }
  }
  for (let i = 0; i < N; i++) if (c[i] !== c[IX[CELLS[i][0] + '11']]) throw new Error('not solved at the end');
  if (c[IX.U11] !== 'Y') throw new Error('yellow is not on top at the end');
  return { turns, used, many };
}

// ---- all positions: 8! orders of the corners, 3! of the middle pieces; the middle piece at the front left is always the same one, in the same way
const perms = l => (l.length ? l.flatMap((x, i) => perms([...l.slice(0, i), ...l.slice(i + 1)]).map(p => [x, ...p])) : [[]]);
export function* positions(first) {
  for (const mid of perms([0, 1, 2])) {
    const base = Array(N); [...mid, 3].forEach((home, k) => { const back = (home + k) % 2; RING[k].forEach((id, i) => { base[IX[id]] = PAIRS[home][back ? 1 - i : i]; }); });
    for (const rest of perms([0, 1, 2, 3, 4, 5, 6, 7].filter(h => h !== first))) { const c = [...base]; [first, ...rest].forEach((h, s) => SPOTS[s].forEach((id, i) => { c[IX[id]] = HOMES[h][i]; })); yield c; }
  }
}
const WAYS = ['beginner', 'advanced'], MODULE = process.env.ENGINE || '../src/engine.js', HTML = fs.readFileSync(new URL('../../../guides/2x2x3/index.html', import.meta.url), 'utf8');

if (!isMainThread) {
  const engine = await import(MODULE), { cases } = readPage(HTML);
  for (const first of workerData) {
    const out = { n: 0, bad: [], ways: WAYS.map(() => ({ sum: 0, most: 0, used: {}, many: {} })) }; let k = 0;
    for (const c of positions(first)) {
      out.n++; if (!(k++ % 97)) { const l = legal(Object.fromEntries(CELLS.map((id, i) => [id, c[i]]))); if (!l.ok) out.bad.push(`legal(): ${l.why}`); }
      WAYS.forEach((way, w) => { try { const r = solve(engine, cases, c, way), o = out.ways[w]; o.sum += r.turns; o.most = Math.max(o.most, r.turns); for (const u of r.used) o.used[u] = (o.used[u] || 0) + 1; for (const s in r.many) o.many[s] = Math.max(o.many[s] || 0, r.many[s]); } catch (e) { if (out.bad.length < 5) out.bad.push(`${way} ${c.join('')}: ${e.message}`); } });
    }
    parentPort.postMessage(out);
  }
} else if (process.argv[2] === 'broken') {
  // every 40th position is enough to find each of them
  const good = fs.readFileSync(new URL('../src/engine.js', import.meta.url), 'utf8'), few = []; let k = 0; for (const first of [0, 5]) for (const c of positions(first)) if (!(k++ % 40)) few.push(c);
  const count = (engine, cases) => { const why = {}; for (const c of few) for (const way of WAYS) try { solve(engine, cases, c, way); } catch (e) { why[e.message] = (why[e.message] || 0) + 1; } return why; };
  let missed = 0; const tell = (what, why) => { const l = Object.entries(why).sort((a, b) => b[1] - a[1]); if (!l.length) missed++; console.log(`${l.length ? 'found    ' : 'NOT FOUND'} ${what}${l.length ? `: ${l[0][1]} times "${l[0][0]}"` : ''}`); };
  const engine = await import('../src/engine.js'), { cases } = readPage(HTML); if (Object.keys(count(engine, cases)).length) { console.log('the good page fails'); process.exit(1); }
  for (const c of cases) {
    const other = (what, moves) => tell(`page: ${c.case} ${what}`, count(engine, cases.map(o => (o === c ? { ...c, moves } : o))));
    if (c.moves.length > 1) other('without its last move', c.moves.slice(0, -1)); other('with one more U', [...c.moves, 'U2', 'F2']); const i = c.moves.findIndex(m => /^[UD]/.test(m)); if (i >= 0) other('with a turn the other way', c.moves.map((m, j) => (j === i ? { U: "U'", "U'": 'U', U2: 'U', D: "D'", "D'": 'D' }[m] : m)));
    tell(`page: no ${c.case}`, count(engine, cases.filter(o => o !== c)));
  }
  const SPOILS = [['three: the white one place too far', "set('D', 3 - lows[0], now)", "set('D', 2 - lows[0], now)"], ['two: held on the right', 'a !== 2) return hold(a - 2, now)', 'a !== 0) return hold(a, now)'], ['two at the bottom: not turned', 'if (b) return', 'if (b === 9) return'], ['across: the bottom is never turned', "tops[0] !== lows[0]) return", 'false) return'],
    ['the pair in front', "pairs[0] === 'L' ?", "pairs[0] === 'F' ?"], ['three pairs are enough', 'pairs.length === 4) return', 'pairs.length >= 1) return'], ['the top is not turned', 'if (n) return set', 'if (n === 9) return set'], ['one right colour is enough', '[0, 1].every(s =>', '[0].every(s =>'],
    ['the middle layer is turned the other way', "set('E', m,", "set('E', -m,"], ['one that fits, at the front right', 'fits[0] !== 2 ?', 'fits[0] !== 0 ?'], ['two across, not turned', 'return fits[0] ?', 'return fits[0] === 9 ?'], ['the cube is never turned over', "over: true, moves: ['z2']", "over: true, moves: ['y2']"]];
  for (const [what, a, b] of SPOILS) { if (!good.includes(a)) { missed++; console.log(`NOT FOUND the text of: ${what}`); continue; } const f = new URL(`./.spoiled-${process.pid}.mjs`, import.meta.url); fs.writeFileSync(f, good.replace(a, b)); try { tell(`engine: ${what}`, count(await import(`${f}?${Math.random()}`), cases)); } finally { fs.unlinkSync(f); } }
  console.log(missed ? `${missed} not found` : 'all found'); process.exit(missed ? 1 : 0);
} else {
  const jobs = [0, 1, 2, 3, 4, 5, 6, 7], cores = Math.min(8, os.cpus().length), t0 = Date.now(), all = [];
  await Promise.all(Array.from({ length: cores }, (_, i) => new Promise((ok, no) => { const w = new Worker(new URL(import.meta.url), { workerData: jobs.filter(j => j % cores === i) }); w.on('message', m => all.push(m)); w.on('error', no); w.on('exit', ok); })));
  const n = all.reduce((s, a) => s + a.n, 0), bad = all.flatMap(a => a.bad); console.log(`${n} positions, ${bad.length ? 'WITH FAULTS' : 'all solved'}, both ways, ${((Date.now() - t0) / 1000).toFixed(0)} s`);
  WAYS.forEach((way, w) => { const o = all.map(a => a.ways[w]), used = {}, many = {}; for (const a of o) { for (const u in a.used) used[u] = (used[u] || 0) + a.used[u]; for (const s in a.many) many[s] = Math.max(many[s] || 0, a.many[s]); } console.log(`${way}: ${(o.reduce((s, a) => s + a.sum, 0) / n).toFixed(1)} turns on average, ${Math.max(...o.map(a => a.most))} at most | positions with each case: ${Object.keys(used).sort().map(u => `${u} ${used[u]}`).join(', ')} | most cases in step ${Object.entries(many).map(([s, k]) => `${s}: ${k}`).join(', ')}`); });
  bad.slice(0, 10).forEach(b => console.log('FAILED', b)); if (n !== 241920) console.log('NOT ALL POSITIONS'); process.exit(bad.length || n !== 241920 ? 1 : 0);
}
