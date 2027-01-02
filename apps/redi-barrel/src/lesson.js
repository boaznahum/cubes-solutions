// The Tutorial (#230, #267): lessons whose pages look and run like those of the guiding (guide.js, script()), so app.js plays them as it plays a solve. All lessons together are one course, one after the other.
// A lesson opens in the middle of a step too: then only that one, and its last page leads back to the step. The Introduction opens over the first page of a new barrel.
// Each page has more than a page of the guiding: {id, lesson, nr, of, sides: the hidden sides to draw, grey: what is grey in it}. A link to one: #learn=moves.1i, to the first page of a lesson: #learn=moves. An id never changes.
// Without a page: the tests use it too (test/lesson.mjs).
import { Barrel, words } from './barrel.js';
import { carried } from './draw.js';
import { SAY, STAGES, matters, script } from './guide.js';

export const LESSONS = { puzzle: 'Introduction', moves: 'Read the moves', steps: 'The three steps', flat: 'Does it lie flat?', place: 'Where does it belong?', launch: 'The launch position' };
/** The mixed barrel of the lessons, also the ready barrel of this id: it is written here too, so that the introduction never waits for cubes.json. */
export const TRIED = { id: 'c08', barrel: 'dvqxxkadnicdaiqaaqcv' };
/** The sentences that are only here; the others are the guiding's own (SAY). Word for word those of the other apps where they can be: the same words are the same clip. */
export const TELL = {
  kinds: 'This is the solved barrel. It has 20 pieces, of three kinds.', corner: 'A corner, highlighted in pink. There are eight.', end: 'An end edge, highlighted in pink. There are eight, four at each end.', long: 'A long edge, highlighted in pink. There are four, all on the side.',
  turn: 'Only corners turn, each by a third of a turn. The three edges round it go with it.', twist: 'Corners never change their place. They only twist.', show: 'So the corners always show you where each colour belongs.', plan: 'First one end. Then the long edges. Then the last end.',
  hole: 'Hold the barrel upright, with a small hole towards you. The four corners round it have numbers.', one: 'Corner 1 is at the top right, highlighted in cyan.', two: 'Corner 2 is at the top left, highlighted in cyan.', three: 'Corner 3 is at the bottom right, highlighted in cyan.', four: 'Corner 4 is at the bottom left, highlighted in cyan.',
  alone: 'The number alone: clockwise, as you look straight at that corner.', other: 'With an i: the same corner, the other way.', below: 'A corner at the bottom turns clockwise too, as you look straight at it.',
  places: 'The numbers belong to the places. When you turn the whole barrel, other corners get them.', over: 'This is how you turn it over.', row: 'A row of moves: one after the other, from left to right.', button: 'The button Moves shows all moves with their numbers.',
  lies: 'This corner, highlighted in pink, lies flat: its flat side is part of the end of the barrel.', not: 'This corner, highlighted in pink, doesn\'t lie flat: its flat side looks to the front.', edge: 'This end edge, highlighted in pink, doesn\'t lie flat either.', bumps: 'A mixed barrel has bumps and gaps. That is normal.',
  five: 'Each colour has five pieces: two corners, the long edge between them, and two end edges.', next: 'The blue end edge, highlighted in pink, is next to the blue corner, highlighted in cyan: clockwise, as you look at that end.', between: 'The blue long edge, highlighted in pink, is between the two blue corners, highlighted in cyan.',
  launch: 'The launch position is the long place at the front left, highlighted in cyan.', from: 'From there four moves take an end edge up to the top left.', fits: 'Flat side to the left: this is the right one.',
};
const pink = (...l) => l.map(at => ({ at, colour: 'orange' })), cyan = (...l) => l.map(at => ({ at, colour: 'cyan' })), turn = m => ({ move: m, say: SAY.move(m) });

