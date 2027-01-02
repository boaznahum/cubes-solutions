// The lessons of the Tutorial (src/lesson.js): is what they say true on the cube that they show? Every page begins with a cube that can be, every sentence has its Hebrew.   node test/lesson.mjs
import fs from 'node:fs';
import { LESSONS, TELL, alone, course, fitWord, lessonSays, pageAt } from '../src/lesson.js';
import { CELLS, CORNERS, Cube, MIDDLES, SOLVED } from '../src/cube.js';
import { legal } from '../src/legal.js';
import { ready } from '../src/bank.js';
import { he } from '../src/he.js';
import { SAY } from '../src/guide.js';
import { fits, matched } from '../src/signs.js';
import { T, page as words } from '../src/words.js';
import { CASES } from './solve.mjs';
let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
const c08 = JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url))).find(c => c.id === 'c08'), P = course(ready(c08).colours, CASES), at = id => P[pageAt(P, id)], cols = c => CELLS.map(id => c.colours[id]).join('');
const pair = (c, l, f) => { const [a, b] = CORNERS.filter(p => p[0] === l && p.includes(f)).map(p => c.see(p, f)); return a === b; }, face = (c, l, k) => CORNERS.filter(p => p[0] === l).every(p => c.see(p, l) === k), order = (c, l) => [...'FRBL'].every(f => pair(c, l, f)), says = (id, t) => at(id).acts.some(a => (a.say || a) === t);
ok(new Set(P.map(p => p.id)).size === P.length && Object.keys(LESSONS).every(k => at(k)?.nr === 1), `${P.length} pages, each with its own id, and every lesson has its first page`);
ok(P.every(p => [p.cube, p.after].every(c => legal(c.colours).ok || c.solved())), 'every page shows a cube that can be');
ok(P.filter(p => p.end).length === 1 && P[P.length - 1].end && !Object.keys(LESSONS).some(k => alone(P, k).some(p => p.end)), 'only the very last page is the end; a lesson alone has none');
ok(CORNERS.length === 8 && MIDDLES.length === 4 && at('puzzle').cube.solved() && at('puzzle.turns').after.solved(), 'eight corners and four middle pieces, and the turns come back');
const went = (id, from, to) => { const p = at(id); return p.after.colours[to] === p.cube.colours[from] && p.after.colours[to] !== p.cube.colours[to]; };
ok(went('moves.U', 'F11', 'L11') && went('moves.Up', 'F11', 'R11'), "U takes the front to the left, U' the other way"); ok(went('moves.D', 'F31', 'R31') && went('moves.E', 'F21', 'R21'), 'D takes the front to the right, and E goes the same way'); ok(went('moves.R2', 'U12', 'D12') || went('moves.R2', 'U12', 'D22'), 'R2 brings the top right to the bottom'); ok(went('moves.y', 'R22', 'F22'), 'y: the right side comes to the front'); ok(went('moves.z2', 'U11', 'D22') || went('moves.z2', 'U11', 'D12') || went('moves.z2', 'U11', 'D11') || went('moves.z2', 'U11', 'D21'), 'z2: the top goes to the bottom');
ok(face(at('steps.1').cube, 'U', 'W'), 'step 1: four whites on top'); ok(['U', 'D'].every(l => order(at('steps.2').cube, l)) && !at('steps.2').cube.solved(), 'step 2: the corners in order, not yet solved'); ok(at('steps.3').cube.solved(), 'step 3: solved');
ok([...'FRBL'].every(f => pair(at('pairs.yes').cube, 'U', f)), 'a pair: two stickers alike'); { const p = at('pairs.no'), ids = p.marks[0].ids; ok(p.cube.colours[ids[0]] !== p.cube.colours[ids[1]], 'no pair: the two that are shown have two colours'); }
ok(MIDDLES.every(m => fits(at('fit.yes').cube, m)) && matched(at('fit.yes').cube), 'it fits'); { const c = at('fit.no').cube; ok(matched(c) && !fits(c, 'FR') && says('fit.no', SAY[fitWord(c)]), "it doesn't fit, and the sentence says why"); }
{ const c = at('broken.two').cube, not = MIDDLES.filter(m => !fits(c, m)).sort().join(); ok(matched(c) && order(c, 'U') && not === 'BR,FR', 'broken: only the two middle pieces on the right are left'); }
ok(!face(at('broken.half').after, 'U', 'Y') && !face(at('broken.half').after, 'D', 'W'), 'after the first moves the corners are in the wrong places'); ok(at('broken.back').after.solved() && cols(at('broken.back').cube) === cols(at('broken.half').after), 'then they are back, and the cube is solved');
ok(!P.some(p => p.turn.some(m => /^[RLFB](?!2)/.test(m))), 'no side is ever turned by a quarter');
const all = lessonSays(P), none = all.filter(t => !he(t)); ok(!none.length, `${all.length} sentences, all in Hebrew ${none.join(' | ')}`); ok(Object.values(TELL).every(t => all.includes(t)), 'every sentence of TELL is used');
words.lang = 'he'; const names = [...Object.values(LESSONS), ...P.filter(p => !p.sequence).map(p => p.title)].filter(t => T(t) === t); ok(!names.length, `the titles in Hebrew ${names.join(' | ')}`);
process.exit(bad ? 1 : 0);
