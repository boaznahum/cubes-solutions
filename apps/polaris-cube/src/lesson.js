// The lessons: the puzzle and how it moves, before the steps; and in Step 2 the algorithm on a solved cube, and what to do about a wrong corner. Steps as in script.js, on a solved cube, and nearly every sentence is the guide's own (SAY.guide).
// The page plays them like the guiding (app.js). shown: only these pieces have their colour from this sentence on, the others are grey. last: the lesson ends here, and Next leaves it.
import { cap, nameOf, solved, step as move } from './cube.js';
import { GUIDE } from './guide.js';
import { SAY } from './say.js';
import { NAMED, short } from './notation.js';
import { pieceAt } from './script.js';
import { leafPlace } from './see.js';
import { CLOSE, OPEN, act } from './way.js';
/** name: [its title, where Next goes from its last page] */
export const LESSONS = { puzzle: ['The puzzle and how it moves', 'step'], solved: ['See it on a solved cube', 'cube'], wrong: ['If you lose your place', 'cube'], moves: ['The moves and their names', 'step'] };
const G = SAY.guide, L = SAY.lesson, FOUR = [{ turn: "URF'" }, { turn: 'ULF' }, { turn: 'URF' }, { turn: "ULF'" }].map(act), HALF = act({ hold: 'UB' });

