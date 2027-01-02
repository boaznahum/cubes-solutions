// Turns the solution (engine.js) into steps for the reader. Every step: what is said, what to turn, what to see. It is data: tests read it too.
// From the 3x3 app's guide.js: its steps and sentences for the 3x3 part; new are the centres, the pairs, the two special cases, and the way back to an earlier step after them.
// acts, in order: a sentence; {say, marks, rest}: these outlines fade in while it is said, rest: then time to look; {move, say}: first the
// sentence, then the turn. A pink outline goes with its piece when the cube turns, a cyan one is a place and stays; in the white cross it goes with the top, in the next two steps with the turn that takes its place away and with the one that brings it back.
// Two ways. "beginner": with the reasons; in the white cross each turn has its own page and its own reason the first time; a row of moves is always on one page, after the arrows that say what it will do (#259). "advanced": what to do.
import { STEPS, next } from './engine.js';
import { AT, FACES, MIDDLE, carry } from './cube.js';
import { eyes } from './solve.js';
import { carried } from './draw.js';
import { PLACE_OF, SPOT, movedTo, squares } from './spot.js';
import { say as ours, tell } from './words.js';

export const NAMES = { B: 'blue', R: 'red', G: 'green', O: 'orange', Y: 'yellow', W: 'white' }, ORDER = 'WYBRGO';
const NUMBER = ['no', 'one', 'two', 'three', 'four'], Big = t => t[0].toUpperCase() + t.slice(1);
const list = l => (l.length > 2 ? `${l.slice(0, -1).join(', ')} and ${l[l.length - 1]}` : l.join(' and '));
const kind = piece => (piece.length === 3 ? 'corner' : 'edge');
/** The steps: [number in the 4x4's guide, number in the 3x3's guide or 0, heading, guide, its place in that page]. 4a and 4b of the 3x3 are both its step 4. */
export const STAGES = { centres: [1, 0, 'Centres', '4x4', 'centres'], pairs: [2, 0, 'Edge pairs', '4x4', 'pairs'], ...Object.fromEntries(Object.entries({ cross: [1, 'White cross', 'cross'], corners: [2, 'White corners', 'corners'], middle: [3, 'Second layer', 'middle'], up: [4, 'Yellow cross', 'yellow-cross'], sides: [4, 'Yellow cross', 'yellow-cross'], places: [5, 'Corners to their places', 'corner-places'], twist: [6, 'Turn the corners', 'twist'] }).map(([k, [n, name, at]]) => [k, [3, n, name, 'beginner-3x3', at]])) };
/** The eight parts of the bar of steps: centres, pairs, and the six steps of the 3x3. */
export const PARTS = 8, part = stage => (stage === 'centres' ? 0 : stage === 'pairs' ? 1 : 1 + STAGES[stage][1]);

