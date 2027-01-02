// The Tutorial (#230, #250, #267): lessons whose pages look and run like those of the guiding (guide.js, script()), so app.js plays them as it plays a solve. All lessons together are one course, one after the other.
// "The 3x3 inside", "Free or occupied?", "Looks broken?" and "Two halves swapped" open in the middle of a step too: then only that lesson, and its last page leads back to the step. The Introduction opens over the first page of a new scrambled cube.
// Each page has more than a page of the guiding: {id, lesson, nr, of, faces: the hidden faces to draw}. A link to one: #learn=moves.R2 or #learn=moves&step=4 (its fourth page), to the first page of a lesson: #learn=moves. An id never changes.
// Without a page: the tests use it too (test/lesson.mjs).
import { big, moved, pieceOf } from './cube.js';
import { SAY, script } from './guide.js';

export const LESSONS = { puzzle: 'Introduction', tiles: 'What blocks a turn', inside: 'The 3x3 inside', moves: 'Read the moves', steps: 'The six steps', slots: 'Free or occupied?', broken: 'The yellow side looks broken', swapped: 'Two halves swapped' };
/** The sentences that are only here; the others are the guiding's own (SAY). Those of the 3x3's Tutorial word for word, where they are true here: the same words are the same clip. */
export const TELL = {
  // the Introduction: not the 3x3, which Steps 1 and 5 open with (#93)
  solved: 'This is the solved cube. Some of its pieces are joined in pairs.', tile: 'A long tile, highlighted in pink, always keeps its two pieces together.',
  two: 'Most of the time we turn two layers together. That never cuts a long tile.', cut: 'One layer alone can be blocked: a long tile lies across the cut.', plan: 'First the yellow side, then the rest of the 3x3, and last the small pieces.',
  // what blocks a turn
  blocked: 'Here U alone is blocked: it would cut the long tiles highlighted in pink.', both: 'Uw turns two layers, so the long tiles stay whole.', alone1: 'D alone turns: no long tile lies across its cut.',
  free: 'The turns of two layers and the middle layers are always free.', moving: 'The long tiles move with their pieces.', now: 'Now long tiles, highlighted in pink, are at the bottom: D is blocked too.',
  // the 3x3 inside
  corner3: 'A corner of the 3x3 is a whole block, two by two by two.', edge3: 'An edge of the 3x3 is the block between two corners.', mixed: 'On a mixed cube the small pieces in a block have other colours.', only3: 'Only the real corner, highlighted in pink, says which block it is.', row3: "So R U R' of the 3x3 is done like this.",
  // the moves
  letter: 'Each letter is one side of the cube.', RL: 'R is the right side, L is the left side.', UD: 'U is the top, D is the bottom.', FB: 'F is the front, B is the back.',
  alone: 'The letter alone: a quarter turn clockwise, as you look at that side.', line: 'With the small line: the same side, the other way.', twice: 'With a 2: the same turn twice.',
  left: 'The left side, clockwise as you look from the left: in front it goes down.', w: 'With a small w: two layers together, the outer one and the one next to it.', top: 'The top, clockwise as you look from above: the front goes to the left.',
  r: 'A small letter turns only one layer: r is the one next to R.', row: 'A row of moves: one after the other, from left to right.', button: 'The button Moves shows all moves with their letters.',
  // the steps that have no sentence for their goal
  goal5: 'Then the nine squares of the 3x3 are right on each face.', goal6: 'Then every face has one colour.',
  // slots
  slot: 'A slot, highlighted in cyan, is the place for one long tile.', empty: 'No long tile stands in it, so it is free.', full: 'In this slot, highlighted in cyan, a long tile stands. So it is occupied.',
  flat: 'Here a long tile lies flat on yellow.', end: 'Only its end is above this slot, highlighted in cyan.', still: 'No long tile stands in it, so it is still free.', opposite: 'Some cases also ask about the opposite slot, straight across.',
  // looks broken: the corners of step 5
  twoLeft: 'Two corners, highlighted in pink, still have to be turned. All else is right.', first: 'We turn the first corner.', normal: 'Now the yellow side looks broken. That is normal.',
  why: 'The moves take some pieces out. They come back with the last corner.', only: "Don't turn the whole cube. Only Uw' brings the next corner.",
  more: 'Now the same moves, until this corner has white on top too.', again: 'White is not on top yet: the same moves once more.', back: 'The yellow side is back.', last: 'One last turn of the top, and the 3x3 is solved.',
  // two halves swapped
  shifted: 'Now some side edges are wrong again. That is normal.', right: 'And this time all white edges come right.',
};
const orange = (places, more = {}) => places.map(place => ({ place, colour: 'orange', ...more })), cyan = (places, more = {}) => places.map(place => ({ place, colour: 'cyan', ...more })), TWIST = ["Rw'", "Dw'", 'Rw', 'Dw'];
const turn = m => ({ move: m, say: SAY.move(m) }), times = (l, n) => Array.from({ length: n }, () => l).flat(), undo = l => [...l].reverse().map(m => (m.endsWith('2') ? m : m.endsWith("'") ? m.slice(0, -1) : m + "'"));
/** The squares of some pieces, to flash. */
const block = (...ids) => [...new Set(ids.flatMap(pieceOf))].map(place => ({ place, colour: 'cyan', only: true }));

