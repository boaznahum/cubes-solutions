// Turns the solution (engine.js) into steps for the reader. Every step: what is said, what to turn, what to see. It is data: tests read it too.
// acts: in order, a sentence, or {move, say}: the sentence first, and when it is over the turn; {say, marks}: these outlines fade in while it
// is said; {marks} alone: they fade to these; rest: then time to look. An outline goes with its piece when the cube turns.
// Two ways. "beginner": step by step, with the reasons, the first time a row of moves comes one move for each Next, after that flowing.
// "advanced": straight to what to do.
import { STEPS, next } from './engine.js';
import { Cube } from './cube.js';
import { movedTo } from './draw.js';
import { NAMES } from './legal.js';

const NUMBER = ['no', 'one', 'two', 'three', 'four'], Big = t => t[0].toUpperCase() + t.slice(1), ORDER = 'WYBRGO';
const names = piece => [...piece].sort((a, b) => ORDER.indexOf(a) - ORDER.indexOf(b)).map(c => NAMES[c]), list = l => (l.length > 2 ? `${l.slice(0, -1).join(', ')} and ${l[l.length - 1]}` : l.join(' and '));
const kind = piece => (piece.length === 3 ? 'corner' : 'edge');
/** The guide's steps as the reader counts them: 4a and 4b are both step 4. */
export const STAGES = { cross: [1, 'White cross', 'cross'], corners: [2, 'White corners', 'corners'], middle: [3, 'Middle layer', 'middle'], up: [4, 'Yellow cross', 'yellow-cross'], sides: [4, 'Yellow cross', 'yellow-cross-4b-the-cross-s'], places: [5, 'Corners to their places', 'corner-places'], twist: [6, 'Turn the corners', 'twist'] };

// Every sentence is one of a limited number, so that each can be a sound file (build/voice_list.mjs lists them all).
export const SAY = {
  cube: { photos: 'This is your cube.', bank: 'This is the cube you chose.', scramble: 'This is the scrambled cube.' },
  facing: (up, front) => `The ${up} face is on top, the ${front} face is in front.`,
  plan: 'We solve it in six steps, layer by layer.',
  start: 'Press Next to start.',
  // a step begins
  step: { cross: 'Step 1: the white cross.', corners: 'Step 2: the white corners.', middle: 'Step 3: the middle layer.', up: 'Step 4: the yellow cross.', sides: 'Now the side colours of the yellow cross.', places: 'Step 5: the yellow corners go to their places.', twist: 'Step 6: turn the yellow corners.' },
  goal: { cross: 'The goal: a white cross on top, and each white edge also fits the centre below it.', corners: 'The goal: the whole white layer, with one colour in the top row of each side.', middle: 'The goal: the two bottom layers. Four edges are missing, the ones with no yellow.', up: 'The goal: a yellow cross on top.', sides: 'The goal: each edge of the cross also fits the centre below it.', places: 'The goal: each corner is between the centres of its three colours. It may still be turned.', twist: 'The goal: the cube is solved.' },
  grey: "Grey pieces don't matter yet.",
  over: { cross: 'The white cross is done.', corners: 'The white layer is done.', middle: 'The two bottom layers are done.', up: 'The yellow cross is there.', sides: 'The yellow cross is done.', places: 'All four corners are in their places.' },
  already: { cross: 'The white cross is done already.', corners: 'The white corners are done already.', middle: 'The middle layer is done already.', up: 'The yellow cross is there already.', sides: 'The side colours fit already.', places: 'The corners are in their places already.' },
  some: (n, what) => (n === 1 ? `One ${what} is in its place already.` : `${Big(NUMBER[n])} ${what}s are in their places already.`),
  // turning the whole cube: said each time what it does
  turnTo: { y: 'Turn the whole cube, y: like U, so the right face comes to the front.', y2: 'Turn the whole cube twice, y2: the back face comes to the front.', "y'": "Turn the whole cube back, y': the left face comes to the front.", x2: 'Turn the whole cube over, x2: yellow comes to the top.' },
  // a piece
  now: piece => `Now the ${list(names(piece))} ${kind(piece)}: orange.`,
  place: { cross: 'Its place is at the top, in front: cyan.', corners: 'Its place is at the top, in front, on the right: cyan.' },
  good: 'Good, it is in its place.',
  moves: 'Now do the moves.',
  same: 'You know these moves.',
  move: m => `${m}.`,
  // step 1
  topWrong: 'It is on top, but not in its place.',
  topTurned: 'It is in its place, but turned the wrong way.',
  drop: 'One turn takes it down to the middle layer.',
  inMiddle: 'It is in the middle layer.',
  slide: 'Turn the middle layer until the edge is in front.',
  lower: 'One turn of the front takes it to the bottom.',
  slideBack: 'Turn the middle layer back.',
  atBottom: 'It is at the bottom.',
  under: 'Turn D until it is right below its place.',
  white: { D: 'White faces down.', F: 'White faces the front.', R: 'White faces the right.' },
  // step 2
  takeOut: 'First we take it down to the bottom.',
  roll: 'These moves turn it, so that white faces a side.',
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
  held: 'It lies right already.',
  makes: { dot: 'These moves make an L of the dot.', L: 'The same moves make a line of the L.', line: 'The same moves make the cross of the line.' },
  makesFirst: { dot: 'These moves make an L of the dot.', L: 'These moves make a line of the L.', line: 'These moves make the cross of the line.' },
  cross: 'These moves make the cross.',
  right4: 'Turn U until the right edge fits the right centre.',
  backLeft: 'The edge for the back is on the left: orange.',
  backFront: 'The edge for the back is in front: orange.',
  lastTwo: 'The right and the back fit. The left and the front must be swapped.',
  swap: 'This is the swap: the left and the front edge change places.',
  swapAgain: 'Now the swap again.',
  swapFirst: 'First turn U the other way, so that the edge is in front.',
  swapBack: 'Turn U back.',
  swapNext: 'Turn U the other way.',
  // step 5
  one: 'One corner is in its place, with its three colours next to their centres: orange.',
  none: 'No corner is in its place. We do the moves once, then one is.',
  stays: 'It must be at the front, on the right. There it stays.',
  round: 'The moves take the other three corners one place further.',
  roundAgain: 'They are not in their places yet. The same moves once more.',
  roundWay: { UBR: 'The other three must go anticlockwise.', UBL: 'The other three must go clockwise.' },
  // step 6
  noTurn: colour => `From now on, don't turn the whole cube. The ${colour} face stays in front.`,
  broken: 'While we do this, the two bottom layers look broken. Keep going: they come back at the end.',
  find6: "Turn U' until a corner without yellow on top is at the front, on the right.",
  next6: "Yellow is on top now. Turn U' to bring the next corner.",
  times: { 2: 'Yellow is on the right. Do the four moves two times.', 4: 'Yellow is in front. Do the four moves four times.' },
  sides: 'Every corner shows yellow on top. Turn U until the sides fit.',
  solved: 'The cube is solved. Well done!',
  none6: 'The guide has no answer for this cube.',
};

