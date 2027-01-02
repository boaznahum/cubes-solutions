// The Tutorial (#230, #267): lessons whose pages look and run like those of the guiding (guide.js, script()), so app.js plays them as it plays a solve. All lessons together are one course, one after the other.
// "Read the moves", "In its place?" and "The cube looks broken" open in the middle of a step too: then only that lesson, and its last page leads back to the step. The Introduction opens over the first page of a new cube.
// Each page has more than a page of the guiding: {id, lesson, nr, of, faces: the hidden faces to draw, grey: what is grey in it}. A link to one: #learn=moves.R2, to the first page of a lesson: #learn=moves. An id never changes.
// Without a page: the tests use it too (test/lesson.mjs).
import { CELLS, Cube, SOLVED, square } from './cube.js';
import { carried } from './draw.js';
import { SAY, STAGES, matters, names, script } from './guide.js';

export const LESSONS = { puzzle: 'Introduction', moves: 'Read the moves', steps: 'The three steps', places: 'In its place?', broken: 'The cube looks broken' };
/** The mixed cube of the lessons: the ready cube c08, written here too, so that the introduction never waits for cubes.json. */
export const TRIED = { id: 'c08', colours: 'GYWGRGOORYBOBYYWOWWBRRGB' };
/** The sentences that are only here; the others are the guiding's own (SAY). Word for word those of the 3x3 where they can be: the same words are the same clip. */
export const TELL = {
  kinds: 'This is the solved cube. It has eight corners, and nothing else.', corner: 'A corner, highlighted in pink, has three colours.', whole: 'A turn moves the whole piece. Its colours always stay together.',
  centres: 'It has no centres. So we compare a corner with the one beside it, or with the one below it.', plan: 'First the white layer. Then the yellow corners go to their places. Then we turn them.',
  letter: 'Each letter is one side of the cube.', RL: 'R is the right side, L is the left side.', UD: 'U is the top, D is the bottom.', FB: 'F is the front, B is the back.',
  alone: 'The letter alone: a quarter turn clockwise, as you look at that side.', line: 'With the small line: the same side, the other way.', two: 'With a 2: the same turn twice.',
  left: 'The left side, clockwise as you look from the left: in front it goes down.', top: 'The top, clockwise as you look from above: the front goes to the left.',
  small: 'A small letter turns the whole cube.', row: 'A row of moves: one after the other, from left to right.', button: 'The button Moves shows all moves with their letters.',
  turned: 'It may still be turned the wrong way. Only its colours count.',
  twoLeft: 'Two corners, highlighted in pink, still have to be turned. All else is right.', first: 'We turn the first corner.',
  why: 'The moves take some corners out of this layer. They come back with the last corner.', only: "Don't turn the whole cube. Only U' brings the next corner.",
  more: 'Now the same moves, until this corner has yellow on top too.', again: 'Yellow is not on top yet: the same moves once more.', back: 'The first layer is back.', last: 'One last turn of the top, and the cube is solved.',
};
const orange = ats => ats.map(at => ({ at, colour: 'orange' })), cyan = faces => ({ ids: CELLS.filter(id => faces.includes(id[0])), colour: 'cyan' }), turn = m => ({ move: m, say: SAY.move(m) }), TWIST = ["R'", "D'", 'R', 'D'];
const times = (l, n) => Array.from({ length: n }, () => l).flat(), undo = l => [...l].reverse().map(m => (m[1] === '2' ? m : m[1] ? m[0] : m + "'"));