/** All pages. cubes: { mixed: a scrambled cube, slots: one for Step 2, swapped: one with two swapped halves }, cases and later: the guide's (page.js). The goals of the steps are shown on the mixed cube as the guiding leaves it. */
export function course(cubes, cases, later) {
  const pages = [], of = cube => script(cube, cases, 'learn', 'bank', later), whole = of(cubes.mixed), white = whole[whole.length - 1].after.copy(); if (white.colours.U33 !== 'W') white.turn('z2'); while (white.colours.F33 !== 'B') white.turn('y');
  const yellow = white.copy().turn('z2'); while (yellow.colours.F33 !== 'B') yellow.turn('y');
  /** acts as in guide.js. What is outlined at the end follows from them. */
  const page = (lesson, id, title, cube, acts, more = {}) => {
    let marks = []; const before = [], turns = acts.filter(a => a.move).map(a => a.move);
    acts = acts.map((a, i) => { if (a.marks) { marks = a.marks; if (!acts.slice(0, i).some(o => o.move)) before.splice(0, before.length, ...marks); } if (!a.move) return a; const along = marks; marks = marks.map(m => ({ ...m, place: moved(m.place, a.move) })); return { ...a, along }; });
    pages.push({ lesson, id: `${lesson}.${id}`, round: pages.length, faces: '', title, lines: [], acts, turn: turns, cube: cube.copy(), after: cube.copy().turn(turns.join(' ')), before, marks, wait: true, ...more });
  };
  /** The long tiles that this move would cut, on the faces that one sees */
  const cuts = (cube, move) => cube.tiles.filter(t => { const c = cube.copy(); c.tiles = [t]; return c.blocked(move); }).flatMap(([a, b]) => pieceOf(a).flatMap(x => pieceOf(b).filter(y => y[0] === x[0]).map(y => `${x} ${y}`)))
    .filter(t => 'FRU'.includes(t[0])).map(t => t.split(' ').sort().join(' ')).filter((t, i, l) => l.indexOf(t) === i).map(place => ({ place, colour: 'orange', only: true }));
  const way = (...moves) => moves.map(m => ['turn', m]), there = m => [turn(m), { move: undo([m])[0] }];
  const one = (id, m, words, cube = yellow, faces = '') => page('moves', id, m, cube, [...words.slice(0, -1), { say: words[words.length - 1], arrows: way(m) }, turn(m)], { big: true, sequence: [m], together: true, faces });

  page('puzzle', 'tiles', 'The long tiles', yellow, [TELL.solved, { say: TELL.tile, marks: orange(['F14 F24'], { only: true }), rest: true }]);
  page('puzzle', 'two', 'Two layers together', yellow, [{ say: TELL.two, arrows: way('Rw') }, ...there('Rw')]);
  page('puzzle', 'cut', 'One layer alone', yellow, [{ say: TELL.cut, marks: cuts(yellow, 'U'), arrows: way('U'), rest: true }]);
  page('puzzle', 'plan', 'Six steps', cubes.mixed, [TELL.plan], { faces: 'LBD' });

  page('tiles', 'cut', 'U is blocked', yellow, [{ say: TELL.blocked, marks: cuts(yellow, 'U'), arrows: way('U'), rest: true }]);
  page('tiles', 'both', 'Uw is free', yellow, [{ say: TELL.both, arrows: way('Uw') }, ...there('Uw')]);
  page('tiles', 'alone', 'D is free', yellow, [{ say: TELL.alone1, arrows: way('D') }, ...there('D')]);
  page('tiles', 'free', 'Always free', yellow, [{ say: TELL.free, arrows: way('M') }, ...there('M')]);
  const low = yellow.copy().turn('Rw2');
  page('tiles', 'moving', 'The tiles move along', yellow, [{ say: TELL.moving, arrows: way('Rw2') }, turn('Rw2')]);
  page('tiles', 'now', 'D is blocked', low, [{ say: TELL.now, marks: cuts(low, 'D'), arrows: way('D'), rest: true }]);

  page('inside', 'see', 'The 3x3', yellow, [{ say: SAY.in3[1], flash: Object.keys(yellow.colours).filter(big).map(place => ({ place, colour: 'cyan', only: true })) }]);
  page('inside', 'corner', 'A corner', yellow, [{ say: TELL.corner3, flash: block('U55', 'U54', 'U45', 'U44', 'F25', 'F24', 'R22') }]);
  page('inside', 'edge', 'An edge', yellow, [{ say: TELL.edge3, flash: block('U53', 'U43', 'F23') }]);
  page('inside', 'mixed', 'On a mixed cube', cubes.mixed, [{ say: TELL.mixed, flash: block('U55', 'U54', 'U45', 'U44', 'F25', 'F24', 'R22') }, { say: TELL.only3, marks: orange(['U55']), rest: true }]);
  page('inside', 'wide', "Rw Uw Rw'", yellow, [SAY.moves3, SAY.wide, { say: TELL.row3, arrows: way('Rw') }, turn('Rw'), turn('Uw'), turn("Rw'")], { big: true, sequence: ['Rw', 'Uw', "Rw'"], together: true });

  page('moves', 'letters', 'The letters', yellow, [TELL.letter, ...[['RL', ['R33', 'L33']], ['UD', ['U33', 'D33']], ['FB', ['F33', 'B33']]].map(([k, ids]) => ({ say: TELL[k], marks: cyan(ids) }))], { faces: 'LBD' });
  one('R', 'R', [TELL.alone]); one('Rp', "R'", [TELL.line]); one('R2', 'R2', [TELL.twice]); one('L', 'L', [TELL.left], yellow, 'L');
  one('Rw', 'Rw', [TELL.w]); one('Uw', 'Uw', [TELL.top]); one('r', 'r', [TELL.r]); one('f', 'f', [SAY.little]); one('M', 'M', [SAY.middle4]);
  page('moves', 'y', 'y', yellow, [{ move: 'y', say: SAY.turnTo.y, arrows: way('y') }], { big: true, sequence: ['y'], together: true });
  page('moves', 'row', "Rw Uw Rw'", yellow, [{ say: TELL.row, arrows: way('Rw') }, turn('Rw'), turn('Uw'), turn("Rw'"), TELL.button], { big: true, sequence: ['Rw', 'Uw', "Rw'"], together: true });

  const goals = { 1: [SAY.aim1.corners], 2: SAY.goal[2], 3: [SAY.goal[3]], 4: [SAY.goal[4]], 5: [TELL.goal5], 6: [TELL.goal6] };
  for (const n of [1, 2, 3, 4, 5, 6]) page('steps', String(n), SAY.part[n].slice(0, -1), n === 6 ? white : whole.find(s => s.opens === n + 1).cube, [SAY.part[n], ...goals[n]]);

  const S = cubes.slots, slot = (...l) => cyan(l, { only: true });
  page('slots', 'free', 'A free slot', S, [{ say: TELL.slot, marks: slot('R14 R24'), rest: true }, TELL.empty]);
  page('slots', 'full', 'An occupied slot', S, [{ say: TELL.full, marks: slot('F14 F24'), rest: true }]);
  page('slots', 'flat', 'A tile that lies flat', S, [TELL.flat, { say: TELL.end, marks: slot('F12 F22'), rest: true }, TELL.still]);
  page('slots', 'opposite', 'The opposite slot', S, [{ say: TELL.opposite, marks: slot('F12 F22', 'B14 B24'), rest: true }], { faces: 'B' });

  const rows = [...times(TWIST, 2), "Uw'", ...times(TWIST, 4), 'Uw'], from = white.copy().turn(undo(rows).join(' ')), at = k => from.copy().turn(rows.slice(0, k).join(' ')), silent = l => l.map(move => ({ move })), P = { pale: 'all', faces: 'L' };
  page('broken', 'two', 'Two corners are left', at(0), [{ say: TELL.twoLeft, marks: orange(['U55', 'U51']), rest: true }], P);
  const row = (id, k, acts) => page('broken', id, '', at(k), acts, { big: true, sequence: rows.slice(k, k + 8), together: true, ...P });
  row('first', 0, [{ say: TELL.first, marks: orange(['U55']) }, ...silent(rows.slice(0, 8)), TELL.normal]);
  page('broken', 'keep', 'Keep going', at(8), [TELL.why, { say: TELL.only, arrows: way("Uw'") }, { move: "Uw'", say: SAY.move("Uw'") }], P);
  row('next', 9, [{ say: TELL.more, marks: orange(['U55']) }, ...silent(rows.slice(9, 17))]);
  row('again', 17, [{ say: TELL.again, marks: orange(['U55']) }, ...silent(rows.slice(17, 25)), TELL.back]);
  page('broken', 'back', 'It comes back', at(25), [{ say: TELL.last, arrows: way('Uw') }, turn('Uw')], P);

  const l = of(cubes.swapped), k = l.findIndex(s => s.place?.id === 's6b-parity'), halves = l[k].marks.map(m => m.place), before = l[k].acts.find(a => a.marks).marks;
  page('swapped', 'see', 'Two halves are swapped', l[k].cube, [{ say: SAY.parity, marks: before, rest: true }, SAY.fault], { pale: 'white', faces: [...'LBD'].filter(f => halves.concat(before.map(m => m.place)).flatMap(pieceOf).some(x => x[0] === f)).join('') });
  page('swapped', 'u', 'Turn u', l[k].cube, [{ say: SAY.turn_u, arrows: way('u') }, { move: 'u' }, TELL.shifted], { pale: 'side' });
  page('swapped', 'again', 'Once more', l[k].after, [SAY.again6.side, SAY.again6.white], { pale: 'side' });
  page('swapped', 'right', 'The white edges are right', l.slice(k).find(s => s.place?.stage === 'centres').cube, [TELL.right], { pale: 'white', end: true });
  for (const k of Object.keys(LESSONS)) { const its = pages.filter(p => p.lesson === k); its.forEach((p, i) => Object.assign(p, { nr: i + 1, of: its.length })); }
  return pages;
}
/** One lesson alone, opened in the middle of a step: after its last page the step goes on. */
export const alone = (pages, lesson) => pages.filter(p => p.lesson === lesson).map(p => ({ ...p, end: false }));
/** The page of a link: 'moves.R2', or 'moves&step=4', its fourth page; a lesson's name: its first page; -1: there is none. */
export const pageAt = (pages, id) => { const [lesson, step] = id.split('&step='); return pages.findIndex(p => (step ? p.lesson === lesson && (String(p.nr) === step || p.id === `${lesson}.${step}`) : p.id === id || p.lesson === id)); };
/** What the lessons say, for the recorded voice and the tests. */
export const lessonSays = pages => [...new Set(pages.flatMap(p => p.acts).map(a => (typeof a === 'string' ? a : a.say)).filter(Boolean))];
/** The ready cubes that the lessons are shown on, written here too, so that the introduction never waits for cubes.json. */
export const SHOWN = {
  mixed: { id: 'c23', colours: 'GROYWGRWYWWWGRRYGWYBYGORBRYGWRYWRYRGGWYOWBBWOYBBYOBBRRRRRBGGGGBGYBBYOYBBROYBBOOYBBOOYYOOBYORWBWORWBWWWBYOWYOWOBBRRRGGROOGGWGGOOGWWOOORRYYYYWWWGGGRRBGG', tiles: 'B34-B35 B42-B52 B45-B55 D15-D25 D45-D55 F11-F12 F21-F22 F31-F32 F42-F52 L13-L23 L41-L51 L44-L54 R31-R32 R41-R42 R44-R45 R51-R52 R54-R55 U12-U22 U24-U25 U51-U52' },
  slots: { id: 'c08', colours: 'GGGYGGGGBGRBGWWYYOGBGGGGBOOWOOWWOOOORWYOYYROOWYRWWBYBOBBWBOBWWBBWGGWYWGGBBBOOOROOOOROGYOGRRBBWWRBBRWRBRBRRBRRROYRYBBWOGGWYGWRYRYRYWRRBWYGYGYWRWYYYRYYY', tiles: 'B11-B21 B13-B23 B15-B25 B44-B54 D24-D25 F11-F21 F13-F23 F14-F24 F15-F25 L11-L21 L13-L23 L15-L25 L42-L52 R11-R21 R12-R22 R13-R23 R15-R25 R44-R45 U12-U22 U42-U52' },
  swapped: { id: 'c22', colours: 'GGGGGGGGGGGGGGGRROWRGWGWGWGWGWBBWWBWBWGWOGWOWWOWOWBBBBBBBBBBBBBWBGBRRWBRBWBOOOOOOOOOOOOOWOWWRGWOGOWORRRRRRRRRRRBRORBORWBRORRRYYYYYYYYYYYYYYYYYYYYYYYYY', tiles: 'B11-B21 B12-B22 B13-B23 B14-B24 B15-B25 F11-F21 F12-F22 F13-F23 F14-F24 F15-F25 L11-L21 L12-L22 L13-L23 L14-L24 L15-L25 R11-R21 R12-R22 R13-R23 R14-R24 R15-R25' },
};
