// What a step has finished keeps its colours, never grey, on every later page (#232). That it also stays finished: same_solution.py. N mixed cubes, both ways.   node test/kept.mjs [N]
import { random, SOLVED } from './_solved.mjs';
import { engine } from '../src/engine.js';
import { dimmed } from '../src/guide.js';
import { scramble } from '../src/scramble.js';
const E = engine(SOLVED()), rnd = random(3), cubes = Array.from({ length: +process.argv[2] || 60 }, () => scramble(SOLVED(), rnd).cube); let pages = 0, bad = 0;
for (const c of cubes) for (const way of ['beginner', 'advanced']) {
  const home = new Set();
  for (const p of E.solve(c, way)) {
    pages++; const d = dimmed(p, p.before, E), grey = [...home, ...(p.pair ? [p.pair] : [])].filter(x => E.pairAt(p.before, x).some(id => d.colours[id] === 'grey'));
    if (grey.length) { bad++; if (bad < 5) console.log('WRONG grey:', way, p.stage, p.sub, p.kind, grey.join()); }
    if (p.pair && p.to && p.to === p.home) home.add(p.pair);
  }
}
console.log(`${bad ? 'WRONG' : 'ok'}: ${cubes.length} cubes, both ways, ${pages} pages, ${bad} with something finished in grey`); process.exit(bad ? 1 : 0);
