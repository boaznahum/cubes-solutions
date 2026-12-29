// Which turns and which twists does the method use? Counted on mixed cubes, step by step (#217: how many names must a reader learn).     node test/moves_used.mjs [HOW_MANY]
import { mix } from '../src/live.js';
import { solved, step } from '../src/cube.js';
import { first, made } from '../src/parts.js';
import { OPEN, CLOSE } from '../src/way.js';
const N = +process.argv[2] || 200, seen = {}; let seed = 7, no = 0; Math.random = () => (seed = seed * 48271 % 2147483647) / 2147483647;
for (let n = 0; n < N; n++) for (const way of ['beginner', 'advanced']) {
  const cube = [OPEN, ...mix(40), CLOSE].reduce((c, m) => step(c, m).next, solved()), steps = made([first(cube, way)]); if (!steps?.length) { no++; continue; }
  for (const s of steps) for (const m of s.turn) { const k = `${way}, ${s.stage || '-'}${s.acts.some(a => /goes back half a click|half a click back/.test(a.say || a)) || s.end ? ', the end' : ''}: ${m.kind}`; (seen[k] ||= {})[m.what] = (seen[k][m.what] || 0) + 1; }
}
for (const [k, l] of Object.entries(seen)) if (!/: (hold|cube)$/.test(k)) console.log(k, JSON.stringify(l)); console.log(`${N} cubes, both ways; without steps: ${no}`);
