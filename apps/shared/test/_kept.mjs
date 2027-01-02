// What a step has finished: does it stay finished in every later step, and does it keep its colours, never grey or pale (#232, Boaz, 30 December 2026)?
//   node apps/shared/test/_kept.mjs APP [N mixed cubes, 40; the bandaged one: its ready cubes]      Two have their own: apps/polaris-cube/test/steps_kept.mjs and apps/bandaged-3x3-tiles/test/kept.mjs (with same_solution.py)
// The place is looked at where a page ends and no row of moves is under way: inside a row pieces go away and come back. The last step of the 2x2, 3x3 and bandaged one breaks what is done until its end, and says so ("looks broken"): there only the end counts. The colours: on every page. Not looked at: a part that lights up alone while it is said (bandaged, "What is left", #80).
import fs from 'node:fs';
const [app, many] = process.argv.slice(2), at = f => new URL(`../../${app}/${f}`, import.meta.url), use = f => import(at(f)), read = f => fs.readFileSync(new URL('../../../guides/' + f, import.meta.url), 'utf8');
let seed = 11; const rnd = n => { let t = seed = seed + 0x6D2B79F5 | 0; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return Math.floor(((t ^ t >>> 14) >>> 0) / 4294967296 * n); }, pick = l => l[rnd(l.length)], N = +many || 40;
const mixed = (C, moves) => { const c = new C.Cube(C.SOLVED); for (let i = 0; i < 40; i++) c.turn(pick(moves)); return c; };

/** parts, in the order of the guide: {name, stage: the last stage that works on it, mine(piece, colour, square, cube): is this square part of it, right(cube): is it finished}. free: the last stage, which breaks things until its end.
 *  runs(): [name, steps, ways of asking: grey(step, cube, square)] */
