// Every sentence that the guiding and the Tutorial can say, for the tests: 300 mixed barrels and all ready ones, both ways.   import { all, steps, lessons } from './sentences.mjs'
import fs from 'node:fs';
import { script } from '../src/guide.js';
import { TRIED, course, lessonSays } from '../src/lesson.js';
import { Barrel } from '../src/barrel.js';
import { ready, scramble } from '../src/bank.js';
import { RECIPES } from '../src/recipe.js';
export const numbers = seed => () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
export const bank = JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url))), lessons = course(Barrel.from(TRIED.barrel), RECIPES), steps = [];
for (let k = 1; k <= 300; k++) for (const way of ['beginner', 'advanced']) steps.push(...script(scramble(numbers(k * 7919)), RECIPES, way, { from: ['hand', 'bank', 'scramble'][k % 3] }));
for (const c of bank) for (const way of ['beginner', 'advanced']) steps.push(...script(ready(c), RECIPES, way, { from: 'bank' }));
for (const from of ['hand', 'bank', 'scramble']) steps.push(...script(new Barrel(), RECIPES, 'beginner', { from }));
export const all = [...new Set([...steps.flatMap(s => s.acts).map(a => (typeof a === 'string' ? a : a.say)).filter(Boolean), ...lessonSays(lessons)])];
