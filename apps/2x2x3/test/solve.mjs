// A whole solve by the app's own solution, for a script. Prints JSON.
//   node test/solve.mjs "U R2 E' F2"     the solved cube (yellow on top, blue in front) after these turns
//   node test/solve.mjs 7                a random cube, always the same one for the same number
//   node test/solve.mjs -                32 squares as JSON on standard input: {"F11": "B", ...}
// {start, answers, moves, solved, beginner, advanced}: answers = what src/engine.js says, one thing after the other: {step, do, moves, ...}; case: the case of the guide's page.
// moves = all of them in one row, the turns of the whole cube too.
// beginner, advanced: what the reader sees and reads, a page at a time (src/guide.js): {where, title, say, marks, moves}.
import fs from 'node:fs';
import { readPage } from '../src/page.js';
import { STEPS, next } from '../src/engine.js';
import { Cube, SOLVED } from '../src/cube.js';
import { STAGES, script } from '../src/guide.js';

/** The turns of a random scramble (mulberry32). */
export function scramble(seed, n = 20) {
  let a = seed >>> 0; const rnd = k => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return Math.floor(((t ^ (t >>> 14)) >>> 0) / 4294967296 * k); };
  return Array.from({ length: n }, () => (f => f + ('RF'.includes(f) ? '2' : ['', "'", '2'][rnd(3)]))('UDERF'[rnd(5)])).join(' ');
}
export const PAGE = new URL('../../../guides/2x2x3/index.html', import.meta.url);
export const { cases: CASES } = readPage(fs.readFileSync(PAGE, 'utf8'));
/** Plays a cube to its end: {answers, moves, cube}. */
export function solve(start, cases = CASES, way = 'beginner') {
  const cube = start.copy(), answers = [], moves = [];
  for (const step of STEPS) for (let n = 0; ; n++) {
    const hit = next(step, cases, (at, f) => cube.see(at, f), way); if (hit.do === 'none' || n > 40) throw new Error(`${step}: ${n > 40 ? 'in a circle' : 'no case fits'}`);
    const { rule, ...said } = hit;
    answers.push({ step, ...said, ...(rule ? { case: rule.case } : {}) });
    if (hit.do === 'done') break;
    cube.turn(hit.moves.join(' ')); moves.push(...hit.moves);
  }
  return { answers, moves, cube };
}
/** The pages of a cube for the reader, as text. */
export const pages = (cube, way) => script(cube, CASES, way).map(s => ({ where: s.stage === 'start' ? '' : `Step ${STAGES[s.stage][0]} of 3: ${STAGES[s.stage][1]}${s.count === null ? '' : ` · ${s.count} of 4 done`}`, title: [s.title, s.name, s.sum].filter(Boolean).join(' · '), say: s.acts.map(a => (typeof a === 'string' ? a : a.say)).filter(Boolean), marks: s.marks.map(m => `${m.colour}: ${m.at || m.ids.join(' ')}`), moves: s.turn.join(' ') }));
if (process.argv[1]?.endsWith('solve.mjs')) {
  const a = process.argv[2] ?? '1', start = a === '-' ? new Cube(JSON.parse(fs.readFileSync(0, 'utf8'))) : new Cube(SOLVED).turn(/^\d+$/.test(a) ? scramble(+a) : a), r = solve(start);
  console.log(JSON.stringify({ start: start.colours, answers: r.answers, moves: r.moves.join(' '), solved: r.cube.solved(), beginner: pages(start, 'beginner'), advanced: pages(start, 'advanced') }, null, 1));
}
