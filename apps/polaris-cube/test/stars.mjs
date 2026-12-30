// Step 2 as Boaz planned it (#221), engine.js starsStep(), with real moves on all 360 arrangements of the stars, held in other ways, and with every star in place as the first one:   node test/stars.mjs [HOLDS 3]
// What must be true: solved with at most 4 times "the star moves"; the first star at most once, its opposite at most once, the last four at most twice; the stars that are called safe stay, and so does every corner; the star that goes home is at the back with its home on top (only white opposite its home: in front, its home at the back).
import { solved, step } from '../src/cube.js';
import { starsStep } from '../src/engine.js';
import { look } from '../src/see.js';
import { pieceAt } from '../src/script.js';
import { CORNERS, cap, nameOf } from '../src/cube.js';
import { OPEN, act } from '../src/way.js';
const FACES = [...'UDFBRL'], RUN = ["URF'", 'ULF', 'URF', "ULF'"].map(turn => act({ turn })), HALF = act({ hold: 'UB' }), WAYS = +(process.argv[2] || 3), wrong = new Map(), no = (t, x) => wrong.set(t, wrong.get(t) || x), HOLD = FACES.flatMap(u => FACES.map(f => u + f)).filter(h => { try { step(solved(), act({ hold: h })); return h[0] !== h[1] && Math.floor(FACES.indexOf(h[0]) / 2) !== Math.floor(FACES.indexOf(h[1]) / 2); } catch { return false; } });
const go = (c, l) => l.reduce((c, m) => step(c, m).next, c), run = c => go(c, [...RUN, HALF, ...RUN, HALF]);
/** Where each star belongs: the one colour that all four corners round a face have. */
const homes = c => { const see = look(c), piece = n => [...n].map(f => see[`${n}.${f}`]), colour = f => { const l = CORNERS.map(nameOf).filter(n => n.includes(f)).map(piece); return l[0].filter(x => l.every(p => p.includes(x))); }, own = Object.fromEntries(FACES.map(f => [f, colour(f)])); if (FACES.some(f => own[f].length !== 1)) no('a corner left its place'); return { home: Object.fromEntries(FACES.map(f => [f, FACES.find(g => own[g][0] === see[f])])), white: FACES.find(f => own[f][0] === 'W') }; };
const key = c => { const h = homes(c).home, own = Object.fromEntries(FACES.map(f => [pieceAt(c, h[f]), f])); return FACES.map(f => pieceAt(c, f)).join(); };
// all arrangements, from the solved cube, each with the cube held as at the start
const start = go(solved(), [OPEN]), all = new Map([[key(start), start]]), queue = [start];
while (queue.length) { const c = queue.shift(); for (const h of HOLD) { const held = step(c, act({ hold: h })).next, next = run(held), back = HOLD.map(x => step(next, act({ hold: x })).next).concat(next).find(x => x.whole.every((v, i) => Math.abs(v - start.whole[i]) < 1e-6)), k = key(back); if (!all.has(k)) { all.set(k, back); queue.push(back); } } }
const cases = {}; let most = 0, sum = 0, many = 0;
let n = 0; for (const c0 of all.values()) for (let w = 0; w < WAYS; w++) {
  const c1 = step(c0, act({ hold: HOLD[(n * 7 + w * 5) % HOLD.length] })).next, h1 = homes(c1), there = FACES.filter(f => h1.home[f] === f); n++;
  for (const f of there.length && there.length < 6 ? there : [null]) {      // every star in place as the first one; null: the engine's own choice
    let c = c1, first = f, runs = { first: 0, second: 0, last: 0 }, piece = f && pieceAt(c, f);
    for (let k = 0; ; k++) {
      const { home, white } = homes(c), hit = starsStep(home, first || piece ? { first: FACES.find(x => pieceAt(c, x) === piece) } : { white }); if (hit.do === 'done') break; if (hit.do !== 'case' || k > 5) { no(`no answer or no end: ${hit.do}`, key(c0)); break; }
      cases[hit.case] = (cases[hit.case] || 0) + 1; runs[hit.case.startsWith('first') ? 'first' : hit.case === 'second' ? 'second' : 'last']++;
      const keep = hit.safe.map(x => pieceAt(c, x)), star = hit.star && pieceAt(c, hit.star), turn = hit.acts.length === 11 ? act(hit.acts[0]) : null, held = turn ? step(c, turn).next : c, H = homes(held).home, at = p => FACES.find(x => pieceAt(held, x) === p);
      if (star) { if (hit.case === 'first-opposite' ? at(star) !== 'F' || H.F !== 'B' : at(star) !== 'B' || H.B !== 'U') no(`${hit.case}: the star isn't where it must be held`, key(c0)); }
      if (hit.case === 'last' && H.B !== 'U') no('last: the star at the back does not belong on top', key(c0)); if (keep.some(p => 'UFB'.includes(at(p)))) no(`${hit.case}: a safe star isn't at a safe place`, key(c0)); if (hit.case === 'second' && at(keep[0]) !== 'D') no('second: the first star is not at the bottom', key(c0));
      c = go(c, hit.acts.map(act)); const after = homes(c).home; if (star && after[FACES.find(x => pieceAt(c, x) === star)] !== FACES.find(x => pieceAt(c, x) === star)) no(`${hit.case}: the star did not come home`, key(c0));
      for (const p of keep) { const x = FACES.find(x => pieceAt(c, x) === p); if (after[x] !== x) no(`${hit.case}: a safe star moved`, key(c0)); }
      if (hit.case === 'none' && FACES.filter(x => after[x] === x).length !== 3) no('none: then not exactly one of the four is in place', key(c0)); if (!piece) piece = hit.case.startsWith('first') ? star : hit.mine && pieceAt(c, FACES.find(x => after[x] === x && pieceAt(c, x) === keep[0]));
    }
    const total = runs.first + runs.second + runs.last; most = Math.max(most, total); sum += total; many++; if (total > 4 || runs.first > 1 || runs.second > 1 || runs.last > 2) no(`too often: ${JSON.stringify(runs)}`, key(c0));
    if (FACES.some(x => homes(c).home[x] !== x)) no('not solved', key(c0));
  }
}
console.log(`${all.size} arrangements, ${HOLD.length} holds, ${many} solves: at most ${most} times the star moves, mean ${(sum / many).toFixed(2)}; ${JSON.stringify(cases)}`); if (all.size !== 360) no(`${all.size} arrangements, not 360`);
for (const [t, x] of wrong) console.log(`WRONG ${t}   ${x || ''}`); process.exit(wrong.size ? 1 : 0);