/** Which squares have their colour in this step; the others are grey. A piece is named by its colours. */
export const MATTERS = {
  cross: piece => piece.length === 2 && piece.includes('W'), corners: piece => piece.includes('W'), middle: piece => !piece.includes('Y'),
  up: (piece, colour) => !piece.includes('Y') || piece.length === 2 && colour === 'Y', sides: piece => !piece.includes('Y') || piece.length === 2,
};

/** Is the white layer done? Then the cube is held with yellow on top from the start. */
const white = cube => { const see = (a, f) => cube.see(a, f); return ['cross', 'corners'].every(s => next(s, [], see).do === 'done'); };
/** How the cube is held at the start. cube: held in any way. */
export function held(cube) {
  const c = cube.copy(), bring = (face, colour) => ['', 'x2', 'x', "x'", 'z', "z'", 'y', 'y2', "y'"].find(m => c.copy().turn(m).see(face, face) === colour);
  c.turn(bring('U', 'W')); c.turn(['', 'y', 'y2', "y'"].find(m => c.copy().turn(m).see('F', 'F') === 'B'));
  if (white(c)) { c.turn('x2'); c.turn(['', 'y', 'y2', "y'"].find(m => c.copy().turn(m).see('F', 'F') === 'B')); }
  return c;
}

/** All steps from this cube to the end. Each: {stage, round, cube (before the turn), after, turn: [moves], title, acts, marks, wait, ...}
 *  open: {stage} = begin inside this stage, without the first words (the reader changed the way). */
