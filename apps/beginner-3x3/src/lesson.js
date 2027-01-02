// The Tutorial (#230, #267): lessons whose pages look and run like those of the guiding (guide.js, script()), so app.js plays them as it plays a solve. All lessons together are one course, one after the other.
// "Read the moves" and "The cube looks broken" open in the middle of a step too: then only that lesson, and its last page leads back to the step.
// Each page has more than a page of the guiding: {id, lesson, nr, of, faces: the hidden faces to draw, grey: what is grey in it}. A link to one: #learn=moves.R2, to the first page of a lesson: #learn=moves. An id never changes.
// Without a page: the tests use it too (test/lesson.mjs).
import { Cube, SOLVED } from './cube.js';
import { carried } from './draw.js';
import { SAY, STAGES, matters, script } from './guide.js';

export const LESSONS = { puzzle: 'Introduction', moves: 'Read the moves', steps: 'The six steps', broken: 'The cube looks broken' };
/** The sentences that are only here; the others are the guiding's own (SAY). */
export const TELL = {
  kinds: 'This is the solved cube. It has three kinds of pieces.', centre: 'A centre, highlighted in cyan, has one colour: the colour of its face.', stay: 'When a face turns, its centre stays in the middle.',
  edge: 'An edge, highlighted in pink, has two colours. There are twelve.', corner: 'A corner, highlighted in pink, has three colours. There are eight.', whole: 'A turn moves the whole piece. Its colours always stay together.',
  place: 'The place of a piece is between the centres of its colours.', home: 'Now it is in its place.', pairs: 'Opposite colours: white and yellow, blue and green, red and orange.',
  letter: 'Each letter is one side of the cube.', RL: 'R is the right side, L is the left side.', UD: 'U is the top, D is the bottom.', FB: 'F is the front, B is the back.',
  alone: 'The letter alone: a quarter turn clockwise, as you look at that side.', line: 'With the small line: the same side, the other way.', two: 'With a 2: the same turn twice.',
  left: 'The left side, clockwise as you look from the left: in front it goes down.', top: 'The top, clockwise as you look from above: the front goes to the left.',
  small: 'A small letter turns the whole cube.', row: 'A row of moves: one after the other, from left to right.', button: 'The button Moves shows all moves with their letters.',
  twoLeft: 'Two corners, highlighted in pink, still have to be turned. All else is right.', first: 'We turn the first corner.', normal: 'Now the first two layers look broken. That is normal.',
  why: 'The moves take some pieces out of these layers. They come back with the last corner.', only: "Don't turn the whole cube. Only U' brings the next corner.",
  more: 'Now the same moves, until this corner has yellow on top too.', again: 'Yellow is not on top yet: the same moves once more.', whole2: 'The first two layers are back.', last: 'One last turn of the top, and the cube is solved.',
};
const orange = ats => ats.map(at => ({ at, colour: 'orange' })), cyan = ids => ({ ids, colour: 'cyan' }), turn = m => ({ move: m, say: SAY.move(m) }), TWIST = ["R'", "D'", 'R', 'D'];
const times = (l, n) => Array.from({ length: n }, () => l).flat(), undo = l => [...l].reverse().map(m => (m[1] === '2' ? m : m[1] ? m[0] : m + "'"));

