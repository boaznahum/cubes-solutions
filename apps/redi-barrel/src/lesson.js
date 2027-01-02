// The Tutorial (#230, #267): lessons whose pages look and run like those of the guiding (guide.js, script()), so app.js plays them as it plays a solve. All lessons together are one course, one after the other.
// A lesson opens in the middle of a step too: then only that one, and its last page leads back to the step. The Introduction opens over the first page of a new barrel.
// Each page has more than a page of the guiding: {id, lesson, nr, of, sides: the hidden sides to draw, grey: what is grey in it}. A link to one: #learn=moves.back, to the first page of a lesson: #learn=moves. An id never changes.
// Without a page: the tests use it too (test/lesson.mjs).
import { Barrel, inverse, words } from './barrel.js';
import { carried } from './draw.js';
import { SAY, STAGES, matters, script } from './guide.js';

export const LESSONS = { puzzle: 'Introduction', moves: 'Read the moves', steps: 'The three steps', flat: 'The flat side', place: 'Where does it belong?', twins: 'Two identical edges' };
/** The mixed barrel of the lessons, also the ready barrel of this id: it is written here too, so that the introduction never waits for cubes.json. */
export const TRIED = { id: 'c08', barrel: 'dvqxxkadnicdaiqaaqcv' };
/** The sentences that are only here; the others are the guiding's own (SAY). Word for word those of the other apps where they can be: the same words are the same clip. */
export const TELL = {
  kinds: 'This is the solved barrel. It has 20 pieces, of three kinds.', corner: 'A corner, highlighted in pink. There are eight.', edge: 'An edge, highlighted in pink. There are eight: four in the first layer and four in the last.', middle: 'A middle edge, highlighted in pink: it looks like an eye. There are four.',
  turn: 'Only corners turn, each by a third of a turn. The three edges round it go with it.', twist: 'Corners never change their place. They only twist.', show: 'So the corners always show you where each colour belongs.', plan: 'First layer, middle layer, last layer.',
  hole: 'Hold the barrel upright, with a small hole towards you. Three of the corners round it have a letter.', R: 'Corner R is at the top right, highlighted in cyan.', L: 'Corner L is at the top left, highlighted in cyan.', D: 'Corner D is at the bottom right, highlighted in cyan.',
  alone: 'The letter alone: clockwise, as you look straight at that corner.', other: 'With the small line: the same corner, the other way.', below: 'A corner at the bottom turns clockwise too, as you look straight at it.',
  places: 'The letters belong to the places. When you turn the whole barrel, other corners get them.', over: 'This is how you turn it over.', row: 'A row of moves: one after the other, from left to right.', button: 'The button Moves shows all moves with their letters.',
  done: 'This corner, highlighted in pink, is done: its flat side is on top.', twisted: 'This corner, highlighted in pink, is twisted: its flat side looks to the front.', only: 'Only corners have a flat side. Of an edge, look only at the colour.',
  five: 'Each colour has five pieces: two corners, the middle edge between them, and two edges.', next: 'The blue edge at the top front, highlighted in pink, has the blue corner, highlighted in cyan, on its right.', round: 'It is the same all round, in the first layer and in the last layer.', between: 'The blue middle edge, highlighted in pink, is between the two blue corners, highlighted in cyan.',
  twins: 'The two red edges, highlighted in pink, are identical. Every colour has two.', which: 'One is in the first layer, one in the last. It doesn\'t matter which.', swapped: 'So at the end two edges, highlighted in pink, can look swapped.', six: 'Step 3 has six moves for this.',
};
const pink = (...l) => l.map(at => ({ at, colour: 'orange' })), cyan = (...l) => l.map(at => ({ at, colour: 'cyan' })), turn = m => ({ move: m, say: SAY.move(m) });

