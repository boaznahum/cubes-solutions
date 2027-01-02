// Every sentence that the guiding and the Tutorial can say, for the tests: 300 mixed cubes and all ready ones, both ways.   import { all, steps, lessons } from './sentences.mjs'
import fs from 'node:fs';
import { script } from '../src/guide.js';
import { course, lessonSays } from '../src/lesson.js';
import { Cube, SOLVED } from '../src/cube.js';
import { ready } from '../src/bank.js';
import { CASES, scramble } from './solve.mjs';
export const bank = JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url))), lessons = course(ready(bank.find(c => c.id === 'c08')).colours, CASES), steps = [];
for (let k = 1; k <= 300; k++) for (const way of ['beginner', 'advanced']) steps.push(...script(new Cube(SOLVED).turn(scramble(k)), CASES, way, { from: ['photos', 'bank', 'scramble', 'hand'][k % 4] }));
for (const c of bank) for (const way of ['beginner', 'advanced']) steps.push(...script(ready(c), CASES, way, { from: 'bank' }));
export const all = [...new Set([...steps.flatMap(s => s.acts).map(a => (typeof a === 'string' ? a : a.say)).filter(Boolean), ...lessonSays(lessons)])];
