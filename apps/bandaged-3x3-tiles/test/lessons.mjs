// The lessons of the Tutorial: every turn possible, every sentence true where a place or a free face is named, and the tables of the guide's sequences.   node test/lessons.mjs
import { SOLVED } from './_solved.mjs';
import { LAYER, PAIRS, PARTS, TO_ORANGE, engine, free, pointsAt, singleOf } from '../src/engine.js';
import { dimmed, marks, page } from '../src/guide.js';
import { CIRCLE, LESSONS, LOOP, MOVES, idOf, lesson } from '../src/lesson.js';
import { cubeAt } from '../src/parts.js';
const solved = SOLVED(), E = engine(solved), L = Object.fromEntries(LESSONS.map(n => [n, lesson(n, E, solved)])), at = (n, id) => L[n].find(p => p.id === id); let bad = 0, count = 0;
const ok = (is, what) => { if (!is) { bad++; console.log('WRONG', what); } count++; };
const KNOWN = [TO_ORANGE, LAYER.loop, LAYER.top, PARTS.last[1], ...MOVES, "R'", 'F2 U', ''];
for (const [n, pages] of Object.entries(L)) {
  ok(new Set(pages.map(p => p.id)).size === pages.length, `${n}: a name twice`);
  pages.forEach((p, i) => {
    const on = `${n} ${p.id}`; ok(KNOWN.includes(p.moves.join(' ')), `${on}: a sequence that the model does not know`); ok(!!p.end === (i === pages.length - 1), `${on}: the end`);
    for (let k = 0; k <= p.moves.length; k++) { const c = cubeAt(p, k); if (!k || k === p.moves.length) for (let s = 0; s < p.says.length; s++) { const d = dimmed(p, c, E, s), m = marks(p, c, E, k, s); ok(m.every(x => x.ids.length && x.ids.every(id => d.colours[id] !== 'grey')) || /^(loop|circle)\d/.test(p.id), `${on}, sentence ${s + 1}: an outline round a grey tile`); } }
    for (const l of ['en', 'he']) { const t = page(p, l), all = JSON.stringify(t); ok(!/undefined|null|NaN/.test(all), `${on}: ${all}`); ok(l === 'en' || t.lines.every(([, x]) => /[א-ת]/.test(x)), `${on}: no Hebrew`); }
  });
}
const c = (n, id, k) => cubeAt(at(n, id), k);
for (const [name, way, pair] of [['loop', LOOP, 'white-green-red'], ['circle', CIRCLE, 'white-green-orange']]) way.forEach((from, i) => { const to = way[(i + 1) % way.length], id = name + (i + 1); ok(E.whereIs(c(name, id, 0), pair) === from && E.whereIs(c(name, id, at(name, id).moves.length), pair) === to, `${id}: ${from} to ${to}`); });
ok(c('loop', 'loop5', 7).look() === c('loop', 'loop1', 0).look(), 'five loops: as before'); ok(c('circle', 'circle3', 9).solved(), 'three circles: solved');
ok(!free(c('puzzle', 'free', 0)).includes('U') && pointsAt(c('puzzle', 'free', 0), 'F') === 'U' && free(c('puzzle', 'free', 1)).includes('U'), 'white is blocked, then free');
ok(pointsAt(solved, 'U') === 'L' && pointsAt(c('puzzle', 'centres', 1), 'U') === 'B', 'the white centre: left, then back'); ok(E.atHome(c('puzzle', 'corner', 1), 'yellow-blue-orange') && !E.atHome(c('puzzle', 'corner', 0), 'yellow-blue-orange'), 'the corner comes home');
ok(free(c('puzzle', 'find')).every(f => singleOf(c('puzzle', 'find')).some(id => id[0] === f)), 'the single corner is in each free face');
const ready = c('shape', 'ready'); ok(E.homeShape(ready) && !ready.solved() && ['U', 'F', 'R'].map(f => pointsAt(ready, f)).join('') === 'LDB', 'the shape is right, the corners are mixed');
const no = c('shape', 'not', 0); ok(!E.homeShape(no) && ['U', 'F', 'R'].map(f => pointsAt(no, f)).join('') === 'LDB' && marks(at('shape', 'not'), no, E, 0, 0).length > 0 && E.homeShape(c('shape', 'not', 3)), 'not right yet, then right');
ok(singleOf(c('loop', 'hold', 0)).slice().sort().join() === singleOf(c('loop', 'hold', 2)).slice().sort().join(), 'the single corner stays'); ok(MOVES.every(m => at('moves', idOf(m))), 'every turn has its page');
// the loop: in the sentence about it, and in each picture between its first turn and its last, every corner that it moves has a pink outline, and no other piece (#3); before and after, only the one that the page follows
for (const [n, id, many] of [['loop', 'loop', 5], ['circle', 'circle', 3]]) for (const p of L[n].filter(p => p.id.startsWith(id))) {
  const end = cubeAt(p), names = PAIRS.filter(q => E.whereIs(p.before, q) !== E.whereIs(end, q)), pink = (c, k, line, turning) => marks(p, c, E, k, line, turning).filter(m => m.colour === 'orange').map(m => [...m.ids].sort().join()).sort().join(' '), want = (c, l) => l.map(q => [...E.pairAt(c, q)].sort().join()).sort().join(' ');
  ok(names.length === many && p.says.some((_, k) => pink(p.before, 0, k) === want(p.before, names)), `${n} ${p.id}: ${names.length} corners move, the sentence about the loop outlines them`);
  for (let k = 0; k < p.moves.length; k++) ok(pink(cubeAt(p, k), k, -1, true) === want(cubeAt(p, k), names), `${n} ${p.id}: all outlined in turn ${k + 1}`);
  ok(pink(p.before, 0, -1).split(' ').length === 1 && pink(end, p.moves.length, -1).split(' ').length === 1, `${n} ${p.id}: one corner before and after`);
}
console.log(bad ? `${bad} of ${count} wrong` : `ok  ${LESSONS.length} lessons, ${Object.values(L).flat().length} pages, ${count} checks`); process.exit(bad ? 1 : 0);