/** All pages. whole: the squares of a mixed cube, rules: the guide's cases (simple.js): the goals of the steps are shown on that cube as the guiding leaves it. */
export function course(whole, rules) {
  const pages = [], white = new Cube(SOLVED).turn('z2'), yellow = white.copy().turn('x2');
  /** acts as in guide.js. What is drawn round the pieces at the end follows from them. */
  const page = (lesson, id, title, cube, acts, more = {}) => {
    let marks = []; const before = [], turns = acts.filter(a => a.move).map(a => a.move);
    for (const [i, a] of acts.entries()) { if (a.marks) { marks = a.marks; if (!acts.slice(0, i).some(o => o.move)) before.splice(0, before.length, ...marks); } if (a.move) marks = carried(marks, a.move); }
    pages.push({ stage: 'lesson', lesson, id: `${lesson}.${id}`, round: pages.length, base: 'W', count: null, faces: '', title, acts, turn: turns, cube: cube.copy(), after: cube.copy().turn(turns.join(' ')), before, marks, wait: true, ...more });
  };
  const one = (id, m, words, faces = '') => page('moves', id, m, white, [...words.slice(0, -1), { say: words[words.length - 1], arrows: [['layer', m]] }, turn(m)], { big: true, sequence: [m], together: true, faces });

  page('puzzle', 'centre', 'The centres', white, [TELL.kinds, { say: TELL.centre, marks: [cyan(['U22', 'F22', 'R22'])], rest: true }, TELL.stay, { move: 'R' }, { move: "R'" }]);
  page('puzzle', 'edge', 'An edge', white, [{ say: TELL.edge, marks: orange(['UF']), rest: true }]);
  page('puzzle', 'corner', 'A corner', white, [{ say: TELL.corner, marks: orange(['UFR']), rest: true }, TELL.whole, { move: 'U' }], { faces: 'L' });
  page('puzzle', 'place', 'The place of a piece', white.copy().turn('U'), [{ say: TELL.place, marks: [cyan(['U22', 'F22', 'R22']), ...orange(['UFL'])], rest: true }, { move: "U'" }, TELL.home], { faces: 'L' });
  page('puzzle', 'pairs', 'Opposite colours', white, [TELL.pairs, { rest: true }], { faces: 'LBD' });
  page('puzzle', 'plan', 'Six steps', yellow.copy().turn("R U R' U' F2 L D"), [SAY.plan]);

  const sides = [['RL', ['R22', 'L22']], ['UD', ['U22', 'D22']], ['FB', ['F22', 'B22']]];
  page('moves', 'letters', 'The letters', white, [TELL.letter, ...sides.map(([k, ids]) => ({ say: TELL[k], marks: [cyan(ids)] }))], { faces: 'LBD' });
  one('R', 'R', [TELL.alone]); one('Rp', "R'", [TELL.line]); one('R2', 'R2', [TELL.two]); one('L', 'L', [TELL.left], 'L'); one('U', 'U', [TELL.top]);
  page('moves', 'y', 'y', white, [TELL.small, { move: 'y', say: SAY.turnTo.y, arrows: [['layer', 'y']] }], { big: true, sequence: ['y'], together: true });
  page('moves', 'row', "R U R'", white, [TELL.row, turn('R'), turn('U'), turn("R'"), TELL.button], { big: true, sequence: ['R', 'U', "R'"], together: true });

  const l = script(new Cube(whole), rules, 'beginner', { from: 'bank' }), done = stage => l.filter(s => s.stage === stage).pop();
  for (const [stage, [n, title]] of Object.entries(STAGES)) { const s = stage === 'twist' ? null : done(stage), k = { up: '4a', sides: '4b' }[stage] || n; page('steps', k, title, s ? s.after : yellow, [SAY.step[stage], SAY.goal[stage], ...(stage === 'cross' ? [SAY.grey] : [])], { grey: s && matters(s) || null }); }

  const way = [...times(TWIST, 2), "U'", ...times(TWIST, 4), 'U'], start = yellow.copy().turn(undo(way).join(' ')), at = k => start.copy().turn(way.slice(0, k).join(' ')), silent = l => l.map(move => ({ move }));
  page('broken', 'two', 'Two corners are left', at(0), [{ say: TELL.twoLeft, marks: orange(['UFR', 'UFL']), rest: true }], { faces: 'L' });
  const row = (id, from, acts) => page('broken', id, '', at(from), acts, { big: true, sequence: way.slice(from, from + 8), together: true, faces: 'L' });
  row('first', 0, [{ say: TELL.first, marks: orange(['UFR']) }, ...silent(way.slice(0, 8)), TELL.normal]);
  page('broken', 'keep', 'Keep going', at(8), [TELL.why, TELL.only, { move: "U'", say: SAY.move("U'") }], { faces: 'L' });
  row('next', 9, [{ say: TELL.more, marks: orange(['UFR']) }, ...silent(way.slice(9, 17))]);
  row('again', 17, [{ say: TELL.again, marks: orange(['UFR']) }, ...silent(way.slice(17, 25)), TELL.whole2]);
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
