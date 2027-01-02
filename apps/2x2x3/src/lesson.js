// The Tutorial (#230, #267): lessons whose pages look and run like those of the guiding (guide.js, script()), so app.js plays them as it plays a solve. All lessons together are one course, one after the other.
// "Read the moves", "What is a pair?", "Does it fit?" and "The cube looks broken" open in the middle of a step too: then only that lesson, and its last page leads back to the step. The Introduction opens over the first page of a new cube.
// Each page has more than a page of the guiding: {id, lesson, nr, of, faces: the hidden faces to draw, grey: what is grey in it}. A link to one: #learn=moves.R2, to the first page of a lesson: #learn=moves. An id never changes.
// Without a page: the tests use it too (test/lesson.mjs).
import { CELLS, Cube, SOLVED, square } from './cube.js';
import { carried } from './draw.js';
import { SAY, STAGES, matters, names, script } from './guide.js';

export const LESSONS = { puzzle: 'Introduction', moves: 'Read the moves', steps: 'The three steps', pairs: 'What is a pair?', fit: 'Does it fit?', broken: 'The cube looks broken' };
/** The mixed cube of the lessons, also the ready cube of this id: it is written here too, so that the introduction never waits for cubes.json. */
export const TRIED = { id: 'c08', colours: 'OOROGBWYYWOBORRGGGBGOBRBGBRRWWYY' };
/** The sentences that are only here; the others are the guiding's own (SAY). Word for word those of the other apps where they can be: the same words are the same clip. */
export const TELL = {
  kinds: 'This is the solved cube: a tower of three layers. It has eight corners and four middle pieces, and nothing else.', corner: 'A corner, highlighted in pink, has three colours.', mid: 'A middle piece, highlighted in pink, has two colours.', whole: 'A turn moves the whole piece. Its colours always stay together.',
  small: 'White and yellow are only on the two small faces.', half: 'The sides turn only by half. Only the layers turn by a quarter.', plan: 'First four whites on top. Then the corners in order. Then the middle layer.',
  letter: 'Each letter is one side or one layer of the cube.', UD: 'U is the top layer, D is the bottom layer.', E: 'E is the middle layer.', RF: 'R is the right side, F is the front.',
  alone: 'The letter alone: a quarter turn clockwise, as you look at that side.', line: 'With the small line: the same layer, the other way.', two: 'With a 2: the same turn twice.',
  down: 'D, clockwise as you look from below: the front goes to the right.', likeD: 'E turns the same way as D.', side: 'The sides always have a 2: half a turn.',
  letters: 'A small letter turns the whole cube.', row: 'A row of moves: one after the other, from left to right.', button: 'The button Moves shows all moves with their letters.',
  noPair: 'Here the two stickers have two colours: no pair.', middleNo: "The middle layer doesn't count here.",
last2: 'Two middle pieces, highlighted in pink, must change places. All else is right.', begin: 'These six moves swap them.', keep: 'Now the corners are in the wrong places too. That is expected: go on.', back: 'The corners are back, and the two middle pieces have changed places.',
};
const pink = ids => [{ ids, colour: 'orange' }], orange = ats => ats.map(at => ({ at, colour: 'orange' })), cyan = ids => ({ ids, colour: 'cyan' }), turn = m => ({ move: m, say: SAY.move(m) });