/** All pages. whole: a mixed barrel, recipes: those of the guide: the goals of the steps are shown on that barrel as the guiding leaves it. */
export function course(whole, recipes) {
  const pages = [], solved = new Barrel(), lift = words(recipes.lift), inverse = [...lift].reverse().map(m => (m.endsWith('i') ? m[0] : m + 'i'));
  /** acts as in guide.js. What is drawn round the pieces at the end follows from them. */
  const page = (lesson, id, title, barrel, acts, more = {}) => {
    let marks = []; const before = [], turns = acts.filter(a => a.move).map(a => a.move);
    for (const [i, a] of acts.entries()) { if (a.marks) { marks = a.marks; if (!acts.slice(0, i).some(o => o.move)) before.splice(0, before.length, ...marks); } if (a.move) marks = carried(marks, a.move); }
    pages.push({ stage: 'lesson', lesson, id: `${lesson}.${id}`, round: pages.length, count: null, sides: '', title, acts, turn: turns, cube: barrel.copy(), after: barrel.copy().turn(turns.join(' ')), before, marks, wait: true, ...more });
  };
  const one = (m, ...say) => page('moves', m, m, solved, [...say.slice(0, -1), { say: say.at(-1), arrows: [['turn', m]] }, turn(m)], { big: true, sequence: [m], together: true });

  page('puzzle', 'pieces', 'The pieces', solved, [TELL.kinds, { say: TELL.corner, marks: pink('UFR'), rest: true }, { say: TELL.end, marks: pink('UF'), rest: true }, { say: TELL.long, marks: pink('FR'), rest: true }]);
  page('puzzle', 'turns', 'How it turns', solved, [{ say: TELL.turn, arrows: [['turn', '1']] }, { move: '1' }, { move: '1i' }, TELL.twist, TELL.show]);
  page('puzzle', 'plan', 'Three steps', whole, [TELL.plan]);

  page('moves', 'numbers', 'The numbers', solved, [TELL.hole, { say: TELL.one, marks: cyan('UFR') }, { say: TELL.two, marks: cyan('UFL') }, { say: TELL.three, marks: cyan('DFR') }, { say: TELL.four, marks: cyan('DFL') }]);
  one('1', TELL.alone); one('1i', TELL.other); one('4', TELL.below);
  page('moves', 'y', 'The whole barrel', solved, [TELL.places, { move: 'y', say: SAY.turnTo.y, arrows: [['turn', 'y']] }]);
  page('moves', 'flip', 'Turn it over', solved, [TELL.over, { move: 'flip', say: SAY.turnTo.flip, arrows: [['turn', 'flip']] }]);
  page('moves', 'row', recipes.lift, solved, [TELL.row, ...lift.map(turn), TELL.button], { big: true, sequence: lift, together: true });

  const l = script(whole, recipes, 'beginner', { from: 'bank' });
  for (const [stage, goal] of [['1b', '1b'], ['2b', '2b'], ['3', '3']]) {
    const s = stage === '3' ? null : l.filter(s => s.stage === stage).pop(), [n] = STAGES[stage], b = s ? s.after : solved;
    page('steps', String(n), ['', 'The first end', 'The long edges', 'The last end'][n], b, [['', 'Step 1: the first end.', 'Step 2: the long edges.', 'Step 3: the last end.'][n], SAY.goal[goal], ...(n === 1 ? [SAY.grey] : [])], { grey: s && matters(stage, b) || null });
  }

  const tilted = ['1', '1i'].map(m => solved.copy().turn(m)).find(b => b.flat('UFR') === 'front');
  page('flat', 'yes', 'It lies flat', solved, [SAY.flatSide, { say: TELL.lies, marks: pink('UFR'), rest: true }]);
  page('flat', 'no', 'It doesn\'t lie flat', tilted, [{ say: TELL.not, marks: pink('UFR'), rest: true }, { say: TELL.edge, marks: pink(['UF', 'UR'].find(p => tilted.shape(p) === 'end edge' && tilted.flat(p) !== 'up') || 'UF'), rest: true }, TELL.bumps]);

  page('place', 'end', 'An end edge', solved, [TELL.five, { say: TELL.next, marks: [...pink('UL'), ...cyan('UFL')], rest: true }]);
  page('place', 'long', 'A long edge', solved, [{ say: TELL.between, marks: [...pink('FL'), ...cyan('UFL', 'DFL')], rest: true }]);

  const waits = solved.copy().turn(inverse.join(' '));                 // one recipe before the end: the blue end edge is in the launch position
  page('launch', 'here', 'The launch position', waits, [{ say: TELL.launch, marks: cyan('FL') }, TELL.fits, { say: TELL.from, arrows: [['to', 'FL', 'UL']] }]);
  page('launch', 'up', recipes.lift, waits, [{ say: SAY.launch, marks: [...cyan('UL'), ...pink('FL')] }, SAY.lift, { say: SAY.moves, arrows: [['to', 'FL', 'UL']] }, ...lift.map(turn)], { big: true, sequence: lift, together: true });
  for (const k of Object.keys(LESSONS)) { const its = pages.filter(p => p.lesson === k); its.forEach((p, i) => Object.assign(p, { nr: i + 1, of: its.length })); }
  pages.at(-1).end = true; return pages;
}
/** One lesson alone, opened in the middle of a step: after its last page the step goes on. */
export const alone = (pages, lesson) => pages.filter(p => p.lesson === lesson).map(p => ({ ...p, end: false }));
/** The page of a link; a lesson's name: its first page; -1: there is none. */
export const pageAt = (pages, id) => pages.findIndex(p => p.id === id || p.lesson === id);
/** What the lessons say, for the tests. */
export const lessonSays = pages => [...new Set(pages.flatMap(p => p.acts).map(a => (typeof a === 'string' ? a : a.say)).filter(Boolean))];
