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
export const LESSONS = { puzzle: ['The puzzle and its moves', 'step'], solved: ['See it on a solved cube', 'cube'], wrong: ['If you lose your place', 'cube'], moves: ['The moves', 'step'] };
const G = SAY.guide, L = SAY.lesson, FOUR = [{ turn: "URF'" }, { turn: 'ULF' }, { turn: 'URF' }, { turn: "ULF'" }].map(act), HALF = act({ hold: 'UB' });
const SHOWS = { R: ['R'], L: [], B: ['B'], F: ['D'], r: ['R'], f: ['D'], y: ['B', 'R'] };      // the hidden faces that matter for a move, as in the guide's figures.py (HIDDEN_OF)
const OUT = { R: 'R', r: 'R' };      // those that stand further out: the arrow is before them

export function lesson(name) {
  const steps = [], part = LESSONS[name][0]; let cube = name === 'wrong' ? move(solved(), OPEN).next : solved();
  const page = (title, acts, more = {}) => {
    const turn = acts.filter(a => a.move).map(a => a.move), before = cube, shown = acts.filter(a => a.shown !== undefined).at(-1)?.shown; turn.forEach(m => { cube = move(cube, m).next; });
    steps.push({ title, part: '', acts, stage: name, round: steps.length, count: null, before: [], marks: acts.filter(a => a.marks).at(-1)?.marks || [], wait: true, colour3: shown || null, ...more, turn, cube: before, after: cube });
  };
  const only = l => q => l.includes(q), all = kind => Object.keys(cube.pose).filter(q => q.startsWith(kind)), front = kind => only(all(kind).filter(q => GUIDE.pieces[q].colours.includes('F')));      // front: the pieces that show on the front of the solved cube
  ({ puzzle, solved: demo, wrong, moves })[name](); steps.at(-1).last = true; return steps;

  /** The introduction: the pieces, and with them the moves that the solve uses, each one played, with its name and its arrow (Boaz, 2026-12-31: "combine them with the part that describes the different parts"). aim: the arrow of this move is there from this sentence on, the move comes later. */
  function puzzle() {
    const N = SAY.names, label = (place, l) => ({ place, label: l }), four4 = [label('ULF', 'Left'), label('URF', 'Right'), label('DLF', 'Front'), label('ULB', 'Back')], m = Object.fromEntries(NAMED.map(x => [short(x), x]));
    page('Check your puzzle', [G.face, { say: G.parts, shown: front('star') }, { say: G.parts4, shown: front('corner') }, { say: G.parts8, shown: front('leaf') }]);
    page('The pieces', [{ say: G.corner, shown: only(['corner:URF']) }, G.corner3, { say: G.star, shown: only(['star:F']) }, G.star6, { say: G.leafIs, shown: only([all('leaf:URF').find(q => GUIDE.pieces[q].colours.includes('U') && GUIDE.pieces[q].colours.includes('F'))]) }, G.leaf2, { say: G.leaf3, shown: only(['corner:URF', ...all('leaf:URF')]) }]);
    page('Which side is the front?', [SAY.front, SAY.small], { id: 'front' });
    page('The turning position', [G.solvedStill, { move: OPEN, say: G.halfFirst }, SAY.way, SAY.can, SAY.star1, { say: SAY.star2, marks: [{ piece: 'star:F', colour: 'orange' }], rest: true }], { id: 'star' });
    const open = cube, inFront = Object.keys(open.pose).filter(q => q === 'star:F' || q.startsWith('leaf') && leafPlace(open, q).endsWith(':F'));
    page('The gaps of a star', [{ say: G.gap, shown: only(inFront) }, G.inGap], { id: 'gaps' });
    page('Four corners have a name', [N.four, ...'LRFB'.split('').map((k, i) => ({ say: N.where[k], marks: four4.slice(0, i + 1) })), N.place], { id: 'corners', shows: [] });
    const goes = x => new Set(move(open, x).moving), half = [...goes(m.R)];
    /** Two moves, there and back: before and after the first one what it needs. */
    const two = (a, b, part, first = [], between = [], last = [], more = {}) => { cube = open; const g = goes(m[a]); page(`${a} ${b}`, [...first, { move: m[a], say: N.move[m[a].what] }, ...between, { move: m[b], say: N.move[m[b].what] }, ...last], { id: a, sequence: [a, b], arrows: true, part, shows: SHOWS[a], out: OUT[a], stays: q => !g.has(q), ...more }); };
    const HALF2 = 'A turn: half the puzzle', ONE = 'A twist: one corner';
    two('R', "R'", HALF2, [{ say: N.letter, aim: m.R }, N.arrow, N.capital, N.pale, N.clock], [N.prime]);
    page('What turns, what stays', [{ say: G.rotation, shown: only([pieceAt(cube, 'URF')]) }, { say: G.full, shown: only(half) }, G.turns, { say: G.stays, shown: q => !half.includes(q) }, { say: G.cut, shown: null, marks: [{ piece: pieceAt(cube, 'DLF'), colour: 'cyan' }, { piece: pieceAt(cube, 'DLF:F'), colour: 'orange' }] }, { move: m.R, say: G.leafGoes }, G.built, { move: m["R'"], say: L.back }], { id: 'stays' });
    two('L', "L'", HALF2); two('B', "B'", HALF2); two('F', "F'", HALF2, [], [], [N.never]);
    two('r', "r'", ONE, [{ say: N.small, aim: m.r }, G.twistCut], [G.nextGap]);
    two('f', "f'", ONE);
    cube = open; page('y y2', [{ move: act({ hold: 'UR' }), say: SAY.left }, { move: HALF, say: N.y2 }], { id: 'y', sequence: ['y', 'y2'], arrows: true, part: 'The whole puzzle', shows: SHOWS.y });
    read(open);
    cube = open; page('Three steps', [G.story, { move: CLOSE, say: G.halfBack }, L.toStep], { fresh: true });
  }
  function read(open) { cube = open; page(short(FOUR[0]), [SAY.names.read, ...FOUR.map(m => ({ move: m, say: SAY.go[m.what] })), SAY.names.swapped, SAY.names.undo], { id: 'read', out: 'R', fresh: true, sequence: FOUR.map(short), arrows: true, part: 'Read a sequence' }); }
  function demo() {
    const ten = [...FOUR, HALF, ...FOUR, HALF], trips = [['B', 'U'], ['U', 'F'], ['F', 'B']], run = (first, last) => page(short(FOUR[0]), [...first, ...ten.map(m => ({ move: m, say: m === HALF ? SAY.names.y2 : SAY.go[m.what] })), ...last], { sequence: ten.map(m => (m === HALF ? 'y2' : short(m))), inSight: true });
    page(part, [G.demoHold, { move: OPEN, say: SAY.names.half }]);
    page('What the star moves do', [SAY.three, { say: SAY.trip.all, flies: trips }, SAY.stay], { flies: trips }); run([{ say: SAY.ten, flies: trips, rest: true }], []);
    page('Three stars moved', [{ move: CLOSE, say: L.close }, L.white, L.orange, G.demoLeaves]);
    page('Put the stars back', [{ move: OPEN, say: SAY.names.half }, G.demoBack]); run([], []); run([], []);
    page('The stars are home', [{ move: CLOSE, say: L.close }, L.home, L.toCube]);
  }
  /** Every move, on the solved cube, each on a page of its own: before and after (#217). For the links to one move, in the guide and on the page "Tutorial". id: the name of the page in a link (link.js); fresh: this page begins with the solved cube again. */
  function moves() {
    const N = SAY.names, open = move(cube, OPEN).next;
    const one = (title, m, part, say) => { cube = open; const goes = new Set(move(open, m).moving); page(title, [{ move: m, say }, ...(title === 'F' ? [N.never] : [])], { id: title.replace("'", 'p'), sequence: [title], arrows: true, part, fresh: true, was: { cube: open, move: m }, shows: SHOWS[title[0]], out: OUT[title[0]], stays: m.kind === 'hold' ? undefined : q => !goes.has(q) }); };
    for (const m of NAMED) one(short(m), m, m.kind === 'turn' ? 'A turn: half the puzzle' : 'A twist: one corner', N.move[m.what]);
    one('y', act({ hold: 'UR' }), 'The whole puzzle', SAY.left); one('y2', HALF, 'The whole puzzle', N.y2);
    read(open);
  }
  function wrong() {
    const two = [['URF', 'R'], ['ULF', 'L']].map(([place, label]) => ({ place, label, colour: 'cyan' })), star = f => ({ piece: pieceAt(cube, f), colour: 'orange' });
    page('Right and Left', [{ say: G.placesNot, marks: two }, G.placesAre, { move: FOUR[0], say: G.placesLook }, { move: FOUR[2], say: L.back }]);
page(short(FOUR[0]), [G.turns2, ...FOUR.map(m => ({ move: m, say: SAY.go[m.what] })), G.downUp], { sequence: FOUR.map(short) });
    page('After the four moves', [{ say: G.after4, marks: [star('F'), star('U')] }, { say: G.after4sides, marks: [star('R'), star('L')] }, { say: G.after4corners, marks: [] }, L.toCube]);
  }
}