/** The names of the layers, here and nowhere else (Boaz, issue 1): the role first, then the colour. Not "top" or "bottom": that changes when the cube is turned over. */
const FIRST = 'first layer, the white one,', SECOND = 'second layer', LAST = 'last layer, the yellow one', TWO = 'first two layers';
// Every sentence is one of a limited number, so that each can be a sound file (build/voice_list.mjs lists them all).
export const SAY = {
  cube: { photos: 'This is your cube.', hand: 'This is your cube.', bank: 'This is the cube you chose.', scramble: 'This is the scrambled cube.' },
  facing: (up, front) => `The ${up} face is on top, the ${front} face is in front.`,
  start: 'Press Next to start.',
  ready: 'This cube is solved already.',
  // a step begins
  step: { cross: '3x3 step 1: the white cross.', corners: '3x3 step 2: the white corners.', middle: `3x3 step 3: the ${SECOND}.`, up: `Now the ${LAST}. 3x3 step 4: the yellow cross.`, sides: 'Now the side colours of the yellow cross.', places: '3x3 step 5: the yellow corners go to their places.', twist: '3x3 step 6: turn the yellow corners.' },
  goal: { cross: 'The goal: a white cross on top, and each white edge also fits the centre below it.', corners: `The goal: the whole ${FIRST} with one colour in the top row of each face.`, middle: `The goal: the ${TWO}. Four edges are missing, the ones with no yellow.`, up: 'The goal: a yellow cross on top.', sides: 'The goal: each edge of the cross also fits the centre below it.', places: 'The goal: each corner is between the centres of its three colours. It may still be turned.', twist: 'The goal: the cube is solved.' },
  grey: "Grey pieces don't matter yet.",
  over: { cross: 'The white cross is done.', corners: `The ${FIRST} is done.`, middle: `The ${TWO} are done.`, up: 'The yellow cross is there.', sides: 'The yellow cross is done.', places: 'All four corners are in their places.' },
  already: { cross: 'The white cross is done already.', corners: 'The white corners are done already.', middle: `The ${SECOND} is done already.`, up: 'The yellow cross is there already.', sides: 'The side colours fit already.', places: 'The corners are in their places already.', twist: 'The corners are right already.' },
  some: (n, what) => (n === 1 ? `One ${what} is in its place already.` : `${Big(NUMBER[n])} ${what}s are in their places already.`),
  // turning the whole cube: said each time what it does
  turnTo: { y: 'Turn the whole cube, y: like U, so the right face comes to the front.', y2: 'Turn the whole cube twice, y2: the back face comes to the front.', "y'": "Turn the whole cube the other way, y': the left face comes to the front.", x2: 'Turn the whole cube over, x2: yellow comes to the top.', white: 'Turn the whole cube over, x2: white comes to the top.' },
  // a piece
  now: (piece, names) => `Now the ${list(names)} ${kind(piece)}, highlighted in pink.`,
  place: { cross: 'Its place, highlighted in cyan, is at the top, in front.', corners: 'Its place, highlighted in cyan, is at the top, in front, on the right.' },
  good: 'Good, it is in its place.',
  moves: 'Now do the moves.', signs: 'Small signs: a tick is right, a cross is not right yet, a lock is finished.',
  same: 'You know these moves.',
  move: m => `${m}.`,
  // step 1
  topWrong: 'It is on top, but not in its place.',
  topTurned: 'It is in its place, but turned the wrong way.',
  toRight: 'We turn the top until it is on the right.',
  down: 'Now it goes down: to the front, on the right.',
  again: 'We take it down and put it in again.',
  // the top goes back: what comes home with it
  topBack: { none: 'We turn the top back.', it: 'We turn the top back, and the edge is home.', one: 'We turn the top back. The other white edge comes home.', all: 'We turn the top back. The other white edges come home.' },
  inFront: `It is in the ${SECOND}, in front.`,
  atBack: `It is in the ${SECOND}, at the back.`,
  frontLeft: 'It must be at the front, on the left.',
  atBottom: 'It is at the bottom.',
  under: 'Turn D until it is right below its place.',
  white: { D: 'White faces down.', F: 'White faces the front.', R: 'White faces the right.', L: 'White faces the left.', B: 'White faces the back.' },
  fitsFront: 'Its colour fits the front: one turn puts it in.',
  comes: 'We turn the top, so that its place comes to it.',
  comesBack: 'We turn the top twice, so that its place comes to it, at the back.',
  up: 'Now the edge goes up into its place.',
  upBack: { B: 'Now the back face, up on the right: the edge goes into its place.', "B'": 'Now the back face, up on the left: the edge goes into its place.' },
  straight: 'Half a turn of the front takes it straight up.',
  toSide: `One turn takes it to the ${SECOND}, on the right.`,
  known: 'This is a case that you know.',
  // step 2
  takeOut: 'First we take it down to the bottom.',
  roll: 'These moves turn it, so that white doesn\'t face down.',
  // step 3
  look3: 'We look for an edge on top with no yellow.',
  side: colour => `Its side colour is ${colour}: the ${colour} centre must be in front.`,
  above: 'Turn U until it is above that centre.',
  goes: { FR: 'Its top colour fits the right centre: it goes down to the right.', FL: 'Its top colour fits the left centre: it goes down to the left.' },
  stuck: 'Every edge on top has yellow. So one is stuck in a wrong place.',
  stuckFront: 'It must be at the front, on the right.',
  lift: 'These moves lift it to the top.',
  // step 4
  only4: 'Look only at the four edges on top. How many show yellow?',
  shape: { dot: 'None: only a dot.', L: 'Two, next to each other: an L.', line: 'Two, opposite each other: a line.' },
  holdL: 'Turn U until the L is at the left and at the back.',
  holdLine: 'Turn U, so that the line goes from left to right.',
  makes: { dot: 'The same moves make a line of the dot.', line: 'The same moves make an L of the line.', L: 'The same moves make the cross of the L.' },
  makesFirst: { dot: 'These moves make a line of the dot.', line: 'These moves make an L of the line.', L: 'These moves make the cross of the L.' },
  cross: 'These moves make the cross.',
  right4: 'Turn U until the right edge fits the right centre.',
  backLeft: 'The edge for the back, highlighted in pink, is on the left.',
  backFront: 'The edge for the back, highlighted in pink, is in front.',
  lastTwo: 'The right and the back fit. The left and the front must be swapped.',
  swap: 'This is the swap: the left and the front edge change places.',
  sameSwap: 'It is the same swap: the left and the front edge change places.',
  swapReady: 'We turn the top, so that the two edges are in front and on the left.',
  swapBack: 'Turn U back.',
  // step 5
  one: 'The corner highlighted in pink is already in its place, between the centres of its three colours.',
  none: 'No corner is in its place. We do the moves once, then one is.',
  stays: 'It must be at the front, on the right. There it stays.',
  round: 'The moves take the other three corners one place further.',
  roundAgain: 'They are not in their places yet. The same moves once more.',
  // step 6
  noTurn: colour => `From now on, don't turn the whole cube. The ${colour} face stays in front.`,
  broken: `While we do this, the ${TWO} look broken. Keep going: they come back at the end.`,
  find6: "Turn U' until a corner without yellow on top is at the front, on the right.",
  next6: "Yellow is on top now. Turn U' to bring the next corner.",
  times: { 2: 'Yellow is on the right. Do the four moves two times.', 4: 'Yellow is in front. Do the four moves four times.' },
  sides: 'Every corner shows yellow on top. Turn U until the faces fit.',
  solved: 'The cube is solved. Well done!',
  none6: 'The guide has no answer for this cube.',
};

