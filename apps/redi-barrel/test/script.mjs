// Every page of many solutions: does it end as the barrel does, and is every sentence true at its moment?   node test/script.mjs [HOWMANY]; node test/script.mjs show [SEED]: one solution to read
import assert from 'node:assert';
import { words } from '../src/barrel.js';
import { SAY, script, sidesFor } from '../src/guide.js';
import { solve } from '../src/engine.js';
import { RECIPES } from '../src/recipe.js';
import { ready, scramble } from '../src/bank.js';
import { readFileSync } from 'node:fs';
const numbers = seed => () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }, show = process.argv[2] === 'show', N = show ? 1 : +process.argv[2] || 600;
const BEFORE = { UL: 'UFL', UF: 'UFR', UR: 'UBR', UB: 'UBL' }, TOP = Object.keys(BEFORE), right = (b, p) => b.colour(p) === b.colour(BEFORE[p]), only = (m, c) => m.filter(x => x.colour === c).map(x => x.at), said = {};
const is = (t, f) => { const at = f('\u0001').split('\u0001')[0]; return t.startsWith(at) && ['blue', 'yellow', 'green', 'red'].some(c => t === f(c)); };
/** What must be so when this sentence is said: b the barrel, m the outlines, done: the turns of the page that are made, page. */
function truth(t, b, m, p) {
  const pink = only(m, 'orange'), cyan = only(m, 'cyan'), c = ['blue', 'yellow', 'green', 'red'].find(x => t.includes(x));
  if (t === SAY.twisted) { assert(pink.length === 1 && pink[0].length === 3 && pink[0][0] === 'U'); assert.notEqual(b.flat(pink[0]), 'up'); }
  if (is(t, SAY.belongs)) { assert.deepEqual(cyan, ['UL']); assert.equal(b.colour('UFL'), c); assert(!(b.colour('UL') === c && b.shape('UL') === 'end edge' && b.flat('UL') === 'up')); }
  if (t === SAY.launch) { assert.deepEqual([pink, cyan, b.flat('FL'), b.shape('FL')], [['FL'], ['UL'], 'left', 'end edge']); assert.equal(b.colour('FL'), b.colour('UFL')); }
  if (t === SAY.wrongOne) assert(p.cube.shape('FL') === 'end edge' && p.cube.flat('FL') === 'front');
  if (is(t, SAY.below)) assert(b.shape(pink[0]) === 'end edge' && b.colour(pink[0]) === c && pink[0][0] !== 'U' && b.colour(BEFORE[cyan[0]]) === c, 'below');
  if (is(t, SAY.wrongPlace)) assert(b.shape(pink[0]) === 'end edge' && b.colour(pink[0]) === c && pink[0][0] === 'U' && pink[0] !== cyan[0] && b.colour(BEFORE[cyan[0]]) === c, 'wrong place');
  if (t === SAY.flatNot) assert(pink[0] === cyan[0] && b.colour(pink[0]) === b.colour(BEFORE[pink[0]]) && b.flat(pink[0]) !== 'up');
  if (is(t, SAY.long)) { assert(b.shape(pink[0]) === 'long edge' && b.colour(pink[0]) === c && cyan.length === 2 && cyan.every(x => b.colour(x) === c)); }
  if (t === SAY.noLong) assert(TOP.every(x => b.shape(x) !== 'long edge') && b.colour(pink[0]) !== b.colour('U' + pink[0]));
  if (t === SAY.four) assert(TOP.every(x => !right(b, x))); if (t === SAY.three) assert.deepEqual([TOP.filter(x => right(b, x)), cyan], [cyan, TOP.filter(x => right(b, x))]);
  if (t === SAY.round.right) assert.equal(b.colour('UF'), b.colour('UBR')); if (t === SAY.round.left) assert.equal(b.colour('UF'), b.colour('UFL'));
  if (t === SAY.over['1b']) assert(TOP.every(x => right(b, x) && b.flat(x) === 'up')); if (t === SAY.over['2a']) assert(['UFR', 'UFL', 'UBR', 'UBL'].every(x => b.flat(x) === 'up')); if (t === SAY.solved) assert(b.solved());
  if (t === SAY.over['2b']) assert(['FR', 'FL', 'BR', 'BL'].every(x => b.shape(x) === 'long edge' && b.colour(x) === b.colour('U' + x)));
}
let pagesMost = 0; const all = [...JSON.parse(readFileSync(new URL('../cubes.json', import.meta.url))).map(c => [c.id, ready(c)]), ...Array.from({ length: N }, (_, k) => [k, scramble(numbers(k + 1 + (+process.argv[3] || 0)))])];
for (const [id, b] of show ? all.slice(-1) : all) for (const way of show ? ['beginner'] : ['beginner', 'advanced']) {
  const pages = script(b, RECIPES, way, { from: 'scramble' }); let now = b.copy(); pagesMost = Math.max(pagesMost, pages.length);
  try {
    for (const p of pages) {
      assert.equal(p.cube.key, now.key, 'a page begins with another barrel'); let marks = p.before; if (show) console.log(`\n[${p.stage} ${p.round}] ${p.title}${p.sides ? '   sides: ' + p.sides : ''}`);
      for (const [i, a] of p.acts.entries()) { const t = a.say ?? a; if (/^Turn corner (\d)/.test(t)) assert(p.acts.slice(i + 1).find(x => x.move).move[0] === t.match(/\d/)[0], 'a corner is named before the barrel is turned'); if (a.marks) marks = a.marks; assert(typeof t === 'string' && !/undefined|NaN/.test(t), 'a sentence: ' + t); said[t] = 1; if (show) console.log('   ' + t + (a.marks ? '   ' + a.marks.map(m => (m.colour === 'cyan' ? 'cyan ' : 'pink ') + m.at).join(', ') : ''));
        if (!a.move) truth(t, now, marks, p); else { const pink = marks.filter(m => m.colour === 'orange').map(m => now.at(m.at)); now.turn(a.move); marks = (await import('../src/draw.js')).carried(marks, a.move); assert.deepEqual(marks.filter(m => m.colour === 'orange').map(m => now.at(m.at)), pink, 'a pink outline lost its piece'); } }
      assert.equal(p.after.key, now.key); assert.deepEqual(marks, p.marks); assert.equal(p.sides.includes('D') || p.sides.includes('B') || !sidesFor(p.before), true);
    }
    assert(now.solved() && pages.at(-1).done, 'not solved');
    const turned = l => l.filter(m => /\d/.test(m[0])).length, list = solve(b, RECIPES); assert.equal(turned(pages.flatMap(p => p.turn)), turned(list.flatMap(a => words(a.moves))), 'other turns than the engine');
  } catch (e) { console.log(`${way}, barrel ${id}: ${e.message}`); process.exit(1); }
}
const never = Object.values(SAY).flatMap(v => (typeof v === 'string' ? [v] : typeof v === 'object' ? Object.values(v) : [])).filter(t => typeof t === 'string' && !said[t]);
if (!show) console.log(`ok  ${all.length} barrels in both ways: every page follows the one before, every sentence is true; at most ${pagesMost} pages. Never said: ${never.join(' | ') || 'none'}`);
