// The lessons of the Tutorial (src/lesson.js): is what they say true on the cube that they show? Every page begins with a cube that can be, every sentence has its Hebrew.   node test/lesson.mjs
import fs from 'node:fs';
import { LESSONS, TELL, TRIED, alone, course, lessonSays, pageAt } from '../src/lesson.js';
import { Cube, PLACES, SOLVED } from '../src/cube.js';
import { legal } from '../src/legal.js';
import { readPage } from '../src/page.js';
import { ready } from '../src/bank.js';
import { he } from '../src/he.js';
import { T, page as words } from '../src/words.js';
const here = f => new URL('../' + f, import.meta.url); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
const rules = readPage(fs.readFileSync(here('../../guides/2x2/index.html'), 'utf8')).cases, c08 = JSON.parse(fs.readFileSync(here('cubes.json'))).find(c => c.id === 'c08'), P = course(ready(c08).colours, rules), at = id => P[pageAt(P, id)];
const up = (c, l) => l.every(p => c.see(p, 'U') === 'Y'), TOP = ['UFL', 'UFR', 'UBR', 'UBL'];
/** One layer is done: its face in one colour, and the two squares of each side alike. */
const layer = (c, top) => { const l = PLACES.filter(p => p[0] === top); return l.every(p => c.see(p, top) === c.see(l[0], top)) && [...'FRBL'].every(f => { const [a, b] = l.filter(p => p.includes(f)); return c.see(a, f) === c.see(b, f); }); };
const same = (c, p) => { const low = 'D' + p.slice(1), of = (q, not) => [...q].map(f => c.see(q, f)).filter(k => k !== not).sort().join(); return of(p, 'Y') === of(low, 'W'); };
ok(TRIED.id === c08.id && TRIED.colours === c08.colours, 'its mixed cube is the ready cube c08');
ok(new Set(P.map(p => p.id)).size === P.length && Object.keys(LESSONS).every(k => at(k)?.nr === 1), `${P.length} pages, each with its own id, and every lesson has its first page`);
ok(P.every(p => [p.cube, p.after].every(c => legal(c.colours).ok || c.solved())), 'every page shows a cube that can be');
ok(P.filter(p => p.end).length === 1 && P[P.length - 1].end && !alone(P, 'moves').some(p => p.end), 'only the very last page is the end; a lesson alone has none');
ok(PLACES.length === 8 && at('puzzle').after.solved(), 'eight corners, and the turn comes back');
{ const p = at('puzzle.centres'), [a, b] = p.marks.map(m => m.at); ok(a === 'UFL' && b === 'UFR' && p.cube.see(a, 'F') === p.cube.see(b, 'F'), 'the two in front fit'); }
const went = (id, from, to) => { const p = at(id); return p.after.colours[to] === p.cube.colours[from] && p.after.colours[to] !== p.cube.colours[to]; };
ok(went('moves.L', 'U11', 'F11') && went('moves.U', 'F11', 'L11'), 'L goes down in front; U takes the front to the left'); ok(went('moves.y', 'R22', 'F22'), 'y: the right face comes to the front');
ok(layer(at('steps.1').after, 'U') && at('steps.1').after.see('UFR', 'U') === 'W', 'step 1: the white layer, on top');
{ const c = at('steps.2').after; ok(layer(c, 'D') && c.see('DFR', 'D') === 'W' && TOP.every(p => same(c, p)) && !c.solved(), 'step 2: each yellow corner in its place, not yet turned'); } ok(at('steps.3').after.solved(), 'step 3: solved');
{ const c = at('places.yes').cube, d = at('places.no').cube; ok(same(c, 'UFR') && !up(c, ['UFR']), 'in its place: the same two colours, although it is turned'); ok(!same(d, 'UFR'), 'not in its place: not the same two colours'); }
{ const c = at('broken.two').cube; ok(layer(c, 'D') && TOP.every(p => same(c, p)) && up(c, ['UBR', 'UBL']) && !up(c, ['UFR']) && !up(c, ['UFL']), 'broken: only the two corners are left'); }
ok(!layer(at('broken.first').after, 'D') && up(at('broken.first').after, ['UFR']), 'after the first corner the first layer looks broken, and the corner has yellow on top');
ok(!up(at('broken.next').cube, ['UFR']) && !up(at('broken.next').after, ['UFR']) && up(at('broken.again').after, TOP), "U' brings the next corner, and the same moves turn it");
{ const c = at('broken.again').after; ok(layer(c, 'D') && !c.solved() && at('broken.back').after.solved(), 'then the first layer is back, and U solves it'); }
ok(P.every((p, i) => !i || p.lesson !== 'broken' || P[i - 1].lesson !== 'broken' || Object.keys(SOLVED).every(id => p.cube.colours[id] === P[i - 1].after.colours[id])), 'each page of it goes on with the cube of the one before');
const says = lessonSays(P), none = says.filter(t => !he(t)); ok(!none.length, `${says.length} sentences, all in Hebrew ${none.join(' | ')}`); ok(Object.values(TELL).every(t => says.includes(t)), 'every sentence of TELL is used');
words.lang = 'he'; const names = [...Object.values(LESSONS), ...P.filter(p => !p.sequence).map(p => p.title)].filter(t => T(t) === t); ok(!names.length, `the titles in Hebrew ${names.join(' | ')}`);
process.exit(bad ? 1 : 0);
