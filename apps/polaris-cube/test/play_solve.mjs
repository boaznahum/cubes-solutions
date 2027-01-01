// Free play (#279): can the app solve every cube that can be played? From any place of a solution, also in the middle of its moves, 1 to 40 random taps on all buttons of the play screen; then the new solution is followed to its end.
//   node test/play_solve.mjs [HOW_MANY, 400] [SEED]
import fs from 'node:fs';
import { CORNERS, nameOf, solved, step } from '../src/cube.js';
import { ready } from '../src/bank.js';
import { Live, mix } from '../src/live.js';
import { first, inside, made } from '../src/parts.js';
import { rightLeaves, look } from '../src/see.js';
const N = +process.argv[2] || 400; let seed = +process.argv[3] || 5; const random = () => (seed = seed * 16807 % 2147483647) / 2147483647, any = l => l[Math.floor(random() * l.length)], C = CORNERS.map(nameOf);
const list = JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url), 'utf8')).map(ready), solutions = list.map(c => made([first(c, any(['beginner', 'advanced']))], 'bank')), bad = {}, n = { cubes: 0, closed: 0, looked: 0 };
for (let i = 0; i < N; i++) {
  const s = any(any(solutions).filter(s => s.stage !== 'intro')), from = inside(s, Math.floor(random() * (s.turn.length + 1))), many = i % 4 === 0 ? 1 : 1 + Math.floor(random() * 40); let c = from;
  const taps = () => [{ kind: 'all', what: c.open ? -60 : 60 }, { kind: 'cube', what: any([90, -90]) }, ...(c.open ? Array.from({ length: 8 }, () => mix(1, random)[0]) : [])];
  for (let k = 0; k < many; k++) c = step(c, any(taps())).next;
  n.cubes++; if (!c.open) n.closed++;
  for (const way of ['beginner', 'advanced']) { let end; try { end = made([first(c, way)], 'bank').at(-1); } catch (e) { bad[e.message] = (bad[e.message] || 0) + 1; continue; } if (!end.solved) bad['no answer'] = (bad['no answer'] || 0) + 1; else { const o = step(end.after, { kind: 'all', what: 60 }).next; if (rightLeaves(look(o)).length !== 24) bad['not solved at the end'] = (bad['not solved at the end'] || 0) + 1; } }
}
console.log(n, bad); console.log(Object.keys(bad).length ? 'WRONG' : 'all right: every played cube is solved, both ways'); process.exit(Object.keys(bad).length ? 1 : 0);