/** The colours of a piece as they are named: white or yellow first. */
export const names = piece => [...piece].sort((a, b) => ORDER.indexOf(a) - ORDER.indexOf(b)).map(c => NAMES[c]);

/** Which squares have their colour in this step; the others are grey. A piece is named by its colours. */
const MATTERS = {
  centres: piece => piece.length === 1, pairs: piece => piece.length < 3,
  cross: piece => piece.length === 2 && piece.includes('W'), corners: piece => piece.includes('W'), middle: piece => !piece.includes('Y'),
  up: (piece, colour) => !piece.includes('Y') || (piece.length === 2 && colour === 'Y'), sides: piece => !piece.includes('Y') || piece.length === 2,
};
/** A centre piece always has its colour, as in the guides: in the 3x3 steps too the centres say which side is which. */
export const matters = s => { const of = MATTERS[s.stage]; return of && ((piece, colour, id) => piece.length === 1 || of(piece, colour, id)); };
const pieceAt = (cube, at) => [...at].map(f => cube.see(at, f)).sort().join(''), find = (cube, piece) => Object.keys(AT).find(p => p.length === piece.length && pieceAt(cube, p) === piece);
/** The places that a step fills, one after the other. */
const GOAL = { cross: ['UF', 'UR', 'UB', 'UL'], corners: ['UFR', 'UBR', 'UBL', 'UFL'], middle: ['FR', 'BR', 'BL', 'FL'] };
const fits = (cube, at) => [...at].every(f => cube.see(at, f) === cube.see(f, f));
/** How many pieces of this step are right, or null if the step isn't one piece after the other. */
function count(cube, stage) {
  if (stage === 'centres') return [...FACES].filter(f => cube.whole(f)).length;
  if (stage === 'pairs') return 12 - cube.open().length;
  if (!GOAL[stage]) return null;
  const c = cube.copy(); if (c.see('U', 'U') !== (stage === 'middle' ? 'Y' : 'W')) c.turn('x2');
  return GOAL[stage].filter(at => fits(c, at)).length;
}
/** All steps from this cube to the end. Each: {stage, round, count, cube (before the turn), after, turn: [moves], title, acts, before, marks (the outlines at its start and its end), wait, ...}
 *  open: {stage, intro}: begin in this stage, with or without its first words (the reader changed the way). */
