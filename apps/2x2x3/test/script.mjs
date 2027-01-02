// The steps for the reader, for random cubes in both ways:   node test/script.mjs [N, 400 if left out]      one cube's steps as text: test/show.mjs
// Do they lead to the solved cube? Is every sentence true on the cube as it is then, are the outlines and arrows where the words say, and is every sentence there in Hebrew? A sentence that this test doesn't know is WRONG.
import { CELLS, CORNERS, Cube, MIDDLES, SOLVED, square } from '../src/cube.js';
import { carried } from '../src/draw.js';
import { drawn } from '../src/arrows.js';
import { NAMES } from '../src/legal.js';
import { SAY, down, history, script } from '../src/guide.js';
import { he } from '../src/he.js';
import { change, first, made, starts } from '../src/way.js';
import { ready } from '../src/bank.js';
import { fits, matched } from '../src/signs.js';
import { readFileSync } from 'fs';
import { CASES, scramble } from './solve.mjs';
const N = +(process.argv[2] || 400), bad = {}, heard = new Set(), wrong = (t, where) => { bad[t] = bad[t] || [0, where]; bad[t][0]++; }, LETTER = Object.fromEntries(Object.entries(NAMES).map(([k, v]) => [v, k]));
const cols = c => CELLS.map(id => c.colours[id]).join(''), text = a => (typeof a === 'string' ? a : a.say), S = ['FR', 'BR', 'BL', 'FL'], up = c => S.filter(p => c.see('U' + p, 'U') === 'W'), low = c => S.filter(p => c.see('D' + p, 'D') === 'W');
const pair = (c, f, l = 'U') => { const [a, b] = S.filter(p => p.includes(f)).map(p => c.see(l + p, f)); return a === b; }, pairs = c => [...'FRBL'].filter(f => pair(c, f)), side = l => l.length === 2 && [...l[0]].some(f => l[1].includes(f)), across = l => l.length === 2 && !side(l), order = (c, l) => [...'FRBL'].every(f => pair(c, f, l));
const fit = c => S.filter(p => fits(c, p)), pinkAt = (m, ids) => [...m.filter(x => x.colour === 'orange').flatMap(x => x.ids || [x.at])].sort().join() === [...ids].sort().join(), cyanAt = (m, ids) => [...m.filter(x => x.colour === 'cyan').flatMap(x => x.ids)].sort().join() === [...ids].sort().join();
const tops = (c, l) => l.map(p => square('U' + p, 'U')), lows = l => l.map(p => square('D' + p, 'D')), top2 = f => S.filter(p => p.includes(f)).map(p => square('U' + p, f)), swapped = (a, b, l) => MIDDLES.filter(p => a.piece(p) !== b.piece(p)).sort().join() === [...l].sort().join();
const wy = (c, n) => up(c).length === n, turned = (c, s) => c.copy().turn(s.turn.join(' ')), layer = (c, k) => CORNERS.filter(p => p[0] === 'U').every(p => c.see(p, 'U') === k);
/** What a sentence says, against the cube c at that moment, the outlines m, the page s and the cube e at its end. */
const TRUE = {
  [SAY.ready]: c => c.solved(), [SAY.from]: c => down(c) !== null, [SAY.ready3]: c => order(c, 'U') && order(c, 'D') && layer(c, 'Y'),
  [SAY.over.white]: c => wy(c, 4), [SAY.already.white]: c => wy(c, 4), [SAY.over.first]: c => wy(c, 4) && order(c, 'U'), [SAY.already.first]: c => wy(c, 4) && order(c, 'U'), [SAY.over.last]: c => order(c, 'U') && order(c, 'D') && layer(c, 'Y'), [SAY.already.last]: c => order(c, 'U') && order(c, 'D') && layer(c, 'Y'),
  [SAY.step.first]: c => wy(c, 4), [SAY.step.last]: c => down(c) !== null, [SAY.step.middle]: c => order(c, 'U') && order(c, 'D'), [SAY.lock]: c => layer(c, 'Y') && order(c, 'D'),
  [SAY.turnTo.y]: (c, m, s, e, go) => go === 'y', [SAY.turnTo["y'"]]: (c, m, s, e, go) => go === "y'", [SAY.turnTo.y2]: (c, m, s, e, go) => go === 'y2', [SAY.turnTo.z2]: (c, m, s, e, go) => go === 'z2', [SAY.yellowUp]: (c, m, s, e, go) => go === 'z2' && wy(c, 4),
  [SAY.few[0]]: c => wy(c, 0), [SAY.few[1]]: c => wy(c, 1), [SAY.turnOver]: (c, m, s, e) => up(c).length < 2 && up(e).length > 2,
  [SAY.two.side]: (c, m) => side(up(c)) && pinkAt(m, tops(c, up(c))), [SAY.two.across]: (c, m) => across(up(c)) && pinkAt(m, tops(c, up(c))), [SAY.three]: c => wy(c, 3), [SAY.any]: c => across(up(c)),
  [SAY.low.side]: (c, m) => side(up(c)) && side(low(c)) && pinkAt(m, lows(low(c))), [SAY.low.across]: (c, m) => side(up(c)) && across(low(c)) && pinkAt(m, lows(low(c))), [SAY.low.across2]: (c, m) => across(up(c)) && across(low(c)) && pinkAt(m, lows(low(c))), [SAY.low.side2]: (c, m) => across(up(c)) && side(low(c)) && pinkAt(m, lows(low(c))),
  [SAY.onLeft]: (c, m, s, e) => up(e).every(p => p.includes('L')) && !up(c).every(p => p.includes('L')), [SAY.lowRight]: (c, m, s, e) => low(e).every(p => p.includes('R')) && !low(c).every(p => p.includes('R')), [SAY.lowBelow]: (c, m, s, e) => up(e).join() === low(e).join() && up(c).join() !== low(c).join(),
  [SAY.yellowOne]: (c, m, s, e) => pinkAt(m, S.filter(p => !up(c).includes(p)).map(p => square('U' + p, 'U'))) && e.see('UFR', 'U') === 'Y' && up(e).length === 3, [SAY.lowLeft]: (c, m, s, e) => low(c).length === 1 && pinkAt(m, lows(low(c))) && cyanAt(m, ['D11']) && low(e).join() === 'FL',
  [SAY.up['side/side']]: (c, m, s, e) => up(e).length === 4, [SAY.up['side/across']]: (c, m, s, e) => up(e).length === 3, [SAY.up['across/across']]: (c, m, s, e) => side(up(e)) && side(low(e)), [SAY.up.three]: (c, m, s, e) => up(c).length === 3 && up(e).length === 4,
  [SAY.here]: (c, m) => pairs(c).length > 0 && pairs(c).some(f => pinkAt(m, top2(f))), [SAY.notHere]: (c, m) => !pairs(c).length && pinkAt(m, top2('F')), [SAY.all]: c => [0, 1, 4].includes(pairs(c).length),
  [SAY.onePair]: (c, m) => pairs(c).length === 1 && pinkAt(m, top2(pairs(c)[0])), [SAY.pairLeft]: (c, m, s, e) => pairs(c).length === 1 && !pairs(c).includes('L') && pairs(e).join() === 'L', [SAY.swapRight]: (c, m, s, e) => pairs(c).join() === 'L' && pairs(e).length === 4,
  [SAY.noPair]: c => !pairs(c).length, [SAY.noPairDo]: (c, m, s, e) => !pairs(c).length && pairs(e).length === 1, [SAY.acrossDo]: (c, m, s, e) => !pairs(c).length && pairs(e).length === 4,
  [SAY.match]: (c, m, s, e) => !matched(c) && matched(e), [SAY.right8]: c => matched(c), [SAY.both]: c => fits(c, 'FR'), [SAY.half]: c => !fits(c, 'FR') && [...'FR'].filter(f => [...'FR'].some(g => c.see('FR', f) === c.see('DFR', g))).length === 1, [SAY.flipped]: c => c.see('FR', 'F') === c.see('DFR', 'R') && c.see('FR', 'R') === c.see('DFR', 'F'), [SAY.neither]: c => [...'FR'].every(f => [...'FR'].every(g => c.see('FR', f) !== c.see('DFR', g))),
  [SAY.find]: (c, m, s, e) => matched(c) && !fit(c).length && fit(e).length > 0, [SAY.noFit]: c => matched(c) && ['', 'E', 'E2', "E'"].every(x => !fit(c.copy().turn(x)).length), [SAY.noFitDo]: c => !fit(c).length,
  [SAY.fitsSide]: (c, m) => side(fit(c)) && pinkAt(m, fit(c)), [SAY.fitsAcross]: (c, m) => across(fit(c)) && pinkAt(m, fit(c)), [SAY.fitsOne]: (c, m) => fit(c).length === 1 && pinkAt(m, fit(c)), [SAY.midLeft]: (c, m, s, e) => side(fit(c)) && fit(e).sort().join() === 'BL,FL', [SAY.acrossHold]: (c, m, s, e) => across(fit(c)) && fit(e).sort().join() === 'BL,FR', [SAY.oneHold]: (c, m, s, e) => fit(c).length === 1 && fit(e).join() === 'BL',
  [SAY.swapMid]: (c, m, s, e) => swapped(c, e, ['FR', 'BR']) && pairs(e).length === 4, [SAY.swapAcross]: (c, m, s, e) => swapped(c, e, ['FL', 'BR']) && e.solved(), [SAY.thenTwo]: (c, m, s) => fit(turned(c, s)).length === 2, [SAY.circle]: (c, m, s, e) => fit(c).join() === 'BL' && swapped(c, e, ['BR', 'FR', 'FL']) && ['FL', 'FR', 'BR', 'FL'].every((p, i, l) => !i || e.piece(p) === c.piece(l[i - 1])), [SAY.circleAgain]: (c, m, s, e) => fit(c).join() === 'BL' && e.solved(),
  [SAY.broken]: (c, m, s) => order(turned(c, s), 'U') && order(turned(c, s), 'D') && s.turn.some((_, i) => !order(c.copy().turn(s.turn.slice(0, i + 1).join(' ')), 'U')), [SAY.solved]: c => c.solved(),
};
const plain = new Set([...Object.values(SAY.cube), SAY.like, SAY.plan, SAY.start, SAY.step.white, ...Object.values(SAY.goal), SAY.grey, SAY.signs, SAY.moves, SAY.same, SAY.count, SAY.pair, SAY.fit, SAY.others]);
const named = (t, c, m) => { for (const [k, at] of [['piece', 'FR'], ['corners', 'DFR']]) { const r = new RegExp('^' + SAY[k]('(\\w+)', '(\\w+)').replace(/\./g, '\\.') + '$').exec(t); if (r) return matched(c) && [LETTER[r[1]], LETTER[r[2]]].sort().join() === [...'FR'].map(f => c.see(at, f)).sort().join() && (k === 'piece' ? pinkAt(m, ['FR']) : pinkAt(m, ['FR']) && cyanAt(m, ['U22', 'D12', 'F12', 'R11', 'F32', 'R31'].filter(id => 'FR'.includes(id[0])))); } return null; };
/** The arrow of two pieces that change places, or go round: do they? */
const arrowTrue = ([kind, ...a], c, e, turn) => (kind === 'swap' ? (a[0].length === 2 ? swapped(c, e, a) : true) : kind === 'round' ? a.every((p, i) => e.piece(a[(i + 1) % a.length]) === c.piece(p)) : kind === 'half' ? turn.includes(a[0]) : turn.includes(a[0]));
let pages = 0, sentences = 0;
for (let n = 1; n <= N; n++) for (const way of ['beginner', 'advanced']) {
  const start = new Cube(SOLVED).turn(scramble(n)), steps = script(start, CASES, way, { from: 'scramble' }), where = `cube ${n} ${way}`; let last = start, was = '';
  if (!steps[steps.length - 1].after.solved()) wrong('not solved', where);
  for (const [i, s] of steps.entries()) {
    pages++; const at = `${where}, page ${i + 1}, ${s.title}`; if (cols(s.cube) !== cols(last)) wrong('a page begins with another cube', at); last = s.after;
    let c = s.cube.copy(), m = s.before; if (s.turn.length > 1 && !s.together && s.turn.some(x => !/[yz]/.test(x))) wrong('a row that is not on one page', at);
    for (const [k, a] of s.acts.entries()) {
      if (a.marks) m = a.marks; const t = text(a), go = a.move;
      if (t) { sentences++; heard.add(t); if (t === was) wrong('the same sentence twice: ' + t, at); was = t; const e = s.after, r = /^[UDERF]['2]?\.$/.test(t) ? t === go + '.' : t in TRUE ? TRUE[t](c, m, s, e, go) : named(t, c, m) ?? plain.has(t); if (!r) wrong('NOT TRUE: ' + t, at); if (!he(t)) wrong('no Hebrew: ' + t, at);
        for (const [colour, word] of [['orange', 'highlighted in pink'], ['cyan', 'highlighted in cyan']]) if (t.includes(word) && !m.some(x => x.colour === colour)) wrong(`says "${word}", nothing is: ${t}`, at); }
      if (a.arrows) { if (!drawn(a.arrows).every(x => x.pts.length > 5 && x.pts.flat().every(Number.isFinite))) wrong('an arrow without a way', at); for (const x of a.arrows) if (!arrowTrue(x, c, s.after, s.turn)) wrong('an arrow that is not true: ' + JSON.stringify(x), at); }
      if (go) { c.turn(go); m = carried(m, go); }
    }
    if (JSON.stringify(m) !== JSON.stringify(s.marks)) wrong('the outlines at the end are not those of the page', at);
    if (s.sequence && s.turn.length && !s.acts.some(a => a.arrows)) wrong('a row without an arrow', at); if (s.count !== null && (s.count < 0 || s.count > 4)) wrong('the count', at);
  }
  if (new Set(history(steps, steps.length - 1).map(h => cols(h.cube))).size < 2) wrong('"I\'m lost" has no way back', where);
}
// the other way, at every page of some cubes: the steps stay whole and end solved
for (const k of JSON.parse(readFileSync(new URL('../cubes.json', import.meta.url)))) for (const way of ['beginner', 'advanced']) { const other = way === 'beginner' ? 'advanced' : 'beginner', parts = [first(ready(k).colours, way)], steps = made(parts, CASES, 'bank');
  steps.forEach((s, at) => { for (let t = 0; t <= s.turn.length; t++) { const hand = s.cube.copy().turn(s.turn.slice(0, t).join(' ')), to = change(parts, CASES, 'bank', at, hand, other), now = made(to.parts, CASES, 'bank'); for (let i = 1; i < now.length; i++) if (cols(now[i].cube) !== cols(now[i - 1].after)) wrong('the way changed: a page begins with another cube', `${k.id} page ${at + 1}`); if (!now[now.length - 1].after.solved()) wrong('the way changed: not solved', `${k.id} page ${at + 1}`); if (to.go !== null && (cols(now[to.go].cube) !== cols(hand) || !starts(to.parts, now, to.go) && !s.end)) wrong('the way changed: it goes on with another cube', `${k.id} page ${at + 1}`); } }); }
const never = [...Object.keys(TRUE), ...plain].filter(t => !heard.has(t) && ![SAY.ready, SAY.cube.photos, SAY.cube.bank].includes(t)); if (never.length) console.log('not heard here: ' + never.join(' | '));
for (const [t, [n, where]] of Object.entries(bad)) console.log(`WRONG ${n} times: ${t} (${where})`);
console.log(`${Object.keys(bad).length ? 'WRONG' : 'ok'}: ${2 * N} solves, ${pages} pages, ${sentences} sentences, ${heard.size} different ones`); process.exit(Object.keys(bad).length ? 1 : 0);
