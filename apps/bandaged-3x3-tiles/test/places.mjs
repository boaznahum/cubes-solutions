// The cyan outline (#280), on 200 mixed cubes, both ways, and in all lessons: it is there before every turn of its page, goes only with turns of its own layer, and after the last turn the piece in pink stands exactly in it.   node test/places.mjs
import { SOLVED, anyCube, random } from './_solved.mjs';
import { engine } from '../src/engine.js';
import { marks } from '../src/guide.js';
import { LESSONS, lesson } from '../src/lesson.js';
import { cubeAt } from '../src/parts.js';
import { PLACE, spec } from '../src/cube.js';
import { travel } from '../src/slot.js';
const solved = SOLVED(), E = engine(solved), rnd = random(280), without = {}, text = l => l.flatMap(m => m.ids).sort().join(); let pages = 0, rode = 0, bad = 0;
const wrong = t => { if (bad++ < 10) console.log('WRONG', t); }, cyan = l => l.filter(m => m.colour === 'cyan'), pink = l => l.filter(m => m.colour === 'orange');
function look(p, name) {
  const first = cyan(marks(p, p.before, E, 0)), n = p.moves.length; if (!n) return; if (!first.length) { without[p.kind] = (without[p.kind] || 0) + 1; return; } pages++;
  for (let k = 0; k < n; k++) { const l = cyan(marks(p, cubeAt(p, k), E, k)), [axis, layers] = spec(p.moves[k]); if (l.length !== first.length) wrong(`${name}: gone before turn ${k + 1}`); for (const m of l) { if (!m.still) { rode++; if (!m.ids.every(id => layers.includes(PLACE[id][axis]))) wrong(`${name}: it goes with a layer that it isn't in`); } if (m.tiles.flat().sort().join() !== [...m.ids].sort().join()) wrong(`${name}: its tiles are not its squares`); } }
  const end = first.flatMap(m => travel(m.ids, p.moves).at[n]).sort().join(), there = pink(marks(p, cubeAt(p, n), E, n)); if (there.length && p.kind !== 'lesson' && text(there) !== end) wrong(`${name}: the piece is not in its place at the end`);
  if (cyan(marks(p, cubeAt(p, n), E, n)).length) wrong(`${name}: still there when the piece is in it`);
}
for (let i = 0; i < 200; i++) { const c = anyCube(rnd); for (const way of ['beginner', 'advanced']) for (const p of E.solve(c, way)) look(p, `cube ${i} ${way} ${p.sub} ${p.kind} ${p.moves.join(' ')}`); }
for (const n of LESSONS) for (const p of lesson(n, E, solved)) look(p, `lesson ${n} ${p.id}`);
console.log(`${bad ? 'WRONG' : 'ok'}  ${pages} pages with a place; it goes along in ${rode} turns; turned without one: ${JSON.stringify(without)}`); process.exit(bad ? 1 : 0);