/** All pages. whole: the squares of a mixed cube, rules: the guide's cases: the goals of the steps are shown on that cube as the guiding leaves it. */
export function course(whole, rules) {
  const pages = [], white = new Cube(SOLVED).turn('z2'), yellow = white.copy().turn('x2');
  /** acts as in guide.js. What is drawn round the pieces at the end follows from them. */
  const page = (lesson, id, title, cube, acts, more = {}) => {
    let marks = []; const before = [], turns = acts.filter(a => a.move).map(a => a.move);
    for (const [i, a] of acts.entries()) { if (a.marks) { marks = a.marks; if (!acts.slice(0, i).some(o => o.move)) before.splice(0, before.length, ...marks); } if (a.move) marks = carried(marks, a.move); }
    pages.push({ stage: 'lesson', lesson, id: `${lesson}.${id}`, round: pages.length, count: null, faces: '', title, acts, turn: turns, cube: cube.copy(), after: cube.copy().turn(turns.join(' ')), before, marks, wait: true, ...more });
  };
  const one = (id, m, words, faces = '') => page('moves', id, m, white, [...words.slice(0, -1), { say: words[words.length - 1], arrows: [['layer', m]] }, turn(m)], { big: true, sequence: [m], together: true, faces });

  page('puzzle', 'corners', 'The corners', white, [TELL.kinds, { say: TELL.corner, marks: orange(['UFR']), rest: true }, TELL.whole, { move: 'U' }, { move: "U'" }], { faces: 'L' });
  page('puzzle', 'centres', 'No centres', white, [TELL.centres, { say: SAY.fit, marks: orange(['UFL', 'UFR']), rest: true }], { faces: 'L' });
  page('puzzle', 'plan', 'Three steps', new Cube(whole), [TELL.plan]);

  page('moves', 'letters', 'The letters', white, [TELL.letter, ...['RL', 'UD', 'FB'].map(k => ({ say: TELL[k], marks: [cyan(k)] }))], { faces: 'LBD' });
  one('R', 'R', [TELL.alone]); one('Rp', "R'", [TELL.line]); one('R2', 'R2', [TELL.two]); one('L', 'L', [TELL.left], 'L'); one('U', 'U', [TELL.top]);
  page('moves', 'y', 'y', white, [TELL.small, { move: 'y', say: SAY.turnTo.y, arrows: [['layer', 'y']] }], { big: true, sequence: ['y'], together: true });
  page('moves', 'row', "R U R'", white, [TELL.row, turn('R'), turn('U'), turn("R'"), TELL.button], { big: true, sequence: ['R', 'U', "R'"], together: true });

  const l = script(new Cube(whole), rules, 'beginner', { from: 'bank' });
  for (const [stage, words] of [['next', 'first'], ['places', 'places'], ['twist', 'twist']]) {
    const s = stage === 'twist' ? null : l.filter(s => s.stage === stage).pop(), [n, title] = STAGES[stage];
    page('steps', String(n), title, s ? s.after : yellow, [SAY.step[words], SAY.goal[words], ...(n === 1 ? [SAY.grey] : [])], { grey: s && matters(s) || null });
  }

  const way = [...times(TWIST, 2), "U'", ...times(TWIST, 4), 'U'], start = yellow.copy().turn(undo(way).join(' ')), at = k => start.copy().turn(way.slice(0, k).join(' ')), silent = l => l.map(move => ({ move }));
  /** A corner of the top and the one below it, as in Step 2: the colours that say whether it is in its place */
  const both = c => { const of = (at, not) => [...at].filter(f => c.see(at, f) !== not), up = of('UFR', 'Y'), low = of('DFR', 'W'), said = (at, l) => names(l.map(f => c.see(at, f)).join('')), a = { ids: up.map(f => square('UFR', f)), colour: 'orange' }, b = { ids: low.map(f => square('DFR', f)), colour: 'cyan' }; return [{ say: SAY.above(...said('UFR', up)), marks: [a] }, { say: SAY.below(...said('DFR', low)), marks: [a, b], rest: true }]; };
  const turned = at(0), away = yellow.copy().turn('U');
  page('places', 'yes', 'In its place', turned, [SAY.compare, ...both(turned), SAY.sameTwo, TELL.turned]);
  page('places', 'no', 'Not in its place', away, [...both(away), SAY.notSame, SAY.others4]);

  page('broken', 'two', 'Two corners are left', at(0), [{ say: TELL.twoLeft, marks: orange(['UFR', 'UFL']), rest: true }], { faces: 'L' });
  const row = (id, from, acts) => page('broken', id, '', at(from), acts, { big: true, sequence: way.slice(from, from + 8), together: true, faces: 'L' });
  row('first', 0, [{ say: TELL.first, marks: orange(['UFR']) }, ...silent(way.slice(0, 8)), SAY.broken]);
  page('broken', 'keep', 'Keep going', at(8), [TELL.why, TELL.only, { move: "U'", say: SAY.move("U'") }], { faces: 'L' });
  row('next', 9, [{ say: TELL.more, marks: orange(['UFR']) }, ...silent(way.slice(9, 17))]);
  row('again', 17, [{ say: TELL.again, marks: orange(['UFR']) }, ...silent(way.slice(17, 25)), TELL.back]);
  page('broken', 'back', 'It comes back', at(25), [TELL.last, turn('U')], { end: true, faces: 'L' });
  for (const k of Object.keys(LESSONS)) { const its = pages.filter(p => p.lesson === k); its.forEach((p, i) => Object.assign(p, { nr: i + 1, of: its.length })); }
  return pages;
}
/** One lesson alone, opened in the middle of a step: after its last page the step goes on. */
export const alone = (pages, lesson) => pages.filter(p => p.lesson === lesson).map(p => ({ ...p, end: false }));
/** The page of a link; a lesson's name: its first page; -1: there is none. */
export const pageAt = (pages, id) => pages.findIndex(p => p.id === id || p.lesson === id);
/** What the lessons say, for the recorded voice and the tests. */
export const lessonSays = pages => [...new Set(pages.flatMap(p => p.acts).map(a => (typeof a === 'string' ? a : a.say)).filter(Boolean))];