const same = l => l.every(x => x === l[0]);
/** Every square of these pieces has the colour of the centre on its face; also with the last layer turned: it is turned to look at it. */
const APPS = {
  'beginner-3x3': async () => {
    const C = await use('src/cube.js'), G = await use('src/guide.js'), { simple } = await use('src/simple.js'), { cases } = (await use('src/page.js')).readPage(read('beginner-3x3/index.html'));
    const home = mine => c => C.PLACES.every(p => { const n = c.piece(p); return [...p].every(f => !mine(n, c.see(p, f)) || c.see(p, f) === c.see(f, f)); }), edge = n => n.length === 2;
    const part = (name, stage, mine) => ({ name, stage, mine, right: home(mine) });
    return { C, free: 'twist', parts: [part('the white cross', 'cross', n => edge(n) && n.includes('W')), part('the white corners', 'corners', n => !edge(n) && n.includes('W')), part('the second layer', 'middle', n => edge(n) && !/[WY]/.test(n)), part('yellow on the cross', 'up', (n, k) => edge(n) && k === 'Y'), part('the yellow cross', 'sides', n => edge(n) && n.includes('Y')),
      { name: 'the corners in their places', stage: 'places', mine: n => !edge(n), right: c => C.PLACES.filter(p => p.length === 3).every(p => c.piece(p) === [...p].map(f => c.see(f, f)).sort().join('')) }],
    last: [['Y', ['up', 'sides', 'places']]], *runs() { for (let i = 0; i < N; i++) { const c = mixed(C, ['R', 'U', 'F', 'L', 'D', 'B', 'x', 'y']); for (const way of ['beginner', 'advanced']) yield [`cube ${i + 1}, ${way}`, G.script(c, way === 'beginner' ? simple(cases) : cases, way, { base: 'W' })]; } },
      grey: (s, c, p, id) => { const m = G.matters(s); return !!m && !m(c.piece(p), c.colours[id], id); } };
  },
  '2x2': async () => {
    const C = await use('src/cube.js'), G = await use('src/guide.js'), { CASES } = await use('test/solve.mjs');
    return { C, free: 'twist', parts: [{ name: 'the white layer', stage: 'next', mine: n => n.includes('W'), right: c => G.down(c) !== null },
      { name: 'the corners in their places', stage: 'places', mine: () => true, right: c => { const d = c.copy().turn(G.down(c) || ''); return G.down(c) !== null && ['', 'U', 'U2', "U'"].some(m => { const e = d.copy().turn(m); return ['UFR', 'UFL', 'UBR', 'UBL'].every(p => e.piece(p).replace('Y', '') === e.piece('D' + p.slice(1)).replace('W', '')); }); } }],
    *runs() { for (let i = 0; i < N; i++) { const c = mixed(C, ['R', 'U', 'F', 'x', 'y']); for (const way of ['beginner', 'advanced']) yield [`cube ${i + 1}, ${way}`, G.script(c, CASES, way)]; } },
      grey: (s, c, p, id) => { const m = G.matters(s); return !!m && !m(c.piece(p), c.colours[id], id); } };
  },
  '2x2x3': async () => {
    const C = await use('src/cube.js'), G = await use('src/guide.js'), { CASES } = await use('test/solve.mjs'), ordered = (c, l) => [...'FRBL'].every(f => same(C.CORNERS.filter(p => p[0] === l && p.includes(f)).map(p => c.see(p, f)))), one = (c, l) => same(C.CORNERS.filter(p => p[0] === l).map(p => c.see(p, l)));
    return { C, free: 'middle', parts: [{ name: 'four whites on one face', stage: 'white', mine: (n, k) => k === 'W', right: c => one(c, 'U') && one(c, 'D') }, { name: 'the first layer', stage: 'first', mine: n => n.includes('W'), right: c => G.down(c) !== null }, { name: 'the corners of both layers', stage: 'last', mine: n => n.length === 3, right: c => G.down(c) !== null && ordered(c, 'U') && ordered(c, 'D') }],
    *runs() { for (let i = 0; i < N; i++) { const c = mixed(C, ['U', 'D', 'E', 'R2', 'F2', 'y']); for (const way of ['beginner', 'advanced']) yield [`cube ${i + 1}, ${way}`, G.script(c, CASES, way)]; } },
      grey: (s, c, p, id) => { const m = G.matters(s); return !!m && !m(c.piece(p), c.colours[id], id); } };
  },
  skewb: async () => {
    const C = await use('src/cube.js'), G = await use('src/guide.js'), { cases } = (await use('src/page.js')).readPage(read('skewb/index.html')), face = (c, k) => [...C.FACES].find(f => c.see(f, f) === k), corners = f => C.CORNERS.filter(p => p.includes(f)), OTHER = { U: 'D', D: 'U', F: 'B', B: 'F', R: 'L', L: 'R' };
    return { C, parts: [{ name: 'the white face', stage: 'white', mine: n => n.includes('W'), right: c => { const w = face(c, 'W'); return corners(w).every(p => c.see(p, w) === 'W') && [...C.FACES].filter(f => f !== w && f !== OTHER[w]).every(f => same(corners(w).filter(p => p.includes(f)).map(p => c.see(p, f)))); } },
      { name: 'the yellow corners', stage: 'yellow', mine: n => n.length > 1, right: c => { const y = OTHER[face(c, 'W')]; return corners(y).every(p => c.see(p, y) === 'Y'); } }, { name: 'the yellow centre', stage: 'top', mine: n => 'WY'.includes(n), right: c => face(c, 'Y') === OTHER[face(c, 'W')] }],
    *runs() { for (let i = 0; i < N; i++) { const c = mixed(C, ['R', "R'", 'L', "L'", 'y', 'side']); for (const way of ['beginner', 'advanced']) yield [`Skewb ${i + 1}, ${way}`, G.script(c, cases, way)]; } },
      grey: (s, c, p, id) => { const m = G.matters(s); return !!m && !m(c.piece(p), c.colours[id], id); } };
  },
  'bandaged-5x5-step2': async () => {
    const C = await use('src/cube.js'), G = await use('src/guide.js'), P = await use('src/page.js'), { isPale } = await use('src/guide5.js'), { pale6 } = await use('src/guide6.js'), { ready } = await use('src/bank.js'), page = read('bandaged-5x5/index.html'), { cases } = P.readPage(page), later = P.readLater(page, JSON.parse(read('bandaged-5x5/algs.json')), read('beginner-3x3/index.html'));
    const has = (c, id, k) => C.pieceOf(id).some(x => c.colours[x] === k), fits = (c, id) => c.colours[id] === c.colours[id[0] + '33'], small = id => ['x', 't'].includes(C.kind(id)), wing = id => C.kind(id) === 'wing';
    const part = (name, stage, mine) => ({ name, stage, mine: (n, k, id, c, long) => mine(c, id, long || c.long()), right: c => { const long = c.long(); return C.CELLS.every(id => !mine(c, id, long) || fits(c, id)); } });
    const turnY = c => ['', 'z2', 'x', "x'", 'z', "z'"].map(m => c.copy().turn(m)).find(d => d.colours.U33 === 'Y');
    return { C, all: true, free: 'twist', last: [['Y', ['part4']], ['W', ['up', 'sides', 'places', 'side', 'white', 'centres']]],      // the layer that such a step turns, to look at it or to bring something
      place: s => (s.part === 5 || s.part === 6 || s.part === 1) && s.place && s.place.stage || (s.part ? 'part' + s.part : 'part2'), parts: [
      { name: 'the yellow layer of the 3x3', stage: 'corners1', mine: (n, k, id, c) => C.big(id) && has(c, id, 'Y'), right: c => C.yellowLayer(turnY(c)) }, part('the long tiles', 'part3', (c, id, long) => !!long[id]), part('the yellow side', 'part4', (c, id) => has(c, id, 'Y')),
      part('the second layer', 'middle', (c, id) => C.big(id) && !has(c, id, 'W')), part('white on the cross', 'up', (c, id) => C.big(id) && C.kind(id) !== 'corner' && c.colours[id] === 'W'), part('the white cross', 'sides', (c, id) => C.big(id) && C.kind(id) !== 'corner'), part('the big 3x3', 'twist', (c, id) => C.big(id)),
      part('the side edges', 'side', (c, id) => wing(id) && !has(c, id, 'W')), part('the white edges', 'white', (c, id) => wing(id))],
    *runs() { for (const k of JSON.parse(fs.readFileSync(at('cubes.json')))) for (const way of ['learn', 'quick']) yield [`${k.name}, ${way}`, G.script(ready(k), cases, way, 'bank', later)]; },
      grey: (s, c, p, id, long) => ['side', 'white'].includes(s.pale) ? pale6(c, id, s.pale, long) : isPale(c, id, s.pale, long) };
  },
};
const { C, parts, free, last, place = s => s.stage, runs, grey, all } = await APPS[app](), told = new Map(), tell = (t, where) => { const k = told.get(t) || [0, where]; k[0]++; told.set(t, k); };
const LAST = last && ['', ...[...'UDFBRL'].flatMap(f => (all ? [f + 'w', f] : [f]).flatMap(l => [l, l + '2', l + "'"]))];
/** Finished, also when the last layer is still turned. */
const right = (p, c, stage) => p.right(c) || !!last && last.some(([k, stages]) => stages.includes(stage) && LAST.some(m => { const f = m[0]; if (!f || c.colours[f + (all ? '33' : '22')] !== k) return false; try { return p.right(c.copy().turn(m)); } catch { return false; } }));
let pages = 0, looked = 0, squares = 0; const ends = {};
for (const [name, steps] of runs()) {
  const done = []; let before = null;
  steps.forEach((s, i) => {
    const stage = place(s), next = steps[i + 1], row = next && next.at > 0 || s.sequence && s.at < s.sequence.length - 1 || /^(\d) of (?!\1)\d$/.test(s.sum || '') || (s.lines || []).some(l => /^Part (\d) of (?!\1)\d$/.test(l.text || '')); pages++;
    // the colours: at the start and the end of the page
    const long = all && s.cube.long(), places = all ? C.CELLS.map(id => [id, [id]]) : C.PLACES.map(p => [p, C.squares(p)]);
    for (const p of done) for (const [q, ids] of places) for (const id of ids) { const n = all ? null : s.cube.piece(q); if (!p.mine(n, s.cube.colours[id], id, s.cube, long)) continue; squares++; if (grey(s, s.cube, q, id, long)) tell(`${stage}: ${p.name} without its colours`, `${name}, page ${i + 1}, ${s.title}, ${id}`); }
    if (!row && !(stage === free && next && place(next) === free)) for (const p of done) { looked++; if (!right(p, s.after, stage)) tell(`${stage}: ${p.name} is not finished any more`, `${name}, page ${i + 1}, ${s.title}`); }
    if (stage !== before) before = stage;
    // finished: its stage is over
    for (const p of parts) if (p.stage === stage && !done.includes(p) && (!next || place(next) !== stage)) { if (steps.slice(i + 1).some(x => place(x) === stage)) continue; if (right(p, s.after, stage)) { done.push(p); ends[p.name] = (ends[p.name] || 0) + 1; } else tell(`${p.name} is not finished at the end of its step`, `${name}, page ${i + 1}, ${s.title}`); }
  });
}
for (const [t, [n, where]] of told) console.log(`WRONG ${n} times: ${t} (${where})`);
const never = parts.filter(p => !ends[p.name]).map(p => p.name); if (never.length) console.log('WRONG: never finished here: ' + never.join(', '));
console.log(`${told.size || never.length ? 'WRONG' : 'ok'}: ${app}, ${pages} pages, ${looked} looks at a finished part, ${squares} squares of finished parts looked at for their colour; ${Object.entries(ends).map(([k, n]) => `${k} ${n}`).join(', ')}`);
process.exit(told.size || never.length ? 1 : 0);