export function script(start, rules, way, { from = 'photos', open = null } = {}) {
  const steps = [], cube = start.copy(), slow = way === 'beginner', known = new Set(), told = new Set(), been = new Set(), see = (a, f) => cube.see(a, f), { cases3 } = rules, us = (id, more) => ours(id, more).en;
  let stage = open ? open.stage : 'start', round = 0, played = null, counted = [null, null];       // how many pieces are right, counted when a round begins
  const step = s => {
    const before = cube.copy(), turn = s.acts.filter(a => a.move).map(a => a.move);
    turn.forEach(m => cube.turn(m));
    if (s.over || counted[0] !== round) counted = [round, count(before, stage)];
    steps.push({ stage, round, count: counted[1], before: [], marks: [], wait: true, ...s, turn, cube: before, after: cube.copy() });
  };
  const after = (marks, moves) => moves.reduce(carried, marks), orange = ats => ats.map(at => ({ at, colour: 'orange' })), pink = (...l) => l.map(ids => ({ ids, colour: 'orange' }));
  const road = (at, to) => [...(to && to !== at ? [{ at: to, colour: 'cyan', ...(stage === 'cross' ? { rides: true } : ['corners', 'middle'].includes(stage) && { trip: true }) }] : []), { at, colour: 'orange' }];
  const turns = moves => moves.map(m => ({ move: m, say: SAY.move(m) })), whole = (moves, top) => moves.map(m => ({ move: m, say: m !== 'x2' ? SAY.turnTo[m] || us('hold' + m) : top ? SAY.turnTo[top === 'W' ? 'white' : 'x2'] : us('holdx2'), arrows: [['layer', m]] }));      // top: what the 3x3 steps bring to the top with it
  /** Only the beginner hears these; only the first time. */
  const why = (...l) => (slow ? l.flat().filter(Boolean) : []), once = t => { if (known.has(t)) return []; known.add(t); return why(t); };

  /** The words and the turns, with the arrows at the last of the words, or at the first turn. */
  function showing(words, turns, arrows) {
    if (arrows && words.length) words = [...words.slice(0, -1), { ...(t => (t.say ? t : { say: t }))(words[words.length - 1]), arrows }]; else if (arrows) Object.assign(turns[0], { arrows });
    return [...words, ...turns];
  }

  /** A case: words[k] before its part number k. arrows[k]: what this part does (the kinds in arrows.js), shown with the last of its words, or with the name of its first turn if there
   *  are none; gone when that turn starts. also[k]: pieces that are orange only in this part. All moves of a row are on one page (#259): first the words and the arrows say what they will do. The first time the Beginner hears "Now do the moves" and has a moment before them. */
  function play(name, parts, words, marks, tail = null, arrows = [], also = []) {
    parts.forEach((moves, k) => {
      const plain = marks, more = (also[k] || []).filter(m => !marks.some(o => o.at === m.at && o.colour === m.colour)), gone = !!k && !!also[k - 1];
      const row = moves.join(' '), last = k === parts.length - 1, sum = parts.length > 1 ? `${k + 1} of ${parts.length}` : '', say = (words[k] || []).filter(Boolean);
      const lead = say.map((t, i) => (more.length && i === say.length - 1 ? { say: t, marks: [...marks, ...more] } : i || k && !gone ? t : { say: t, marks })), done = why(last && tail), base = { big: true, name, sum, sequence: moves, rule: played }, row1 = turns(moves), said = showing(lead, row1, arrows[k]).slice(0, lead.length);
      const fresh = slow && moves.length > 1 && !known.has('row ' + row), again = slow && moves.length > 1 && !fresh && !k && !told.has(row);
      known.add('row ' + row); if (again) told.add(row);
      marks = [...marks, ...more];
      step({ ...base, title: row, acts: [...said, ...(again ? [SAY.same] : fresh ? [SAY.moves, { rest: true }] : []), ...row1, ...done], together: true, before: marks, marks: after(marks, moves), wait: slow || last }); marks = after(plain, moves);
    });
  }
  /** The round arrow for turns that only bring something to where it must be: from the orange piece to where it goes. Of two, the one that ends on the left. */
  const way1 = (marks, moves) => { const spot = m => m.at || PLACE_OF[m.ids[0]], l = marks.filter(m => m.colour === 'orange'), m = l.find(m => spot(after([m], moves)[0]) === 'UL') || l[0]; return m && [['layer', moves[0], spot(m), ...(moves.length > 1 && moves[1][0] === moves[0][0] ? [moves.length] : [])]]; };
  /** A turn that brings something to where it must be; a round arrow shows the way. */
  const set = (name, words, moves, marks) => step({ title: moves.join(' '), name, big: true, sequence: moves, together: true, acts: showing(words, turns(moves), way1(marks, moves)), before: marks, marks: after(marks, moves), wait: slow });

  /** Step 1: one turn after the other, each with its reason, never a row of letters. list: [{move, say}]. Slow the first time that a case comes.
   *  A turn of the whole cube can be one of them. Each turn has its arrow: from the edge to where it goes; if the edge doesn't move, from its place, which goes with the top. */
  function thoughts(name, key, list, marks, { over = true, tail = null } = {}) {
    const fresh = slow && !known.has('case ' + key), again = slow && !fresh; known.add('case ' + key); let place = 'UF';
    list.forEach(({ move, say }, k) => {
      const last = over && k === list.length - 1, words = [...(again && !k ? [SAY.known] : []), ...say.filter(Boolean)];
      if (move[0] === 'y') { place = movedTo(place, move); step({ title: name, rule: played, acts: [...words, ...whole([move]), ...why(last && tail)], before: marks, marks: after(marks, [move]), wait: fresh || last }); marks = after(marks, [move]); return; }
      const from = marks.find(m => m.colour === 'orange' && m.at.includes(move[0]))?.at || place; if (move[0] === 'U') place = movedTo(place, move);
      step({ big: true, name, title: move, sequence: [move], rule: played, acts: [...showing(words.map((t, i) => (i || k ? t : { say: t, marks })), turns([move]), [['layer', move, from]]), ...why(last && tail)], together: true, before: marks, marks: after(marks, [move]), wait: fresh || last });
      marks = after(marks, [move]);
    });
    return marks;
  }

  if (!open) {
    const over = cube.solved(), held = see('U', 'U') && see('F', 'F');      // (before the centres are done no side has a colour)
    step({ title: { bank: 'The cube you chose', scramble: 'The scrambled cube' }[from] || 'Your cube', acts: over ? [SAY.cube[from], SAY.ready] : [SAY.cube[from], { rest: true }, ...(held ? [SAY.facing(NAMES[see('U', 'U')], NAMES[see('F', 'F')])] : []), ...why(us('plan')), SAY.start], end: over });
    if (over) return steps;
  }
  let signed = !!open, quiet = open && !open.intro;                   // signed: the signs on the last layer (signs.js) are explained once, where they first come; quiet: this step begins without its words
  for (let n = open ? STEPS.indexOf(open.stage) : 0; n < STEPS.length && !cube.solved();) {
    stage = STEPS[n]; round++; const to = one(stage, quiet); quiet = false;
    if (to === 'none') return steps;
    if (!to) { n++; continue; }
    // after the short sequence for A, and after B: an earlier step once more, and the bar of steps goes back with it
    stage = to; round++; quiet = true; n = STEPS.indexOf(to);
    step({ title: us(to === 'sides' ? 'againSidesName' : 'againPairsName'), acts: tell(stage, { do: 'again', step: to }).map(s => s.en), intro: true, again: true, wait: slow });
  }
  stage = 'twist'; round++;                                             // the closing words are a sub-step of their own (Boaz, issue 83)
  step({ title: 'Solved!', acts: [SAY.solved], end: true, done: true, wait: false });
  return steps;

  /** One step to its end. Gives the step to go back to, 'none' when the guide has no answer, or nothing. */
  function one(name, quiet) {
    const title = STAGES[name][2], own = ['centres', 'pairs'].includes(name), ask = (piece, c = cube) => next(name, rules, eyes(c), piece), now = { piece: null, last: null, side: null, colour: null };
    let hit = ask(null);
    if (!quiet) {
      // the white layer was done from the start: the cube is held with yellow on top
      const c = cube.copy(); if (hit.over) c.turn(hit.moves.join(' '));
      const over = hit.over ? whole(hit.moves, c.see('U', 'U')) : [], k = count(c, name), done = ask(null, c).do === 'done', facing = over.length ? [SAY.facing(NAMES[c.see('U', 'U')], NAMES[c.see('F', 'F')])] : [], again = been.has(name);
      const head = own ? [us(name === 'centres' ? 'step1' : 'step2')] : [...(name === 'cross' && !been.has('cross') ? [us('step3'), ...why(us('goal3'))] : []), SAY.step[name]]; been.add(name);
      if (done) { step({ title, acts: [...head, ...over, own ? us(name === 'centres' ? 'already1' : 'already2') : SAY.already[name]], intro: true, wait: false }); return null; }
      const last = ['up', 'sides', 'places', 'twist'].includes(name), goal = own ? us(name === 'centres' ? 'goal1' : 'goal2') : SAY.goal[name], some = k && (own ? us(name === 'centres' ? 'some1' : 'some2', { n: k }) : SAY.some(k, { cross: 'white edge', corners: 'white corner', middle: 'middle edge' }[name]));
      step({ title, acts: [...head, ...over, ...facing, ...(again ? [] : why(goal)), ...(MATTERS[name] ? once(SAY.grey) : []), ...why(some), ...(name === 'twist' ? [SAY.noTurn(NAMES[see('F', 'F')]), SAY.broken] : []), ...(signed || !last ? [] : [{ say: SAY.signs, signs: true }])], intro: true }); if (last) signed = true;
      hit = ask(null);
    }
    for (let n = 0; hit.do !== 'done'; n++) {
      if (hit.do === 'again') return hit.step;
      if (hit.do === 'none') { round++; step({ title: 'No answer', acts: [SAY.none6], end: true, none: true }); return 'none'; }
      if (n > 99) throw new Error('no end');
      played = hit.rule || null;
      (hit.flipped ? flipped : hit.rule?.case === 'corner-swap' ? swapped : GOAL[name] ? pieces : { centres, pairs, up, sides, places, twist }[name])(hit, now, name);
      now.last = hit.do === 'case' ? hit.rule.case : hit.do;
      hit = ask(now.piece);
    }
    if (slow && (own || SAY.over[name])) round++, step({ title, acts: own ? tell(name, hit).map(s => s.en) : [SAY.over[name]], over: true, wait: false });
    return null;
  }

  // ---- One answer of the engine -> steps for the reader

  /** Centres: first whose turn it is, then a whole row or one piece. The pieces are pink, the places they go to cyan. */
  function centres(hit, now) {
    const { colour } = hit, name = us('centreName', { colour });
    if (now.colour !== colour) {
      const moves = hit.do === 'hold' ? hit.moves : [], home = [...FACES].find(f => goes(f + '22', moves)[0] === 'F'), ids = MIDDLE[home].filter(id => cube.colours[id] === colour), marks = ids.length ? pink(ids) : []; now.colour = colour; round++;
      step({ title: name, acts: [...tell('centres', { ...hit, do: 'hold' }).map(s => ({ say: s.en, marks, rest: true })), ...whole(moves)], marks: after(marks, moves), wait: slow });
      if (moves.length) return;
    }
    if (hit.do === 'hold') return step({ title: name, acts: whole(hit.moves), wait: slow });
    const row = hit.rule.case === 'centre-row', { before, moves, after: home } = hit, title = us(row ? 'rowName' : 'oneName'), words = tell('centres', hit).map(s => s.en), does = hit.behind ? us('one', { colour }) : words.pop(), from = id => Object.keys(carry(moves[0])).find(x => goes(x, before) === id);
    const holes = row ? ['F23', 'F33'] : ['F22'], marks = [{ ids: holes.map(from), colour: 'cyan', sets: true }, ...pink(...(row ? ['D22', 'D32'] : ['D22']).map(id => [from(id)]))];
    round++;
    if (before.length) step({ title: before.join(' '), name: title, big: true, sequence: before, together: true, acts: [...[...words, ...why(us(row ? 'setRow' : 'setOne'))].map((t, i) => (i ? t : { say: t, marks })), ...before.map(m => ('xyz'.includes(m[0]) ? { move: m, say: words.length ? SAY.move(m) : us('hold' + m), arrows: [['layer', m]] } : turns([m])[0]))], before: marks, marks: after(marks, before), wait: slow });
    play(title, [[...moves, ...home]], [[does]], after(marks, before).map(({ sets, ...m }) => m), null, [[['up', SPOT[holes[0]]]]]);
  }
  /** Where a square goes with these turns. */
  function goes(id, moves) { return moves.reduce((x, m) => carry(m)[x], id); }

  /** Pairs: an open edge to the front left, its partner to the front right, perhaps turned round, then joined. */
  function pairs(hit, now) {
    const words = tell('pairs', hit).map(s => s.en), key = p => Object.values(p).map(id => cube.colours[id]).sort().join('');
    if (hit.do !== 'case' && !hit.rule) {
      round++; const marks = pink(squares(hit.at)), name = us('openName');
      if (hit.do === 'set') return set(name, words, hit.moves, marks);
      return step({ title: name, acts: [{ say: words[0], marks, rest: slow }, ...whole(hit.moves)], marks: after(marks, hit.moves), wait: slow });
    }
    if (!now.last || now.last === 'edge-pair') round++;
    const marks = pink(Object.values(AT[hit.at].find(p => key(p) === hit.piece && p !== AT.FL[1])), Object.values(AT.FL[1]));
    if (hit.do === 'set') return set(us('partnerName'), words, hit.moves, marks);
    const join = hit.rule.case === 'edge-pair';
    play(us(join ? 'joinName' : 'flipName'), hit.rule.parts, [words], marks, null, join ? [[['layer', 'd', 'FL']]] : []);
  }

  /** Special case A: count, the pair to the top front, the long sequence or the short one. */
  function flipped(hit, now) {
    const [count, does] = tell('up', hit).map(s => s.en), name = us('caseA'), TOP = ['UF', 'UR', 'UB', 'UL'];
    if (now.last !== 'set') { round++; step({ title: name, acts: [...once(us('noMistake')), { say: count, marks: orange(TOP.filter(at => see(at, 'U') === 'Y')), rest: true }], marks: orange(TOP.filter(at => see(at, 'U') === 'Y')), special: 'A', wait: slow }); }
    if (hit.do === 'set') return set(name, [does], hit.moves, orange([{ U: 'UR', U2: 'UB', "U'": 'UL' }[hit.moves[0]]]));
    play(name, hit.rule.parts, [[does]], pink(squares('UF')), null, [[['roll', 'UF', 'F']]]);
  }
  /** Special case B: count, then the front and the back pair change places. */
  function swapped(hit) {
    const [count, does] = tell('places', hit).map(s => s.en), name = us('caseB'); round++;
    step({ title: name, acts: [...once(us('noMistake')), { say: count, marks: orange(hit.right), rest: true }], marks: orange(hit.right), special: 'B', wait: slow });
    play(name, hit.rule.parts, [[does]], pink(squares('UF'), squares('UB')), null, [[['swap', 'UF', 'UB']]]);
  }

  /** The white cross, the white corners, the second layer: one piece after the other. */
  function pieces(hit, now, name) {
    const what = Big(names(hit.piece).join('-')) + ' ' + kind(hit.piece), marks = road(hit.at, hit.to), rule = hit.rule && hit.rule.case, first = hit.piece !== now.piece;
    if (first) round++;
    // which piece, and the cube is turned so that its place is in front
    const side = name === 'middle' && !hit.stuck && now.side !== hit.piece;
    if (first || hit.do === 'hold' || side) {
      const hold = hit.do === 'hold' ? hit.moves : [], acts = [];
      if (first && hit.stuck) acts.push(SAY.stuck); else if (first && name === 'middle') acts.push(...once(SAY.look3));
      if (first) acts.push({ say: SAY.now(hit.piece, names(hit.piece)), marks, rest: true });
      if (hit.stuck) acts.push(...why(SAY.stuckFront));
      if (side) { acts.push(...why(SAY.side(NAMES[hit.side]))); now.side = hit.piece; }
      if (first) now.place = hit.at !== hit.to && SAY.place[name];
      if (first && hit.out && hold.length) acts.push(...why(SAY.topWrong, SAY.stuckFront));      // a corner on top: it comes to the front right first, its place after that
      acts.push(...whole(hold));
      if (now.place && !hit.out) { now.place = null; if (slow || !known.has(SAY.place[name])) acts.push(SAY.place[name]); known.add(SAY.place[name]); }
      now.piece = hit.piece; if (first) now.last = null;
      if (acts.length) step({ title: what, acts, before: first ? [] : marks, marks: after(marks, hold), wait: slow });
      if (hold.length) return;
    }
    if (hit.do === 'set') return set(what, name === 'cross' ? [SAY.atBottom, SAY.under] : why(!now.last && name !== 'middle' && SAY.atBottom, name === 'middle' ? SAY.above : SAY.under), hit.moves, marks);
    if (name === 'cross') return cross(what, hit, now, marks);
    const white = hit.rule.shows && hit.rule.shows.split(' ')[1];
    if (rule === 'corner-out') return play(what, hit.rule.parts, [why(hit.at === hit.to ? SAY.topTurned : !(hit.out && now.last === 'hold') && SAY.topWrong, SAY.takeOut)], marks, null, [[['down', hit.at, find(cube.copy().turn(hit.rule.parts.flat().join(' ')), pieceAt(cube, hit.at))]]]);
    if (rule === 'corner-in') return play(what, hit.rule.parts, [why(!now.last && SAY.atBottom, SAY.white[white], white === 'D' && SAY.roll)], marks, white === 'D' ? null : SAY.good, [[white === 'D' ? ['tip'] : ['rise', white]]]);
    if (rule === 'middle-out') return play(what, hit.rule.parts, [why(SAY.lift)], marks, null, [[['pop']]]);
    return play(what, hit.rule.parts, [why(SAY.goes[hit.to])], marks, SAY.good, [[['in', hit.to === 'FR' ? 1 : -1]]]);
  }

  /** Step 1: turn the top so that the place comes to the edge, put the edge in, turn the top back. */
  function cross(what, hit, now, marks) {
    const others = count(cube, 'cross'), back = it => (others ? (others === 1 ? SAY.topBack.one : SAY.topBack.all) : it ? SAY.topBack.it : SAY.topBack.none);
    if (hit.rule.case === 'cross-out') {
      const why1 = hit.at === hit.to ? [SAY.topTurned, SAY.again] : [SAY.topWrong], [there] = hit.before, [home] = hit.after;
      return thoughts(what, 'out' + hit.at, [...(there ? [{ move: there, say: [...why1, SAY.toRight] }] : []), { move: hit.moves[0], say: [...(there ? [] : why1), SAY.down] }, ...(home ? [{ move: home, say: [back(false)] }] : [])], marks);
    }
    const [at, white] = [hit.rule.at, hit.rule.shows.split(' ')[1]], where = now.last ? null : at === 'DF' ? SAY.atBottom : at[0] === 'B' ? SAY.atBack : SAY.inFront, done = { tail: SAY.good };
    if (hit.rule.parts.length === 2) {                                              // to the front right first; from there it is the case of that place
      marks = thoughts(what, at + white, [{ move: hit.moves[0], say: [where, SAY.white[white], SAY.toSide] }], marks, { over: false });
      return thoughts(what, 'FRF', row(hit.rule.parts[1], [SAY.white.F]), marks, done);
    }
    if (hit.rule.parts.length === 3) {                                              // at the back: the whole cube turns, so that the edge is in front, and back at the end
      const [[there], turns3, [home]] = hit.rule.parts;
      return thoughts(what, at + white + 'y', [{ move: there, say: [where, SAY.white[white], at === 'BR' ? SAY.stuckFront : SAY.frontLeft] }, ...row(turns3, [SAY.white.F], SAY.comes), { move: home, say: [] }], marks, done);
    }
    if (hit.moves.length === 1) return thoughts(what, at + white, [{ move: hit.moves[0], say: at === 'DF' ? [where, SAY.white.D, SAY.straight] : [where, SAY.fitsFront] }], marks, done);
    return thoughts(what, at + white, row(hit.moves, [where, SAY.white[white]]), marks, done);
    /** The three thoughts: the place comes to the edge, the edge goes in, the top goes back. */
    function row([there, into, home], lead, comes = there === 'U2' ? SAY.comesBack : SAY.comes) { return [{ move: there, say: [...lead, comes] }, { move: into, say: [SAY.upBack[into] || SAY.up] }, { move: home, say: [back(true)] }]; }
  }

  /** Step 4a: a dot, an L or a line. */
  function up(hit, now) {
    const name = { dot: 'A dot', L: 'An L', line: 'A line' }[hit.shape], marks = orange(hit.up);
    if (now.last !== 'set') { round++; step({ title: name, acts: [...once(SAY.only4).flatMap(t => [t, { rest: true }]), marks.length ? { say: SAY.shape[hit.shape], marks, rest: true } : SAY.shape[hit.shape]], marks, wait: slow }); }
    if (hit.do === 'set') return set(name, why(hit.shape === 'L' ? SAY.holdL : SAY.holdLine), hit.moves, marks);
    const row = hit.rule.parts[0].join(' '), one = cases3.filter(c => c.case === 'cross-up' && c.moves.length > 1).every(c => c.moves.join(' ') === row);       // one row for all three
    const does = ways(hit.rule.parts);
    play(name, hit.rule.parts, [why(!one || hit.shape === 'L' && !known.has('row ' + row) ? SAY.cross : (known.has('row ' + row) ? SAY.makes : SAY.makesFirst)[hit.shape])], [], null, does.map(d => d.arrows), does.map(d => d.marks));
  }

  /** For each part of a row that makes the cross: the edges of the top that go to another place (always the same three), and the way of the yellow of each: from the square where it is to the
   *  square where it ends. So the same row looks the same on a dot, an L and a line. A turn between two rows: where the yellow ones go. */
  function ways(parts) {
    const c = cube.copy(), TOP = ['UF', 'UR', 'UB', 'UL'], yellow = at => [...at].find(f => c.see(at, f) === 'Y');
    return parts.map(moves => {
      const was = TOP.map(at => [at, pieceAt(c, at), yellow(at)]); c.turn(moves.join(' '));
      if (moves.length === 1) { const marks = orange(was.filter(w => w[2] === 'U').map(w => w[0])); return { marks, arrows: way1(marks, moves) }; }
      const gone = was.filter(([at, piece]) => pieceAt(c, at) !== piece);
      return { marks: orange(gone.map(w => w[0])), arrows: gone.map(([at, piece, face]) => { const to = TOP.find(x => pieceAt(c, x) === piece); return ['go', at, face, to, yellow(to)]; }) };
    });
  }

  /** Step 4b: the right edge, then the back, then the last two. */
  function sides(hit) {
    round++;
    const name = 'The side colours';
    if (hit.do === 'set') return set(name, why(SAY.right4), hit.moves, road(hit.at, hit.to));
    const swap = () => { const t = known.has('swap') ? SAY.sameSwap : SAY.swap; known.add('swap'); return t; }, both = [['swap', 'UF', 'UL']];       // one sequence, and each time the reader hears that it is the same
    if (hit.last) return play(name, hit.rule.parts, [[SAY.lastTwo, swap()]], orange(['UF', 'UL']), null, [both]);
    const words = hit.at === 'UL' ? [[SAY.backLeft, SAY.swapReady], [swap()], [SAY.swapBack]] : [[SAY.backFront, swap()], [SAY.swapReady], [swap()], [SAY.swapBack]];
    let marks = road(hit.at, hit.to);
    const arrows = hit.rule.parts.map(p => { const l = p.length > 1 ? both : way1(marks, p); marks = after(marks, p); return l; });
    play(name, hit.rule.parts, words, road(hit.at, hit.to), null, arrows, hit.rule.parts.map(p => (p.length > 1 ? orange(['UF', 'UL']) : null)));
  }

  /** Step 5: one corner stays, three go round. */
  function places(hit, now) {
    const name = 'Corners to their places', three = orange(['UFL', 'UBR', 'UBL']), arrows = [[['round', 'UFL', 'UBR', 'UBL']]];
    if (!hit.right.length) { round++; return play(name, hit.rule.parts, [[SAY.none]], three, null, arrows); }
    if (now.last !== 'places' && now.last !== 'hold') {
      round++;
      const hold = hit.do === 'hold' ? hit.moves : [], marks = orange(hit.right);
      step({ title: name, acts: [{ say: SAY.one, marks, rest: true }, ...why(SAY.stays), ...whole(hold)], marks: after(marks, hold), wait: slow });
      if (hold.length) return;
    }
    play(name, hit.rule.parts, [now.last === 'places' ? [SAY.roundAgain] : why(SAY.round)], three, null, arrows);
  }

  /** Step 6: the corners one after the other at the front right; only U between them. */
  function twist(hit, now) {
    round++;
    if (hit.last) return set('The last turn', why(SAY.sides), hit.moves, [], false);
    const marks = orange([hit.at]);
    if (hit.do === 'set') return set('The next corner', why(now.last === 'twist' ? SAY.next6 : SAY.find6), hit.moves, marks);
    play('Turn the corner', hit.rule.parts, [[SAY.times[hit.rule.parts.length]]], marks, null, [[['roll', hit.at, hit.rule.shows.split(' ')[1]]]]);
  }
}

/** The way back for "I'm lost": every look that the cube had, the newest first: {step, done (turns of that step), cube}. */
export function history(steps, at) {
  const out = [], look = c => JSON.stringify(c.colours);
  for (let i = at; i >= 0; i--) for (let done = steps[i].turn.length; done >= 0; done--) {
    const cube = steps[i].cube.copy().turn(steps[i].turn.slice(0, done).join(' '));
    if (!out.length || look(out[out.length - 1].cube) !== look(cube)) out.push({ step: i, done, cube });
  }
  return out;
}
