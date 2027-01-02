// The Tutorial (#230, #267): lessons whose pages look and run like those of the guiding (guide.js, script()), so app.js plays them as it plays a solve. All lessons together are one course, one after the other.
// "Read the moves", "Which way to hold it?" and "The star algorithm" open in the middle of a step too: then only that lesson, and its last page leads back to the step. The Introduction opens over the first page of a new Skewb.
// Each page has more than a page of the guiding: {id, lesson, nr, of, faces: the hidden faces to draw, grey: what is grey in it}. A link to one: #learn=moves.R, to the first page of a lesson: #learn=moves. An id never changes.
// Without a page: the tests use it too (test/lesson.mjs).
import { CELLS, Cube, SOLVED } from './cube.js';
import { carried } from './draw.js';
import { TELL } from './tell.js';
import { SAY, SHOW, STAGES, matters, script } from './guide.js';

export { TELL };
export const LESSONS = { puzzle: 'Introduction', moves: 'Read the moves', steps: 'The four steps', hold: 'Which way to hold it?', star: 'The star algorithm' };
/** The mixed Skewbs of the lessons, written here so that the introduction never waits for cubes.json: the ready one c05, and one where two corners show yellow on top (c06 at its Step 2). In the order of CELLS. */
export const TRIED = { id: 'c05', colours: 'OWYGBRYGRYGOBOWRWBRWGGOWOYBRYB' }, TWO = 'YWGRBOYOGGYROBYYRBWOGWRGWOBWRB';
const orange = ats => ats.map(at => ({ at, colour: 'orange' })), turn = m => ({ move: m, say: SAY.move[m] }), cubeOf = t => new Cube(Object.fromEntries(CELLS.map((id, i) => [id, t[i]])));

/** All pages. rules: the guide's cases: the steps are shown on the Skewb of TRIED as the guiding leaves it. */
export function course(rules) {
  const pages = [], solved = new Cube(SOLVED), add = p => pages.push({ stage: 'lesson', round: pages.length, count: null, faces: '', wait: true, ...p, over: false, intro: false, end: false, done: false });
  /** acts as in guide.js. What is drawn round the pieces at the end follows from them. */
  const page = (lesson, id, title, cube, acts, more = {}) => {
    let marks = []; const before = [], turns = acts.filter(a => a.move).map(a => a.move);
    for (const [i, a] of acts.entries()) { if (a.marks) { marks = a.marks; if (!acts.slice(0, i).some(o => o.move)) before.splice(0, before.length, ...marks); } if (a.move) marks = carried(marks, a.move); }
    add({ lesson, id: `${lesson}.${id}`, title, acts, turn: turns, cube: cube.copy(), after: cube.copy().turn(turns.join(' ')), before, marks, ...more });
  };
  const one = (id, m, words) => page('moves', id, m, solved, [...words.slice(0, -1), { say: words[words.length - 1], arrows: [['turn', m]] }, turn(m)], { big: true, sequence: [m], together: true });
  /** Pages of the guiding, as they are there. */
  const guided = (lesson, l, faces) => l.forEach((s, i) => add({ ...s, stage: 'lesson', round: pages.length, lesson, id: `${lesson}.${i + 1}`, count: null, faces, grey: matters(s), wait: true }));

  page('puzzle', 'pieces', 'The pieces', solved, [TELL.kinds, { say: TELL.corner, marks: orange(['URF']), rest: true }, { say: TELL.centre, marks: orange(['F']), rest: true }]);
  page('puzzle', 'two', 'Two corners turn', solved, [{ say: SAY.two, show: SHOW }, TELL.half, TELL.whole]);
  page('puzzle', 'plan', 'Four steps', cubeOf(TRIED.colours), [SAY.plan]);

  page('moves', 'letters', 'The letters', solved, [{ say: TELL.letter, marks: orange(['URF', 'ULF']), rest: true }]);
  one('R', 'R', [TELL.alone]); one('Rp', "R'", [TELL.line]); one('L', 'L', [TELL.left]); one('Lp', "L'", [TELL.line]);
  page('moves', 'row', "R' L R L'", solved, [TELL.row, ...["R'", 'L', 'R', "L'"].map(turn), SAY.sledge.first, TELL.button], { big: true, sequence: ["R'", 'L', 'R', "L'"], together: true });
  page('moves', 'whole', 'The whole Skewb', solved, [{ say: TELL.hands, arrows: [['hands', 'y']] }, { move: 'y', say: SAY.turnTo.y }]);

  const l = script(cubeOf(TRIED.colours), rules, 'beginner', { from: 'bank' });
  for (const [stage, [n, title]] of Object.entries(STAGES)) { const s = l.filter(s => s.stage === stage && !s.done).pop(); page('steps', String(n), title, s.after, [SAY.step[stage], SAY.goal[stage], ...(n === 1 ? [SAY.grey] : [])], { grey: matters(s), faces: n === 1 ? 'D' : '' }); }

  const cases = (cube, stage) => script(cube, rules, 'beginner', { open: { stage, intro: false } }).filter(s => s.stage === stage && !s.intro && !s.over && !s.done);
  guided('hold', cases(cubeOf(TWO), 'yellow'), 'LB');
  const star = cases(l.find(s => s.stage === 'top').cube, 'top'); guided('star', star, 'B');
  page('star', 'back', 'Where it starts', star.find(s => s.sequence).cube, [{ say: TELL.back, marks: orange(['B']), rest: true }], { faces: 'B', grey: matters(star[0]) });
  page('star', 'bottom', 'Where it starts', l.find(s => s.stage === 'sides' && s.sequence).cube, [{ say: TELL.bottom, marks: orange(['D']), rest: true }], { faces: 'BD' });
  for (const k of Object.keys(LESSONS)) { const its = pages.filter(p => p.lesson === k); its.forEach((p, i) => Object.assign(p, { nr: i + 1, of: its.length })); }
  pages[pages.length - 1].end = true; return pages;
}
/** One lesson alone, opened in the middle of a step: after its last page the step goes on. */
export const alone = (pages, lesson) => pages.filter(p => p.lesson === lesson).map(p => ({ ...p, end: false }));
/** The page of a link; a lesson's name: its first page; -1: there is none. */
export const pageAt = (pages, id) => pages.findIndex(p => p.id === id || p.lesson === id);
/** What the lessons say, for the recorded voice and the tests. */
export const lessonSays = pages => [...new Set(pages.flatMap(p => p.acts).map(a => (typeof a === 'string' ? a : a.say)).filter(Boolean))];