/** All pages. whole: the squares of a mixed cube, rules: the guide's cases: the goals of the steps are shown on that cube as the guiding leaves it. */
export function course(whole, rules) {
  const pages = [], solved = new Cube(SOLVED);
  /** acts as in guide.js. What is drawn round the pieces at the end follows from them. */
  const page = (lesson, id, title, cube, acts, more = {}) => {
    let marks = []; const before = [], turns = acts.filter(a => a.move).map(a => a.move);
    for (const [i, a] of acts.entries()) { if (a.marks) { marks = a.marks; if (!acts.slice(0, i).some(o => o.move)) before.splice(0, before.length, ...marks); } if (a.move) marks = carried(marks, a.move); }
    pages.push({ stage: 'lesson', lesson, id: `${lesson}.${id}`, round: pages.length, count: null, faces: '', title, acts, turn: turns, cube: cube.copy(), after: cube.copy().turn(turns.join(' ')), before, marks, wait: true, ...more });
  };
  const one = (id, m, words, faces = '') => page('moves', id, m, solved, [...words.slice(0, -1), { say: words[words.length - 1], arrows: [m[1] === '2' && 'RF'.includes(m[0]) ? ['half', m] : ['layer', m]] }, turn(m)], { big: true, sequence: [m], together: true, faces });
  const onLayer = y => CELLS.filter(id => (y ? id[0] === y || 'FRBL'.includes(id[0]) && id[1] === (y === 'U' ? '1' : '3') : 'FRBL'.includes(id[0]) && id[1] === '2'));

  page('puzzle', 'corners', 'The pieces', solved, [TELL.kinds, { say: TELL.corner, marks: orange(['UFR']), rest: true }, { say: TELL.mid, marks: orange(['FR']), rest: true }]);
  page('puzzle', 'turns', 'How it turns', solved, [TELL.whole, { say: TELL.small, marks: [] }, TELL.half, { move: 'R2' }, { move: 'R2' }, { move: 'U' }, { move: "U'" }], { faces: 'D' });
  page('puzzle', 'plan', 'Three steps', new Cube(whole), [TELL.plan]);

  page('moves', 'letters', 'The letters', solved, [TELL.letter, { say: TELL.UD, marks: [cyan([...onLayer('U'), ...onLayer('D')])] }, { say: TELL.E, marks: [cyan(onLayer())] }, { say: TELL.RF, marks: [cyan(CELLS.filter(id => 'RF'.includes(id[0])))] }]);
  one('U', 'U', [TELL.alone]); one('Up', "U'", [TELL.line]); one('U2', 'U2', [TELL.two]); one('D', 'D', [TELL.down]); one('E', 'E', [TELL.likeD]); one('R2', 'R2', [TELL.side]); one('F2', 'F2', [TELL.side]);
  page('moves', 'y', 'y', solved, [TELL.letters, { move: 'y', say: SAY.turnTo.y, arrows: [['layer', 'y']] }], { big: true, sequence: ['y'], together: true });
  page('moves', 'z2', 'z2', solved, [{ move: 'z2', say: SAY.turnTo.z2, arrows: [['layer', 'z2']] }], { big: true, sequence: ['z2'], together: true });
  page('moves', 'row', 'R2 D R2', solved, [TELL.row, turn('R2'), turn('D'), turn('R2'), TELL.button], { big: true, sequence: ['R2', 'D', 'R2'], together: true });

  const l = script(new Cube(whole), rules, 'beginner', { from: 'bank' });
  for (const stage of ['white', 'last', 'middle']) {
    const s = stage === 'middle' ? null : l.filter(s => s.stage === stage).pop(), [n, title] = STAGES[stage];
    page('steps', String(n), title, s ? s.after : solved, [n === 2 ? SAY.step.first : SAY.step[stage], n === 2 ? SAY.goal.first : SAY.goal[stage], ...(n === 1 ? [SAY.grey] : [])], { grey: s && matters(s) || null });
  }

  const top = f => ['11', '12'].map(k => f + k), two = new Cube(SOLVED).turn('E').turn((rules.find(r => r.case === '2 one pair') || { moves: [] }).moves.join(' ')), grey = matters({ stage: 'last' });
  page('pairs', 'yes', 'A pair', solved, [SAY.pair, { say: SAY.here, marks: pink(top('F')), rest: true }, TELL.middleNo], { grey });
  const no = ['R', 'F'].find(f => two.colours[f + '11'] !== two.colours[f + '12']);
  page('pairs', 'no', 'No pair', two, [{ say: TELL.noPair, marks: pink(top(no)), rest: true }, SAY.all], { grey, faces: 'LB' });

  /** A middle piece at the front right and the corners above and below it. */
  const both = c => { const [a, b] = ['F', 'R'].map(f => c.see('FR', f)), [d, e] = ['F', 'R'].map(f => c.see('DFR', f)), its = orange(['FR']); return [{ say: SAY.piece(...names(a + b)), marks: its }, { say: SAY.corners(...names(d + e)), marks: [...its, cyan(['UFR', 'DFR'].flatMap(at => [square(at, 'F'), square(at, 'R')]))], rest: true }]; };
  const swap = rules.find(r => r.case === '3 two side').moves, wrong = solved.copy().turn(swap.join(' '));
  page('fit', 'yes', 'It fits', solved, [SAY.fit, ...both(solved), SAY.both]);
  page('fit', 'no', "It doesn't fit", wrong, [...both(wrong), SAY[fitWord(wrong)], SAY.others]);

  page('broken', 'two', 'Two are left', wrong, [{ say: TELL.last2, marks: orange(['FR', 'BR']), rest: true }]);
  page('broken', 'half', '', wrong, [{ say: TELL.begin, marks: orange(['FR', 'BR']) }, ...swap.slice(0, 3).map(move => ({ move })), TELL.keep], { big: true, sequence: swap, together: true });
  page('broken', 'back', '', wrong.copy().turn(swap.slice(0, 3).join(' ')), [...swap.slice(3).map(move => ({ move })), TELL.back], { big: true, sequence: swap, together: true, end: true, done: false });
  for (const k of Object.keys(LESSONS)) { const its = pages.filter(p => p.lesson === k); its.forEach((p, i) => Object.assign(p, { nr: i + 1, of: its.length })); }
  return pages;
}
/** Which sentence says whether the middle piece at the front right fits. */
export function fitWord(c) { const a = ['F', 'R'].map(f => c.see('FR', f)), b = ['F', 'R'].map(f => c.see('DFR', f)), same = a.filter(x => b.includes(x)).length; return a.join() === b.join() ? 'both' : same === 2 ? 'flipped' : same ? 'half' : 'neither'; }
/** One lesson alone, opened in the middle of a step: after its last page the step goes on. */
export const alone = (pages, lesson) => pages.filter(p => p.lesson === lesson).map(p => ({ ...p, end: false }));
/** The page of a link; a lesson's name: its first page; -1: there is none. */
export const pageAt = (pages, id) => pages.findIndex(p => p.id === id || p.lesson === id);
/** What the lessons say, for the tests. */
export const lessonSays = pages => [...new Set(pages.flatMap(p => p.acts).map(a => (typeof a === 'string' ? a : a.say)).filter(Boolean))];
