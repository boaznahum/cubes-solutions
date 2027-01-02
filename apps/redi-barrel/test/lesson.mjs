// The lessons of the Tutorial (src/lesson.js): is what they say true on the barrel that they show? Every page begins with a barrel that can be, every sentence has its Hebrew.   node test/lesson.mjs
import fs from 'node:fs';
import { LESSONS, TELL, TRIED, alone, lessonSays, pageAt } from '../src/lesson.js';
import { Barrel, CORNER, CORNERS, EDGES, PLACES, kind, words } from '../src/barrel.js';
import { BESIDE } from '../src/signs.js';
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
const count = k => PLACES.filter(p => kind(p) === k).length; ok(PLACES.length === 20 && count('corner') === 8 && count('edge') === 8 && count('middle edge') === 4, 'the numbers of the pieces');
for (const [t, k] of [[TELL.corner, 'corner'], [TELL.edge, 'edge'], [TELL.middle, 'middle edge']]) { const w = when(at('puzzle.pieces'), t); ok(w.pink.length === 1 && w.b.shape(w.pink[0]) === k, `"${t}" shows one`); }
ok(Object.keys(CORNER).every(n => { const b = solved.copy().turn(n); return CORNERS.every(c => b.where(c) === c) && EDGES.filter(e => b.where(e) !== e).length === 3; }), 'corners keep their places, and a turn moves three edges');
['R', 'L', 'D'].forEach(k => ok(when(at('moves.letters'), TELL[k]).cyan.join() === CORNER[k], `corner ${k} is outlined where its letter is`));
ok(at('moves.row').turn.join(' ') === RECIPES['up right'] && at('moves.Rback').turn.join() === "R'", 'the rows of moves are those of the guide');
{ const w = when(at('flat.yes'), TELL.done), n = when(at('flat.no'), TELL.twisted); ok(w.b.flat(w.pink[0]) === 'up', 'its flat side is on top'); ok(n.b.flat(n.pink[0]) === 'front', 'it is twisted, and its flat side looks to the front'); }
{ const w = when(at('place.edge'), TELL.next), l = when(at('place.middle'), TELL.between); ok(w.pink[0] === 'UF' && BESIDE.UF === w.cyan[0] && w.b.colour('UF') === 'blue' && w.b.colour(w.cyan[0]) === 'blue', 'the blue edge at the top front has the blue corner on its right'); ok(l.b.shape(l.pink[0]) === 'middle edge' && [...l.pink, ...l.cyan].every(p => l.b.colour(p) === 'blue') && l.cyan.length === 2, 'the blue middle edge is between its corners'); }
{ const w = when(at('twins.two'), TELL.twins), s = when(at('twins.swap'), TELL.swapped); ok(w.pink.map(p => p[0]).join('') === 'UD' && w.pink.every(p => w.b.colour(p) === 'red' && w.b.shape(p) === 'edge'), 'two red edges, one above, one below'); ok(['UF', 'UL', 'UB', 'UR'].filter(p => s.b.colour(p) !== s.b.colour(BESIDE[p])).sort().join() === [...s.pink].sort().join() && !s.b.solved() && at('twins.swap').after.solved(), 'two look swapped, and the six moves solve it'); }
for (const [id, done] of [['steps.1', b => Object.keys(BESIDE).filter(p => p[0] === 'U').every(p => b.colour(p) === b.colour(BESIDE[p]) && b.shape(p) === 'edge')], ['steps.2', b => ['FL', 'FR', 'BL', 'BR'].every(p => b.shape(p) === 'middle edge' && b.colour(p) === b.colour('U' + p))], ['steps.3', b => b.solved()]]) ok(done(at(id).cube), `${id}: the goal is reached on its picture`);
console.log(bad ? `${bad} WRONG` : 'all true'); process.exit(bad ? 1 : 0);
