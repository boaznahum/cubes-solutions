// Every sentence that the guiding and the Tutorial can say, for the tests and for the list of the clips: 300 mixed barrels, held in every way, and all ready ones, both ways; then each of these sentences in all four colours, with all three letters and for every side, so that a rare one isn't forgotten.   import { all, steps, lessons } from './sentences.mjs'
import fs from 'node:fs';
import { SAY, script } from '../src/guide.js';
import { TRIED, course, lessonSays } from '../src/lesson.js';
import { Barrel } from '../src/barrel.js';
import { ready, scramble } from '../src/bank.js';
import { RECIPES } from '../src/recipe.js';
export const numbers = seed => () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
export const bank = JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url))), lessons = course(Barrel.from(TRIED.barrel), RECIPES), steps = [];
/** A mixed barrel as somebody holds it: scramble() itself only turns corners, so the first colours would always be red and blue. */
const held = k => { const b = scramble(numbers(k * 7919)); for (const m of [[], ['y'], ['y2'], ["y'"]][k % 4]) b.turn(m); if (k % 8 > 3) b.turn('flip'); return b; };
for (let k = 1; k <= 300; k++) for (const way of ['beginner', 'advanced']) steps.push(...script(held(k), RECIPES, way, { from: ['hand', 'bank', 'scramble'][k % 3] }));
for (const c of bank) for (const way of ['beginner', 'advanced']) steps.push(...script(ready(c), RECIPES, way, { from: 'bank' }));
for (const from of ['hand', 'bank', 'scramble']) steps.push(...script(new Barrel(), RECIPES, 'beginner', { from }));
const COLOURS = ['red', 'blue', 'green', 'yellow'], colour = /\b(red|blue|green|yellow)\b/g, met = steps.flatMap(s => s.acts).map(a => (typeof a === 'string' ? a : a.say)).filter(Boolean);
const named = ['R', 'L', 'D'].flatMap(n => [SAY.corner(n), SAY.clock(n), SAY.move(n), SAY.move(n + "'")]), sided = ['left', 'right'].flatMap(s => [SAY.holdLong(s), SAY.goesDown[s], SAY.again[s], SAY.next[s], SAY.round[s]]);
export const all = [...new Set([...met.flatMap(t => (t.search(colour) >= 0 ? COLOURS.map(c => t.replace(colour, c)) : [t])), ...named, ...sided, ...lessonSays(lessons)])];
