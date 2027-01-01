// The arrow from a corner to its place, before the moves (#265), and the axis and the ring of a turn of the whole cube (#260), on 200 mixed cubes, both ways: every page that speaks of one corner has its arrow, it begins in the pink outline and ends in the light blue one.   node test/arrows.mjs
import { SOLVED, anyCube, random } from './_solved.mjs';
import { engine } from '../src/engine.js';
import { flight, marks } from '../src/guide.js';
import { LESSONS, lesson } from '../src/lesson.js';
import { turning } from '../src/arrows.js';
import { PLACE, SPIN } from '../src/cube.js';
import { OUT, hidden } from '../src/render.js';
const solved = SOLVED(), E = engine(solved), rnd = random(265), none = {}, ways = new Set(); let drawn = 0, rings = 0, bad = 0;
const wrong = t => { if (bad++ < 10) console.log('WRONG', t); };
/** Is this point on one of these squares, where it is seen? */
const on = (p, ids) => ids.some(id => PLACE[id].every((v, i) => (SPIN[id][i] ? Math.abs(p[i] - SPIN[id][i] * (1.5 + (hidden(id) ? OUT : 0))) < .4 : Math.abs(p[i] - v) < .55)));
function look(p, name) {
  for (const m of p.moves) if ('xyz'.includes(m[0])) { const l = turning(m); rings++; if (l.length !== 1 || !l[0].axis) wrong(`${name}: ${m} has no ring`); } else if (turning(m)[0].axis) wrong(`${name}: ${m} is a face and has a ring`);
  const l = flight(p, E), all = marks(p, p.before, E, 0), of = c => all.filter(m => m.colour === c).flatMap(m => m.ids); if (!l.length) { const k = `${p.stage} ${p.kind}`; none[k] = (none[k] || 0) + 1; if (p.pair && p.from !== p.to && p.kind !== 'hold') wrong(`${name}: a corner goes, without an arrow`); return; }
  drawn++; const { pts } = l[0]; if (!on(pts[0], of('orange'))) wrong(`${name}: it does not begin on the piece`); if (!on(pts[pts.length - 1], of('cyan'))) wrong(`${name}: it does not end on the place`); if (p.pair) ways.add(`${p.from} ${p.to}`);
}
for (let i = 0; i < 200; i++) { const c = anyCube(rnd); for (const way of ['beginner', 'advanced']) for (const p of E.solve(c, way)) look(p, `cube ${i} ${way} ${p.sub} ${p.kind} ${p.from} ${p.to}`); }
for (const n of LESSONS) for (const p of lesson(n, E, solved)) look(p, `lesson ${n} ${p.id}`);
console.log(`${bad ? 'WRONG' : 'ok'}  ${drawn} pages with an arrow to the place, ${ways.size} different ways of a corner; ${rings} turns of the whole cube with a ring; no arrow: ${JSON.stringify(none)}`); if (process.argv[2] === 'ways') console.log([...ways].sort().join('\n')); process.exit(bad ? 1 : 0);
