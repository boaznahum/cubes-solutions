// Every sentence that the app can say, for the voice (#251): all ready cubes and many scrambled ones, both ways, and the lessons.   node build/sentences.mjs [en|he] [N cubes more]     prints one a line; the count goes to stderr
import { readFileSync } from 'node:fs';
import { SOLVED } from '../test/_solved.mjs';
import { engine } from '../src/engine.js';
import { page } from '../src/guide.js';
import { LESSONS, lesson } from '../src/lesson.js';
import { CELLS } from '../src/cube.js';
import { byColours } from '../src/hand.js';
import { reader } from '../src/assemble.js';
import { scramble } from '../src/scramble.js';
const lang = process.argv[2] || 'en', more = +(process.argv[3] || 3000), solved = SOLVED(), E = engine(solved), H = byColours(solved, reader(solved)), said = new Map();
const hear = (p, from) => { const { lines, then } = page(p, lang); for (const [, t] of [...lines, ...then.slice(0, 1)]) if (!said.has(t)) said.set(t, from); };
for (const { colours } of JSON.parse(readFileSync(new URL('../cubes.json', import.meta.url)))) { const c = H.cubeOf(Object.fromEntries(CELLS.map((id, i) => [id, colours[i]]))); for (const way of ['beginner', 'advanced']) for (const p of E.solve(c, way)) hear(p, -1); }
for (const n of LESSONS) for (const p of lesson(n, E, solved)) hear(p, -1);
let last = 0; for (let i = 0; i < more; i++) { const { cube } = scramble(solved), n = said.size; for (const way of ['beginner', 'advanced']) for (const p of E.solve(cube, way)) hear(p, i); if (said.size > n) last = i; }
console.log([...said.keys()].join('\n')); console.error(`${lang}: ${said.size} sentences, ${[...said.keys()].join('').length} letters; the last new one came with cube ${last} of ${more}`);