export function script(start, rules, way, { from = 'photos', open = null } = {}) {
  const steps = [], cube = start.copy(), slow = way === 'beginner', known = new Set(), see = (a, f) => cube.see(a, f);
  let round = 0, stage = open ? open.stage : 'start', pending = [];
  /** full the first time, short after that */
  const once = (key, full, short = null) => { if (known.has(key)) return short === null ? [] : [short].flat(); known.add(key); return [full].flat(); };
  const step = s => {
    const before = cube.copy(), turn = s.acts.filter(a => a.move).map(a => a.move);
    turn.forEach(m => cube.turn(m));
    steps.push({ stage, round, marks: [], wait: true, ...s, turn, cube: before, after: cube.copy() });
  };
  const orange = (at, to) => [...(to && to !== at ? [{ at: to, colour: 'cyan' }] : []), ...(at ? [{ at, colour: 'orange' }] : [])];
  const turns = (moves, first) => moves.map((m, i) => ({ move: m, say: i || !first ? SAY.move(m) : first }));
  /** Where an outline is after these moves: orange goes with its piece, cyan is a place and goes only with the whole cube. */
  const after = (marks, moves) => moves.reduce((l, m) => l.map(x => (x.colour === 'orange' || 'xyz'.includes(m[0]) ? { ...x, at: movedTo(x.at, m) } : x)), marks);

  /** One case: words, then its moves. The first time slowly, one move for each Next; later, or in the advanced way, flowing. */
  function play(title, words, parts, marks, { say = null, key = parts.flat().join(' ') } = {}) {
    parts.forEach((moves, k) => {
      const extra = say ? [say[k]].flat().filter(Boolean) : [], lead = [...(k ? [] : words), ...extra], name = moves.join(' '), sum = parts.length > 1 ? `${k + 1} of ${parts.length}` : '';
      if (moves.length === 1) { step({ title: name, big: true, name: title, sum, acts: [...lead, ...turns(moves)], sequence: moves, marks: after(marks, moves), before: marks, wait: slow }); marks = after(marks, moves); return; }
      const fresh = slow && !known.has('row ' + name); known.add('row ' + name);
      if (fresh) moves.forEach((m, i) => { step({ title: name, big: true, name: title, sum, acts: [...(i ? [] : [...lead, SAY.moves]), ...turns([m])], sequence: moves, at: i, before: marks, marks: after(marks, [m]) }); marks = after(marks, [m]); });
      else { step({ title: name, big: true, name: title, sum, acts: [...lead, ...(slow && !k ? [SAY.same] : []), ...turns(moves)], sequence: moves, together: true, before: marks, marks: after(marks, moves) }); marks = after(marks, moves); }
    });
  }
  /** A turn that brings something to its place. */
  const set = (title, words, moves, marks) => step({ title, acts: [...words, ...turns(moves)], before: marks, marks: after(marks, moves), sequence: moves, big: true, together: true, wait: slow });

  const first = open ? STEPS.indexOf(open.stage) : 0;
  if (!open) {
    const up = NAMES[cube.see('U', 'U')], front = NAMES[cube.see('F', 'F')];
    step({ title: from === 'bank' ? 'The cube you chose' : from === 'scramble' ? 'The scrambled cube' : 'Your cube', acts: [SAY.cube[from], { rest: true }, SAY.facing(up, front), ...(slow ? [SAY.plan] : []), SAY.start] });
  }
  for (const name of STEPS.slice(first)) {
    stage = name; round++;
    const ask = mine => next(name, rules, see, mine), title = STAGES[name][1];
    let hit = ask(null), mine = null, played = 0, spoken = null;
    const done = cube.solved() && !open;
    if (done) break;
    // --- the step begins
    if (!open || name !== open.stage) {
      const lay = name === 'middle' && hit.do === 'hold' && hit.over;
      const over = lay ? [{ move: 'x2', say: SAY.turnTo.x2 }] : [];
      if (hit.do === 'done') { step({ title, acts: [SAY.step[name], SAY.already[name]], wait: false }); continue; }
      const ready = already(name);
      step({ title, acts: [SAY.step[name], ...over, ...(slow ? [SAY.goal[name], ...once('grey', SAY.grey)] : []), ...(ready ? [SAY.some(...ready)] : []), ...(name === 'twist' ? [SAY.noTurn(NAMES[cube.see('F', 'F')]), SAY.broken] : [])], intro: true, wait: slow });
      hit = ask(null);
    }
    // --- its pieces
    while (hit.do !== 'done') {
      if (hit.do === 'none') { step({ title: 'No answer', acts: [SAY.none6], end: true }); return steps; }
      if (steps.length > 900) throw new Error('no end');
      TELL[name](hit);
      mine = hit.piece || null; hit = ask(mine);
    }
    if (SAY.over[name]) step({ title, acts: [SAY.over[name]], wait: false, over: true });

    /** How many pieces are right already, in words. */
    function already(s) {
      if (!['cross', 'corners', 'middle'].includes(s)) return null;
      const c = cube.copy(); if (c.see('U', 'U') !== (s === 'middle' ? 'Y' : 'W')) c.turn('x2');
      const at = { cross: ['UF', 'UR', 'UB', 'UL'], corners: ['UFR', 'UBR', 'UBL', 'UFL'], middle: ['FR', 'BR', 'BL', 'FL'] }[s], n = at.filter(p => [...p].every(f => c.see(p, f) === c.see(f, f))).length;
      return n ? [n, { cross: 'white edge', corners: 'white corner', middle: 'middle edge' }[s]] : null;
    }
  }
  steps.length && (stage = 'twist');
  step({ title: 'Solved!', acts: [SAY.solved], end: true, done: true, wait: false });
  return steps;

  // Each step of the guide: one answer of the engine -> steps for the reader. (Function declarations: they are used above.)
  function piece(hit, stageName) {
    // the first words about this piece: which one, where it is, where it goes; and the cube is turned so that its place is in front
    round++; spokenOf = hit.piece;
    const marks = orange(hit.at, hit.to), acts = [{ say: SAY.now(hit.piece), marks, rest: slow }];
    const hold = hit.do === 'hold' ? hit.moves : [];
    acts.push(...hold.map(m => ({ move: m, say: SAY.turnTo[m] })));
    if (slow && SAY.place[stageName]) acts.push(...once('place ' + stageName, SAY.place[stageName]));
    step({ title: Big(names(hit.piece).join('-')) + ' ' + kind(hit.piece), acts, before: [], marks: after(marks, hold), wait: slow });
    return hit.do === 'hold';
  }
}
let spokenOf = null;
