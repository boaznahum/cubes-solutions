// Every page of many solutions: does it end as the barrel does, and is every sentence true at its moment?   node test/script.mjs [HOWMANY]; node test/script.mjs show [SEED]: one solution to read
import assert from 'node:assert';
import { isWhole, moved, words } from '../src/barrel.js';
import { SAY, script, sidesFor } from '../src/guide.js';
import { solve } from '../src/engine.js';
import { RECIPES } from '../src/recipe.js';
import { ready, scramble } from '../src/bank.js';
import { readFileSync } from 'node:fs';
const numbers = seed => () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }, show = process.argv[2] === 'show', N = show ? 1 : +process.argv[2] || 600;
const RIGHT = { UL: 'UFL', UF: 'UFR', UR: 'UBR', UB: 'UBL' }, TOP = Object.keys(RIGHT), right = (b, p) => b.shape(p) === 'edge' && b.colour(p) === b.colour(RIGHT[p]), only = (m, c) => m.filter(x => x.colour === c).map(x => x.at), said = {};
const is = (t, f) => { const at = f('\u0001').split('\u0001')[0]; return t.startsWith(at) && ['blue', 'yellow', 'green', 'red'].some(c => t === f(c)); };
/** What must be so when this sentence is said: b the barrel, m the outlines, still: what comes after it on this page. */
function truth(t, b, m, still) {
  const pink = only(m, 'orange'), cyan = only(m, 'cyan'), c = ['blue', 'yellow', 'green', 'red'].find(x => t.includes(x));
  if (t === SAY.twisted) { assert(pink.length === 1 && pink[0].length === 3 && pink[0][0] === 'U'); assert.notEqual(b.flat(pink[0]), 'up'); }
  const edge = p => b.shape(p) === 'edge' && b.colour(p) === c, at = { 'top front': 'UF', 'top left': 'UL', 'top right': 'UR', 'front right': 'FR', 'front left': 'FL' }, place = x => at[Object.keys(at).find(k => x.includes('at the ' + k))], next = still.filter(a => a.move).map(a => a.move), ends = f => { const k = f.reduce(moved, pink[0]); return k; };
  if (is(t, SAY.belongs)) { assert.deepEqual(cyan, ['UF']); assert.equal(b.colour('UFR'), c); assert(!edge('UF')); }
  if (is(t, x => SAY.here(x, 'FR')) || is(t, x => SAY.here(x, 'FL'))) { assert.equal(pink[0], place(t)); assert(edge(pink[0]) && cyan[0] === 'UF' && b.colour('UFR') === c); assert.equal(ends(next), 'UF'); }
  if (is(t, SAY.low)) assert(edge(pink[0]) && !['U', 'FR', 'FL'].some(x => pink[0].startsWith(x)) && cyan[0] === 'UF' && b.colour('UFR') === c, 'lower down');
  if (is(t, SAY.wrongPlace)) assert(edge(pink[0]) && pink[0][0] === 'U' && pink[0] !== cyan[0] && b.colour(RIGHT[cyan[0]]) === c && !right(b, pink[0]) && TOP.filter(edge).length === 2, 'wrong place');
  if (t === SAY.holdAgain) assert(cyan.length === 1 && cyan[0][0] === 'U' && !right(b, cyan[0]) && next.reduce(moved, cyan[0]) === 'UF', 'hold again');
  if (is(t, SAY.long)) assert(b.shape(pink[0]) === 'middle edge' && b.colour(pink[0]) === c && cyan.length === 2 && cyan.every(x => b.colour(x) === c));
  if (t.startsWith('The edge is at the')) assert.equal(pink[0], place(t));
  if (t === SAY.noLong) assert(TOP.every(x => b.shape(x) !== 'middle edge') && b.shape(pink[0]) === 'middle edge' && b.colour(pink[0]) !== b.colour('U' + pink[0]));
  for (const s of ['left', 'right']) { if (t === SAY.next[s]) { assert.deepEqual([pink[0], cyan[0]], s === 'left' ? ['FR', 'FL'] : ['FL', 'FR']); assert.equal(b.colour('U' + cyan[0]), b.colour(pink[0])); assert.equal(ends(next), cyan[0]); } if (t === SAY.goesDown[s] || t === SAY.again[s]) assert.equal(ends(next), s === 'left' ? 'FL' : 'FR'); }
  if (t === SAY.twice) assert.equal(ends(next), 'UF'); if (t === SAY.outLong) { assert.equal(b.colour('UBL'), b.colour('FR')); assert.equal(ends(next)[0], 'U'); }
  const wrong = TOP.filter(x => !right(b, x));
  if (t === SAY.four || t === SAY.still) assert.equal(wrong.length, 4); if (t === SAY.three) { assert.equal(wrong.length, 3); assert(!wrong.includes(cyan[0]) && cyan.length === 1); }
  if (t === SAY.round.right) assert.equal(b.colour('UF'), b.colour('UBR')); if (t === SAY.round.left) assert.equal(b.colour('UF'), b.colour('UFL'));
  if ([SAY.two, SAY.nowTwo, SAY.twoDo, SAY.oppositeDo].includes(t)) assert.deepEqual([...wrong].sort(), [...pink].sort()); if (t === SAY.nowTwo || t === SAY.twoDo) assert.deepEqual([...wrong].sort(), ['UF', 'UL']); if (t === SAY.oppositeDo) assert.deepEqual([...wrong].sort(), ['UL', 'UR']);
  if (t === SAY.neighbours || t === SAY.opposite) assert.deepEqual(pink.map(x => next.reduce(moved, x)).sort(), t === SAY.neighbours ? ['UF', 'UL'] : ['UL', 'UR']);
  if (t === SAY.over['1b']) assert(TOP.every(x => right(b, x) && b.shape(x) === 'edge')); if (t === SAY.over['2a']) assert(['UFR', 'UFL', 'UBR', 'UBL'].every(x => b.flat(x) === 'up')); if (t === SAY.solved) assert(b.solved());
  if (t === SAY.over['2b']) assert(['FR', 'FL', 'BR', 'BL'].every(x => b.shape(x) === 'middle edge' && b.colour(x) === b.colour('U' + x)));
}
let pagesMost = 0; const all = [...JSON.parse(readFileSync(new URL('../cubes.json', import.meta.url))).map(c => [c.id, ready(c)]), ...Array.from({ length: N }, (_, k) => [k, scramble(numbers(k + 1 + (+process.argv[3] || 0)))])];
for (const [id, b] of show ? all.slice(-1) : all) for (const way of show ? ['beginner'] : ['beginner', 'advanced']) {
  const pages = script(b, RECIPES, way, { from: 'scramble' }); let now = b.copy(); pagesMost = Math.max(pagesMost, pages.length);
  try {
    for (const p of pages) {
      assert.equal(p.cube.key, now.key, 'a page begins with another barrel'); let marks = p.before; if (show) console.log(`\n[${p.stage} ${p.round}] ${p.title}${p.sides ? '   sides: ' + p.sides : ''}`);
      for (const [i, a] of p.acts.entries()) { const t = a.say ?? a; if (/^Turn corner ([RLD])/.test(t)) assert(p.acts.slice(i + 1).find(x => x.move).move[0] === /^Turn corner (.)/.exec(t)[1], 'a corner is named before the barrel is turned'); if (a.marks) marks = a.marks; assert(typeof t === 'string' && !/undefined|NaN/.test(t), 'a sentence: ' + t); said[t] = 1; if (show) console.log('   ' + t + (a.marks ? '   ' + a.marks.map(m => (m.colour === 'cyan' ? 'cyan ' : 'pink ') + m.at).join(', ') : ''));
        if (!a.move) truth(t, now, marks, p.acts.slice(i + 1)); else { const pink = marks.filter(m => m.colour === 'orange').map(m => now.at(m.at)); now.turn(a.move); marks = (await import('../src/draw.js')).carried(marks, a.move); assert.deepEqual(marks.filter(m => m.colour === 'orange').map(m => now.at(m.at)), pink, 'a pink outline lost its piece'); } }
      assert.equal(p.after.key, now.key); assert.deepEqual(marks, p.marks); assert.equal(p.sides.includes('D') || p.sides.includes('B') || !sidesFor(p.before), true);
    }
    assert(now.solved() && pages.at(-1).done, 'not solved');
    const turned = l => l.filter(m => !isWhole(m)).length, list = solve(b, RECIPES); assert.equal(turned(pages.flatMap(p => p.turn)), turned(list.flatMap(a => words(a.moves))), 'other turns than the engine');
  } catch (e) { console.log(`${way}, barrel ${id}: ${e.message}`); process.exit(1); }
}
const never = Object.values(SAY).flatMap(v => (typeof v === 'string' ? [v] : typeof v === 'object' ? Object.values(v) : [])).filter(t => typeof t === 'string' && !said[t]);
if (!show) console.log(`ok  ${all.length} barrels in both ways: every page follows the one before, every sentence is true; at most ${pagesMost} pages. Never said: ${never.join(' | ') || 'none'}`);