export function lesson(name) {
  const steps = [], part = LESSONS[name][0]; let cube = name === 'wrong' ? move(solved(), OPEN).next : solved();
  const page = (title, acts, more = {}) => {
    const turn = acts.filter(a => a.move).map(a => a.move), before = cube, shown = acts.filter(a => a.shown !== undefined).at(-1)?.shown; turn.forEach(m => { cube = move(cube, m).next; });
    steps.push({ title, part: '', acts, stage: name, round: steps.length, count: null, before: [], marks: acts.filter(a => a.marks).at(-1)?.marks || [], wait: true, colour3: shown || null, ...more, turn, cube: before, after: cube });
  };
  const only = l => q => l.includes(q), all = kind => Object.keys(cube.pose).filter(q => q.startsWith(kind)), front = kind => only(all(kind).filter(q => GUIDE.pieces[q].colours.includes('F')));      // front: the pieces that show on the front of the solved cube
  ({ puzzle, solved: demo, wrong, moves })[name](); steps.at(-1).last = true; return steps;

  function puzzle() {
    page('Check your puzzle', [G.face, { say: G.parts, shown: front('star') }, { say: G.parts4, shown: front('corner') }, { say: G.parts8, shown: front('leaf') }]);
    page('The names', [{ say: G.corner, shown: only(['corner:URF']) }, G.corner3, { say: G.star, shown: only(['star:F']) }, G.star6, { say: G.leafIs, shown: only([all('leaf:URF').find(q => GUIDE.pieces[q].colours.includes('U') && GUIDE.pieces[q].colours.includes('F'))]) }, G.leaf2, { say: G.leaf3, shown: only(['corner:URF', ...all('leaf:URF')]) }]);
    const open = move(cube, OPEN).next, inFront = Object.keys(open.pose).filter(q => q === 'star:F' || q.startsWith('leaf') && leafPlace(open, q).endsWith(':F'));
    page('The turning position', [G.solvedStill, { move: OPEN, say: G.halfFirst }, SAY.way, SAY.can, { say: G.gap, shown: only(inFront) }, G.inGap]);
    const turn = act({ turn: 'URB' }), half = move(cube, turn).moving, inHalf = only(half), stays = q => !half.includes(q);
    page('A turn', [{ say: G.rotation, shown: only([pieceAt(cube, 'URB')]) }, { say: G.full, shown: inHalf }, G.fullHalf, { move: turn, say: G.turn }, { move: turn, say: G.click }, { move: turn, say: L.third }]);
    page('What turns, what stays', [{ say: G.turns, shown: inHalf }, { say: G.stays, shown: stays }, { say: G.cut, shown: null, marks: [{ piece: pieceAt(cube, 'ULF'), colour: 'cyan' }, { piece: pieceAt(cube, 'ULF:U'), colour: 'orange' }] }, { move: turn, say: G.leafGoes }, G.built, { move: act({ turn: "URB'" }), say: L.back }]);
    const twist = act({ twist: 'urf' }), own = only(Object.keys(cube.pose).filter(q => !q.startsWith('star') && nameOf(cap(cube.pose[q], q)) === 'URF'));
    page('A twist', [{ say: G.twist, shown: own }, { move: twist, say: G.twistIs }, G.twistCut, { move: twist, say: G.nextGap }, { move: twist, say: L.third }]);
    page('Three steps', [G.story, { move: CLOSE, say: G.halfBack }, L.toStep]);
  }
  function demo() {
    const ten = [...FOUR, HALF, ...FOUR, HALF], trips = [['B', 'U'], ['U', 'F'], ['F', 'B']], run = (first, last) => page(short(FOUR[0]), [...first, ...ten.map(m => ({ move: m, say: m === HALF ? SAY.names.y2 : SAY.go[m.what] })), ...last], { sequence: ten.map(m => (m === HALF ? 'y2' : short(m))), inSight: true });
    page(part, [G.demoHold, { move: OPEN, say: SAY.names.half }]);
    page('What the star moves do', [SAY.three, { say: SAY.trip.all, flies: trips }, SAY.stay], { flies: trips }); run([{ say: SAY.ten, flies: trips, rest: true }], []);
    page('Three stars moved', [{ move: CLOSE, say: L.close }, L.white, L.orange, G.demoLeaves]);
    page('Put the stars back', [{ move: OPEN, say: SAY.names.half }, G.demoBack]); run([], []); run([], []);
    page('The stars are home', [{ move: CLOSE, say: L.close }, L.home, L.toCube]);
  }
  /** Every move of the guide, on the solved cube, each on a page of its own: before and after (#217). id: the name of the page in a link (link.js); fresh: this page begins with the solved cube again. */
  function moves() {
    const SHOWS = { R: ['R'], L: [], D: ['R', 'D'], B: ['B', 'R'], r: ['R'], f: ['D'], t: ['B'], y: ['B', 'R'] };      // the hidden faces that matter for a move, as in the guide's figures.py (HIDDEN_OF)
    const OUT = { R: 'R', r: 'R' };      // those that stand further out: the arrow is before them
    const N = SAY.names, label = (place, l) => ({ place, label: l }), four4 = [label('ULF', '1 Left'), label('URF', '2 Right'), label('DLF', '3 Front'), label('DRF', '4 Down'), label('ULB', '5 Top'), label('URB', '6 Back')], open = move(cube, OPEN).next;
    page('Which side is the front?', [SAY.front, SAY.small], { id: 'front' });
    const star = { piece: 'star:F', colour: 'orange' }; page('The turning position', [{ move: OPEN, say: N.half }, SAY.star1, { say: SAY.star2, marks: [star], rest: true }], { id: 'star' });
    page('Six corners have a name', [N.four, ...'LRFDTB'.split('').map((k, i) => ({ say: N.where[k], marks: four4.slice(0, i + 1) })), N.place], { id: 'corners', shows: [] });
    page('The names of the moves', [N.letter, N.clock, N.prime], { id: 'clock', chart: ['URF', "URF'"] });
    page('Capital or small letter', [N.arrow, N.capital, N.small, N.pale], { id: 'letters', chart: ['URF', 'urf'] });
    const one = (title, m, part, say) => { cube = open; const goes = new Set(move(open, m).moving); page(title, [{ move: m, say }], { id: title.replace("'", 'p'), sequence: [title], arrows: true, part, fresh: true, was: { cube: open, move: m }, shows: SHOWS[title[0]], out: OUT[title[0]], stays: m.kind === 'hold' ? undefined : q => !goes.has(q) }); };
    for (const m of NAMED) one(short(m), m, m.kind === 'turn' ? 'A turn: half the puzzle' : 'A twist: one corner', N.move[m.what]);
    one('y', act({ hold: 'UR' }), 'The whole puzzle', SAY.left); one('y2', HALF, 'The whole puzzle', N.y2);
    cube = open; page(short(FOUR[0]), [N.read, ...FOUR.map(m => ({ move: m, say: N.move[m.what] })), N.swapped, N.undo], { id: 'read', out: 'R', fresh: true, sequence: FOUR.map(short), arrows: true, part: 'Read a sequence' });
  }
  function wrong() {
    const two = [['URF', 'R'], ['ULF', 'L']].map(([place, label]) => ({ place, label, colour: 'cyan' })), star = f => ({ piece: pieceAt(cube, f), colour: 'orange' });
    page('Right and Left', [{ say: G.placesNot, marks: two }, G.placesAre, { move: FOUR[0], say: G.placesLook }, { move: FOUR[2], say: L.back }]);
page(short(FOUR[0]), [G.turns2, ...FOUR.map(m => ({ move: m, say: SAY.go[m.what] })), G.downUp], { sequence: FOUR.map(short) });
    page('After the four moves', [{ say: G.after4, marks: [star('F'), star('U')] }, { say: G.after4sides, marks: [star('R'), star('L')] }, { say: G.after4corners, marks: [] }, L.toCube]);
  }
}
