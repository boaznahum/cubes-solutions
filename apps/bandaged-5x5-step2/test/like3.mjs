// Step 5 exactly as in the 3x3 app (#81): the same cube is played by both apps, row by row. The big 3x3 of a bandaged cube at step 5 is given to apps/beginner-3x3 (its colours named by the side they are on: the 3x3 app begins with blue in front), and compared are
// the moves (Uw = U), the orange and cyan outlines when a turn begins, the arrows.      node test/like3.mjs [N scrambles, default 6]
import fs from 'node:fs';
import { ready } from '../src/bank.js';
import { pieceOf } from '../src/cube.js';
import { script } from '../src/guide.js';
import { readLater, readPage } from '../src/page.js';
import { scramble } from '../src/scramble.js';
import { Cube as Cube3 } from '../../beginner-3x3/src/cube.js';
import { carried } from '../../beginner-3x3/src/draw.js';
import { script as script3 } from '../../beginner-3x3/src/guide.js';
import { readPage as readPage3 } from '../../beginner-3x3/src/page.js';
import { simple } from '../../beginner-3x3/src/simple.js';
const read = f => fs.readFileSync(new URL('../../../guides/' + f, import.meta.url), 'utf8'), page = read('bandaged-5x5/index.html'), basic = read('beginner-3x3/index.html'), { cases } = readPage(page), later = readLater(page, JSON.parse(read('bandaged-5x5/algs.json')), basic), all3 = readPage3(basic).cases, rules3 = { beginner: simple(all3), advanced: all3 };
const args = process.argv.slice(2), N = +(args.find(a => /^\d+$/.test(a)) ?? 6); let seed = 5; const rnd = () => (seed = seed * 48271 % 2147483647) / 2147483647;
const LIKE = { U: 'Y', D: 'W', F: 'B', R: 'R', B: 'G', L: 'O' }, big = { 1: 1, 2: 3, 3: 5 }, small = m => m.replace('w', '');
const at5 = id => [...new Set(pieceOf(id.split(' ')[0]).map(x => x[0]))].sort().join(''), sorted = at => [...at].sort().join('');
const BOTH = ['middle', 'up', 'sides', 'places', 'twist'], same = l => [...new Set(l)].sort().join(' ') || '-';
/** Every row of a stage: {stage, moves, turns: [{orange, cyan}], arrows, words}. at(mark): the place of a mark as sorted face letters */
function rows(steps, stageOf, at) {
  const out = []; let open = null;
  for (const s of steps) {
    const stage = stageOf(s); if (!stage || !BOTH.includes(stage)) continue;
    let marks = s.before || [], words = 0, arrows = [];
    for (const a of s.acts) {
      if (a.marks) marks = a.marks; if (a.arrows) arrows.push(...a.arrows.map(x => (x[0] === 'turn' ? 'layer' : x[0])));      // (the same arrow has another name here)
      if (!a.move) { if (typeof a === 'string' || a.say) words++; continue; }
      if (/^[xyz]/.test(a.move)) continue; const moves = s.sequence || s.turn.filter(m => !/^[xyz]/.test(m));      // (a turn of the top alone has no sequence here, and app.js draws its arrow)
      const now = a.along || marks, turn = { orange: same(now.filter(m => m.colour === 'orange').map(at)), cyan: same(now.filter(m => m.colour === 'cyan').map(at)) };
      if (open && open.left) { open.turns.push(turn); open.left--; } else out.push(open = { stage, moves: moves.map(small).join(' '), turns: [turn], arrows: !arrows.length && !s.sequence ? ['layer'] : arrows, words, left: moves.length - 1 });
      if (!a.along && s.track) marks = s.track(marks, a.move);
    }
  }
  return out;
}
const cubes = []; for (const c of JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url)))) cubes.push([c.name, ready(c)]); for (let i = 0; i < N; i++) cubes.push(['scramble ' + i, scramble(rnd).cube]);
/** What differs in two rows of the same moves */
function differs(a, b) {
  const l = [], turns = k => a.turns.map((x, i) => [x[k], b.turns[i][k]]).filter(([x, y]) => x !== y);
  for (const k of ['orange', 'cyan']) { const d = turns(k); if (d.length) l.push([`${k}, ${d.length} of ${a.turns.length} turns`, `here ${d[0][0]}, 3x3 ${d[0][1]}`]); }
  const last = a.stage === 'twist' && !b.arrows.length && a.turns[0].orange === '-' && a.arrows.join() === 'layer';      // our own: the last turn of all has an arrow here (#265), none there
  if (same(a.arrows) !== same(b.arrows) && !last) l.push(['arrows', `here ${same(a.arrows)}, 3x3 ${same(b.arrows)}`]);
  return l;
}
const found = new Map(), no = (stage, what, how) => { const k = `${stage}: ${what.replace(/,.*/, '')}`, f = found.get(k) || { n: 0, how: `${what}: ${how}` }; f.n++; found.set(k, f); }; let count = 0, equal = 0, played = 0;
for (const [name, start] of cubes) for (const [way, way3] of [['learn', 'beginner'], ['quick', 'advanced']]) {
  let steps; try { steps = script(start, cases, way, 'bank', later); } catch (e) { no(name, 'the app fails', e.message); continue; }
  const five = steps.filter(s => s.place?.part === 5), first = five.find(s => s.place.stage); if (!first) continue;
  const c = first.cube, OURS = Object.fromEntries([...'FRBLUD'].map(f => [c.colours[f + 33], LIKE[f]])), cube = new Cube3(Object.fromEntries([...'FRBLUD'].flatMap(f => [1, 2, 3].flatMap(r => [1, 2, 3].map(k => [`${f}${r}${k}`, OURS[c.colours[`${f}${big[r]}${big[k]}`]]])))));
  cube.turn('x2');                                                   // white on top, as the 3x3 app wants it: it turns the cube over itself, and then both hold it the same way
  const mine = rows(five.slice(five.indexOf(first)), s => s.place.stage, m => at5(m.place)), theirs = rows(script3(cube, rules3[way3], way3, { base: 'W' }).map(s => ({ ...s, track: carried })), s => s.stage, m => sorted(m.at));
  played++; const n = Math.max(mine.length, theirs.length);
  for (let i = 0; i < n; i++) { count++; const a = mine[i], b = theirs[i]; if (!a || !b || a.moves !== b.moves) { no((a || b).stage, 'other moves', `here ${a?.moves}, 3x3 ${b?.moves} (${name}, ${way})`); break; } const d = differs(a, b); if (!d.length) equal++; for (const [w, h] of d) no(`${a.stage}, ${a.moves}`, w, `${h} (${name}, ${way})`); }
}
for (const [k, f] of found) console.log(`${String(f.n).padStart(4)}x ${k.split(': ')[0]}: ${f.how}`);
console.log(`${equal} of ${count} rows of step 5 are as in the 3x3 app, ${played} cubes and ways`); process.exit(found.size || !played ? 1 : 0);