/** All pages. whole: a mixed barrel, recipes: those of the guide: the goals of the steps are shown on that barrel as the guiding leaves it. */
export function course(whole, recipes) {
  const pages = [], solved = new Barrel(), up = words(recipes['up right']), swap = words(recipes['last two']);
  /** acts as in guide.js. What is drawn round the pieces at the end follows from them. */
  const page = (lesson, id, title, barrel, acts, more = {}) => {
    let marks = []; const before = [], turns = acts.filter(a => a.move).map(a => a.move);
    for (const [i, a] of acts.entries()) { if (a.marks) { marks = a.marks; if (!acts.slice(0, i).some(o => o.move)) before.splice(0, before.length, ...marks); } if (a.move) marks = carried(marks, a.move); }
    pages.push({ stage: 'lesson', lesson, id: `${lesson}.${id}`, round: pages.length, count: null, sides: '', title, acts, turn: turns, cube: barrel.copy(), after: barrel.copy().turn(turns.join(' ')), before, marks, wait: true, ...more });
  };
  const one = (m, ...say) => page('moves', m.replace("'", 'back'), m, solved, [...say.slice(0, -1), { say: say.at(-1), arrows: [['turn', m]] }, turn(m)], { big: true, sequence: [m], together: true });

  page('puzzle', 'pieces', 'The pieces', solved, [TELL.kinds, { say: TELL.corner, marks: pink('UFR'), rest: true }, { say: TELL.edge, marks: pink('UF'), rest: true }, { say: TELL.middle, marks: pink('FR'), rest: true }]);
  page('puzzle', 'turns', 'How it turns', solved, [{ say: TELL.turn, arrows: [['turn', 'R']] }, { move: 'R' }, { move: "R'" }, TELL.twist, TELL.show]);
  page('puzzle', 'plan', 'Three steps', whole, [TELL.plan]);

  page('moves', 'letters', 'The letters', solved, [TELL.hole, { say: TELL.R, marks: cyan('UFR') }, { say: TELL.L, marks: cyan('UFL') }, { say: TELL.D, marks: cyan('DFR') }]);
  one('R', TELL.alone); one("R'", TELL.other); one('D', TELL.below);
  page('moves', 'y', 'The whole barrel', solved, [TELL.places, { move: 'y', say: SAY.turnTo.y, arrows: [['turn', 'y']] }]);
  page('moves', 'flip', 'Turn it over', solved, [TELL.over, { move: 'flip', say: SAY.turnTo.flip, arrows: [['turn', 'flip']] }]);
  page('moves', 'row', recipes['up right'], solved, [TELL.row, ...up.map(turn), TELL.button], { big: true, sequence: up, together: true });

  const l = script(whole, recipes, 'beginner', { from: 'bank' });
  for (const [stage, goal] of [['1b', '1b'], ['2b', '2b'], ['3', '3']]) {
    const s = stage === '3' ? null : l.filter(s => s.stage === stage).pop(), [n] = STAGES[stage], b = s ? s.after : solved;
    page('steps', String(n), ['', 'The first layer', 'The middle layer', 'The last layer'][n], b, [['', 'Step 1: the first layer.', 'Step 2: the middle layer.', 'Step 3: the last layer.'][n], SAY.goal[goal], ...(n === 1 ? [SAY.grey] : [])], { grey: s && matters(stage, b) || null });
  }

  const tilted = ["R'", 'R'].map(m => solved.copy().turn(m)).find(b => b.flat('UFR') === 'front');
  page('flat', 'yes', 'A corner that is done', solved, [SAY.flatSide, { say: TELL.done, marks: pink('UFR'), rest: true }]);
  page('flat', 'no', 'A twisted corner', tilted, [{ say: TELL.twisted, marks: pink('UFR'), rest: true }, TELL.only]);

  const blue = solved.copy().turn('y');                                // the blue corners at the front right
  page('place', 'edge', 'An edge', blue, [TELL.five, { say: TELL.next, marks: [...pink('UF'), ...cyan('UFR')], rest: true }, TELL.round]);
  page('place', 'middle', 'A middle edge', blue, [{ say: TELL.between, marks: [...pink('FR'), ...cyan('UFR', 'DFR')], rest: true }]);

  page('twins', 'two', 'Two identical edges', solved, [{ say: TELL.twins, marks: pink('UF', 'DR'), rest: true }, TELL.which], { sides: 'D' });
  page('twins', 'swap', recipes['last two'], solved.copy().turn(inverse(recipes['last two'])), [{ say: TELL.swapped, marks: pink('UF', 'UL') }, { say: TELL.six, arrows: [['swap', 'UL', 'UF']] }, ...swap.map(turn)], { big: true, sequence: swap, together: true });
  for (const k of Object.keys(LESSONS)) { const its = pages.filter(p => p.lesson === k); its.forEach((p, i) => Object.assign(p, { nr: i + 1, of: its.length })); }
  pages.at(-1).end = true; return pages;
}
/** One lesson alone, opened in the middle of a step: after its last page the step goes on. */
export const alone = (pages, lesson) => pages.filter(p => p.lesson === lesson).map(p => ({ ...p, end: false }));
/** The page of a link; a lesson's name: its first page; -1: there is none. */
export const pageAt = (pages, id) => pages.findIndex(p => p.id === id || p.lesson === id);
/** What the lessons say, for the tests. */
export const lessonSays = pages => [...new Set(pages.flatMap(p => p.acts).map(a => (typeof a === 'string' ? a : a.say)).filter(Boolean))];
