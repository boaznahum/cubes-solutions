// The titles of the pages with moves, for each ready cube: what test/place_look.cjs can be asked for ("ready=p01&step=3 d'").   node test/titles.mjs [HOW_MANY cubes]
import { readFileSync } from 'fs';
import { ready } from '../src/bank.js';
import { first, made } from '../src/parts.js';
const cubes = JSON.parse(readFileSync(new URL('../cubes.json', import.meta.url)));
for (const k of cubes.slice(0, +process.argv[2] || 3)) console.log(k.id, [...new Set(made([first(ready(k), 'beginner')]).filter(s => s.stage !== 'intro' && s.turn.some(m => m.kind !== 'hold')).map(s => `${s.stage}: ${s.title}`))].join(' | '));
