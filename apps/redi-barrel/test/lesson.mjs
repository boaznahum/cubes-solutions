// The lessons of the Tutorial (src/lesson.js): is what they say true on the barrel that they show? Every page begins with a barrel that can be, every sentence has its Hebrew.   node test/lesson.mjs
import fs from 'node:fs';
import { LESSONS, TELL, TRIED, alone, lessonSays, pageAt } from '../src/lesson.js';
import { Barrel, CORNER, CORNERS, EDGES, PLACES, kind, words } from '../src/barrel.js';
import { BEFORE } from '../src/signs.js';
import { SAY } from '../src/guide.js';
import { RECIPES } from '../src/recipe.js';
import { carried } from '../src/draw.js';
import { he } from '../src/he.js';
import { check, look } from '../src/legal.js';
import { lessons as P } from './sentences.mjs';
let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
const at = id => P[pageAt(P, id)], solved = new Barrel(), only = (m, c) => m.filter(x => x.colour === c).map(x => x.at);
/** The outlines and the barrel when a sentence is said. */
const when = (p, t) => { let marks = [], b = p.cube.copy(); for (const a of p.acts) { if (a.marks) marks = a.marks; if ((a.say ?? a) === t) return { b, pink: only(marks, 'orange'), cyan: only(marks, 'cyan') }; if (a.move) { b = b.copy().turn(a.move); marks = carried(marks, a.move); } } return {}; };
ok(JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url))).find(c => c.id === TRIED.id).barrel === TRIED.barrel, 'the mixed barrel of the lessons is the ready barrel of that id');
ok(P.every(p => check(Object.fromEntries(PLACES.map(q => [q, look(p.cube, q)]))).barrel) && P.every(p => p.cube.copy().turn(p.turn.join(' ')).key === p.after.key), 'every page has a barrel that can be, and ends as it says');
ok(lessonSays(P).every(t => he(t)) && Object.values(TELL).every(t => lessonSays(P).includes(t)), 'every sentence has its Hebrew, and every sentence is said');
ok(new Set(P.map(p => p.id)).size === P.length && Object.keys(LESSONS).every(k => alone(P, k).length && P[pageAt(P, k)].nr === 1), `${Object.keys(LESSONS).length} lessons, each with its first page; no id twice`);
const count = k => PLACES.filter(p => kind(p) === k).length; ok(PLACES.length === 20 && count('corner') === 8 && count('end edge') === 8 && count('long edge') === 4, 'the numbers of the pieces');
for (const [t, k] of [[TELL.corner, 'corner'], [TELL.end, 'end edge'], [TELL.long, 'long edge']]) { const w = when(at('puzzle.pieces'), t); ok(w.pink.length === 1 && w.b.shape(w.pink[0]) === k, `"${t}" shows one`); }
ok(Object.keys(CORNER).every(n => { const b = solved.copy().turn(n); return CORNERS.every(c => b.where(c) === c) && EDGES.filter(e => b.where(e) !== e).length === 3; }), 'corners keep their places, and a turn moves three edges');
['one', 'two', 'three', 'four'].forEach((k, i) => ok(when(at('moves.numbers'), TELL[k]).cyan.join() === CORNER[i + 1], `corner ${i + 1} is outlined where its number is`));
ok(at('moves.row').turn.join(' ') === RECIPES.lift && at('moves.1i').turn.join() === '1i', 'the rows of moves are those of the guide');
{ const w = when(at('flat.yes'), TELL.lies), n = when(at('flat.no'), TELL.not), e = when(at('flat.no'), TELL.edge); ok(w.b.flat(w.pink[0]) === 'up', 'it lies flat'); ok(n.b.flat(n.pink[0]) === 'front', "it doesn't lie flat, and its flat side looks to the front"); ok(e.b.shape(e.pink[0]) === 'end edge' && e.b.flat(e.pink[0]) !== 'up', "the end edge doesn't lie flat either"); }
{ const w = when(at('place.end'), TELL.next), l = when(at('place.long'), TELL.between); ok(BEFORE[w.pink[0]] === w.cyan[0] && w.b.colour(w.pink[0]) === 'blue' && w.b.colour(w.cyan[0]) === 'blue', 'the blue end edge is after its corner, clockwise'); ok(l.b.shape(l.pink[0]) === 'long edge' && [...l.pink, ...l.cyan].every(p => l.b.colour(p) === 'blue') && l.cyan.length === 2, 'the blue long edge is between its corners'); }
{ const w = when(at('launch.here'), TELL.fits), u = when(at('launch.up'), SAY.launch); ok(w.b.flat('FL') === 'left' && u.pink[0] === 'FL' && u.cyan[0] === 'UL', 'the edge in the launch position fits'); const end = at('launch.up').after; ok(end.shape('UL') === 'end edge' && end.flat('UL') === 'up' && end.colour('UL') === end.colour('UFL'), 'and the four moves take it to its place'); }
for (const [id, done] of [['steps.1', b => Object.keys(BEFORE).filter(p => p[0] === 'U').every(p => b.colour(p) === b.colour(BEFORE[p]) && b.flat(p) === 'up')], ['steps.2', b => ['FL', 'FR', 'BL', 'BR'].every(p => b.shape(p) === 'long edge' && b.colour(p) === b.colour('U' + p))], ['steps.3', b => b.solved()]]) ok(done(at(id).cube), `${id}: the goal is reached on its picture`);
console.log(bad ? `${bad} WRONG` : 'all true'); process.exit(bad ? 1 : 0);
