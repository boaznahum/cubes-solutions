// Turns the solution (engine.js) into steps for the reader. Every step: what is said, what to turn, what to see. It is data: tests read it too.
// acts, in order: a sentence; {say, marks, rest}: these outlines fade in while it is said, rest: then time to look; {move, say}: first the
// sentence, then the turn. An orange outline goes with its piece when the cube turns, a cyan one is a place and stays.
// Two ways. "beginner": with the reasons; the first time a row of moves comes, one move for each Next, after that flowing. "advanced": what to do.
import { STEPS, next } from './engine.js';
import { carried } from './draw.js';
import { NAMES } from './legal.js';

const NUMBER = ['no', 'one', 'two', 'three', 'four'], Big = t => t[0].toUpperCase() + t.slice(1), ORDER = 'WYBRGO';
const names = piece => [...piece].sort((a, b) => ORDER.indexOf(a) - ORDER.indexOf(b)).map(c => NAMES[c]), list = l => (l.length > 2 ? `${l.slice(0, -1).join(', ')} and ${l[l.length - 1]}` : l.join(' and '));
const kind = piece => (piece.length === 3 ? 'corner' : 'edge');
/** The guide's steps as the reader counts them (4a and 4b are both step 4), and their place in the guide's page. */
export const STAGES = { cross: [1, 'White cross', 'cross'], corners: [2, 'White corners', 'corners'], middle: [3, 'Middle layer', 'middle'], up: [4, 'Yellow cross', 'yellow-cross'], sides: [4, 'Yellow cross', 'yellow-cross'], places: [5, 'Corners to their places', 'corner-places'], twist: [6, 'Turn the corners', 'twist'] };

// Every sentence is one of a limited number, so that each can be a sound file (build/voice_list.mjs lists them all).
export const SAY = {
  cube: { photos: 'This is your cube.', bank: 'This is the cube you chose.', scramble: 'This is the scrambled cube.' },
  facing: (up, front) => `The ${up} face is on top, the ${front} face is in front.`,
  plan: 'We solve it in six steps, layer by layer.',
  start: 'Press Next to start.',
  ready: 'This cube is solved already.',
  // a step begins
  step: { cross: 'Step 1: the white cross.', corners: 'Step 2: the white corners.', middle: 'Step 3: the middle layer.', up: 'Step 4: the yellow cross.', sides: 'Now the side colours of the yellow cross.', places: 'Step 5: the yellow corners go to their places.', twist: 'Step 6: turn the yellow corners.' },
  goal: { cross: 'The goal: a white cross on top, and each white edge also fits the centre below it.', corners: 'The goal: the whole white layer, with one colour in the top row of each face.', middle: 'The goal: the two bottom layers. Four edges are missing, the ones with no yellow.', up: 'The goal: a yellow cross on top.', sides: 'The goal: each edge of the cross also fits the centre below it.', places: 'The goal: each corner is between the centres of its three colours. It may still be turned.', twist: 'The goal: the cube is solved.' },
  grey: "Grey pieces don't matter yet.",
  over: { cross: 'The white cross is done.', corners: 'The white layer is done.', middle: 'The two bottom layers are done.', up: 'The yellow cross is there.', sides: 'The yellow cross is done.', places: 'All four corners are in their places.' },
  already: { cross: 'The white cross is done already.', corners: 'The white corners are done already.', middle: 'The middle layer is done already.', up: 'The yellow cross is there already.', sides: 'The side colours fit already.', places: 'The corners are in their places already.', twist: 'The corners are right already.' },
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
  makes: { dot: 'The same moves make an L of the dot.', L: 'The same moves make a line of the L.', line: 'The same moves make the cross of the line.' },
  makesFirst: { dot: 'These moves make an L of the dot.', L: 'These moves make a line of the L.', line: 'These moves make the cross of the line.' },
  cross: 'These moves make the cross.',
  right4: 'Turn U until the right edge fits the right centre.',
  backLeft: 'The edge for the back is on the left: orange.',
  backFront: 'The edge for the back is in front: orange.',
  lastTwo: 'The right and the back fit. The left and the front must be swapped.',
  swap: 'This is the swap: the left and the front edge change places.',
  swapAgain: 'Now the swap again.',
  swapFirst: 'First one turn, so that this edge is in front.',
  swapBack: 'Turn U back.',
  swapNext: 'One turn the other way.',
  // step 5
  one: 'One corner is in its place, between the centres of its three colours: orange.',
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
  sides: 'Every corner shows yellow on top. Turn U until the faces fit.',
  solved: 'The cube is solved. Well done!',
  none6: 'The guide has no answer for this cube.',
};

/** Which squares have their colour in this step; the others are grey. A piece is named by its colours. */
export const MATTERS = {
  cross: piece => piece.length === 2 && piece.includes('W'), corners: piece => piece.includes('W'), middle: piece => !piece.includes('Y'),
  up: (piece, colour) => !piece.includes('Y') || (piece.length === 2 && colour === 'Y'), sides: piece => !piece.includes('Y') || piece.length === 2,
};
/** The places that a step fills, one after the other. */
const GOAL = { cross: ['UF', 'UR', 'UB', 'UL'], corners: ['UFR', 'UBR', 'UBL', 'UFL'], middle: ['FR', 'BR', 'BL', 'FL'] };
const fits = (cube, at) => [...at].every(f => cube.see(at, f) === cube.see(f, f));
/** How many pieces of this step are right, or null if the step isn't one piece after the other. */
function count(cube, stage) {
  if (!GOAL[stage]) return null;
  const c = cube.copy(); if (c.see('U', 'U') !== (stage === 'middle' ? 'Y' : 'W')) c.turn('x2');
  return GOAL[stage].filter(at => fits(c, at)).length;
}
/** The turns of the whole cube that bring it to the hold of the start: white on top and blue in front; if the white layer is done already, yellow on top. */
export function holding(cube) {
  const moves = [], c = cube.copy(), bring = (list, face, colour) => { const m = list.find(m => c.copy().turn(m).see(face, face) === colour); if (m) { moves.push(m); c.turn(m); } }, Y = ['', 'y', 'y2', "y'"];
  bring(['', 'x2', 'x', "x'", 'z', "z'"], 'U', 'W'); bring(Y, 'F', 'B');
  if (count(c, 'cross') === 4 && count(c, 'corners') === 4) { moves.push('x2'); c.turn('x2'); bring(Y, 'F', 'B'); }
  return moves.join(' ');
}
export const held = cube => cube.copy().turn(holding(cube));

/** All steps from this cube to the end. Each: {stage, round, count, cube (before the turn), after, turn: [moves], title, acts, before, marks (the outlines at its start and its end), wait, ...}
 *  open: {stage, intro}: begin in this stage, with or without its first words (the reader changed the way). */
export function script(start, rules, way, { from = 'photos', open = null } = {}) {
  const steps = [], cube = start.copy(), slow = way === 'beginner', known = new Set(), told = new Set(), see = (a, f) => cube.see(a, f);
  let stage = open ? open.stage : 'start', round = 0, played = null, counted = [null, null];       // how many pieces are right, counted when a round begins
  const step = s => {
    const before = cube.copy(), turn = s.acts.filter(a => a.move).map(a => a.move);
    turn.forEach(m => cube.turn(m));
    if (s.over || counted[0] !== round) counted = [round, count(before, stage)];
    steps.push({ stage, round, count: counted[1], before: [], marks: [], wait: true, ...s, turn, cube: before, after: cube.copy() });
  };
  const after = (marks, moves) => moves.reduce(carried, marks), orange = ats => ats.map(at => ({ at, colour: 'orange' }));
  const road = (at, to) => [...(to && to !== at ? [{ at: to, colour: 'cyan' }] : []), { at, colour: 'orange' }];
  const turns = moves => moves.map(m => ({ move: m, say: SAY.move(m) })), whole = moves => moves.map(m => ({ move: m, say: SAY.turnTo[m] }));
  /** Only the beginner hears these; only the first time. */
  const why = (...l) => (slow ? l.flat().filter(Boolean) : []), once = t => { if (known.has(t)) return []; known.add(t); return why(t); };

  /** A case: words[k] before its part number k. A row of moves is slow the first time (one move for each Next) and flowing after that. */
  function play(name, parts, words, marks, tail = null) {
    parts.forEach((moves, k) => {
      const row = moves.join(' '), last = k === parts.length - 1, sum = parts.length > 1 ? `${k + 1} of ${parts.length}` : '', say = (words[k] || []).filter(Boolean);
      const lead = say.map((t, i) => (i || k ? t : { say: t, marks })), done = why(last && tail), base = { big: true, name, sum, sequence: moves, rule: played };
      const fresh = slow && moves.length > 1 && !known.has('row ' + row), again = slow && moves.length > 1 && !fresh && !k && !told.has(row);
      known.add('row ' + row); if (again) told.add(row);
      if (!fresh) { step({ ...base, title: row, acts: [...lead, ...(again ? [SAY.same] : []), ...turns(moves), ...done], together: true, before: marks, marks: after(marks, moves), wait: slow || last }); marks = after(marks, moves); return; }
      moves.forEach((m, i) => { step({ ...base, title: row, at: i, acts: [...(i ? [] : [...lead, SAY.moves]), ...turns([m]), ...(i === moves.length - 1 ? done : [])], before: marks, marks: after(marks, [m]) }); marks = after(marks, [m]); });
    });
  }
  /** A turn that brings something to where it must be. */
  const set = (name, words, moves, marks) => step({ title: moves.join(' '), name, big: true, sequence: moves, together: true, acts: [...words, ...turns(moves)], before: marks, marks: after(marks, moves), wait: slow });

  if (!open) {
    const front = NAMES[see('F', 'F')], up = NAMES[see('U', 'U')], over = cube.solved();
    step({ title: { bank: 'The cube you chose', scramble: 'The scrambled cube' }[from] || 'Your cube', acts: over ? [SAY.cube[from], SAY.ready] : [SAY.cube[from], { rest: true }, SAY.facing(up, front), ...why(SAY.plan), SAY.start], end: over });
    if (over) return steps;
  }
  for (const name of STEPS.slice(open ? STEPS.indexOf(open.stage) : 0)) {
    if (cube.solved()) break;
    stage = name; round++;
    const title = STAGES[name][1], ask = piece => next(name, rules, see, piece), now = { piece: null, last: null, side: null };
    let hit = ask(null);
    if (!(open && open.stage === name && !open.intro)) {
      // the white layer was done from the start: the cube is held with yellow on top
      const under = 'cross corners'.includes(name) && see('U', 'U') === 'Y', over = hit.over ? whole(hit.moves) : [], c = cube.copy(); over.forEach(a => c.turn(a.move));
      const n = count(c, name), done = under || next(name, rules, (a, f) => c.see(a, f)).do === 'done', facing = over.length ? [SAY.facing('yellow', NAMES[c.see('F', 'F')])] : [];
      if (done) { step({ title, acts: [SAY.step[name], ...over, SAY.already[name]], intro: true, wait: false }); continue; }
      step({ title, acts: [SAY.step[name], ...over, ...facing, ...why(SAY.goal[name]), ...(MATTERS[name] ? once(SAY.grey) : []), ...why(n && SAY.some(n, { cross: 'white edge', corners: 'white corner', middle: 'middle edge' }[name])), ...(name === 'twist' ? [SAY.noTurn(NAMES[see('F', 'F')]), SAY.broken] : [])], intro: true });
      hit = ask(null);
    }
    for (let n = 0; hit.do !== 'done'; n++) {
      if (hit.do === 'none') { step({ title: 'No answer', acts: [SAY.none6], end: true, none: true }); return steps; }
      if (n > 80) throw new Error('no end');
      played = hit.rule || null;
      (GOAL[name] ? pieces : { up, sides, places, twist }[name])(hit, now, name);
      now.last = hit.do === 'case' ? hit.rule.case : hit.do;
      hit = ask(now.piece);
    }
    if (slow && SAY.over[name]) step({ title, acts: [SAY.over[name]], over: true, wait: false });
  }
  stage = 'twist';
  step({ title: 'Solved!', acts: [SAY.solved], end: true, done: true, wait: false });
  return steps;

  // ---- One answer of the engine -> steps for the reader

  /** Steps 1 to 3: one piece after the other. */
  function pieces(hit, now, name) {
    const what = Big(names(hit.piece).join('-')) + ' ' + kind(hit.piece), marks = road(hit.at, hit.to), rule = hit.rule && hit.rule.case, first = hit.piece !== now.piece;
    if (first) round++;
    // which piece, and the cube is turned so that its place is in front
    const side = name === 'middle' && !hit.stuck && now.side !== hit.piece;
    if (first || hit.do === 'hold' || side) {
      const hold = hit.do === 'hold' ? hit.moves : [], acts = [];
      if (first && hit.stuck) acts.push(SAY.stuck); else if (first && name === 'middle') acts.push(...once(SAY.look3));
      if (first) acts.push({ say: SAY.now(hit.piece), marks, rest: true });
      if (hit.stuck) acts.push(...why(SAY.stuckFront));
      if (side) { acts.push(...why(SAY.side(NAMES[hit.side]))); now.side = hit.piece; }
      acts.push(...whole(hold));
      if (first && hit.at !== hit.to && SAY.place[name]) acts.push(...why(SAY.place[name]));
      now.piece = hit.piece; if (first) now.last = null;
      if (acts.length) step({ title: what, acts, before: first ? [] : marks, marks: after(marks, hold), wait: slow });
      if (hold.length) return;
    }
    if (hit.do === 'set') return set(what, why(!now.last && name !== 'middle' && SAY.atBottom, name === 'middle' ? SAY.above : SAY.under), hit.moves, marks);
    const white = hit.rule.shows && hit.rule.shows.split(' ')[1];
    if (rule === 'cross-drop') return play(what, hit.rule.parts, [why(hit.at === hit.to ? SAY.topTurned : SAY.topWrong, SAY.drop)], marks);
    if (rule === 'cross-down') {
      const there = why(now.last !== 'cross-drop' && SAY.inMiddle), slide = hit.before.length;
      return play(what, slide ? [hit.before, ...hit.rule.parts, hit.after] : hit.rule.parts, slide ? [[...there, ...why(SAY.slide)], why(SAY.lower), why(SAY.slideBack)] : [[...there, ...why(SAY.lower)]], marks);
    }
    if (rule === 'corner-out') return play(what, hit.rule.parts, [why(hit.at === hit.to ? SAY.topTurned : SAY.topWrong, SAY.takeOut)], marks);
    if (rule === 'cross-in' || rule === 'corner-in') return play(what, hit.rule.parts, [why(!now.last && SAY.atBottom, SAY.white[white], rule === 'corner-in' && white === 'D' && SAY.roll)], marks, rule === 'corner-in' && white === 'D' ? null : SAY.good);
    if (rule === 'middle-out') return play(what, hit.rule.parts, [why(SAY.lift)], marks);
    return play(what, hit.rule.parts, [why(SAY.goes[hit.to])], marks, SAY.good);
  }

  /** Step 4a: a dot, an L or a line. */
  function up(hit, now) {
    const name = { dot: 'A dot', L: 'An L', line: 'A line' }[hit.shape], marks = orange(hit.up);
    if (now.last !== 'set') { round++; step({ title: name, acts: [...once(SAY.only4).flatMap(t => [t, { rest: true }]), marks.length ? { say: SAY.shape[hit.shape], marks, rest: true } : SAY.shape[hit.shape]], marks, wait: slow }); }
    if (hit.do === 'set') return set(name, why(hit.shape === 'L' ? SAY.holdL : SAY.holdLine), hit.moves, marks);
    const row = hit.rule.parts[0].join(' '), one = rules.filter(c => c.case === 'cross-up' && c.moves.length > 1).every(c => c.moves.join(' ') === row);       // one row for all three
    play(name, hit.rule.parts, [why(!one || hit.shape === 'line' && !known.has('row ' + row) ? SAY.cross : (known.has('row ' + row) ? SAY.makes : SAY.makesFirst)[hit.shape])], []);
  }

  /** Step 4b: the right edge, then the back, then the last two. */
  function sides(hit) {
    round++;
    const name = 'The side colours';
    if (hit.do === 'set') return set(name, why(SAY.right4), hit.moves, road(hit.at, hit.to));
    if (hit.last) return play(name, hit.rule.parts, [[SAY.lastTwo, ...why(SAY.swap)]], orange(['UF', 'UL']));
    const left = hit.at === 'UL';
    play(name, hit.rule.parts, left ? [[SAY.backLeft, ...why(SAY.swapFirst)], why(SAY.swap), why(SAY.swapBack)] : [[SAY.backFront, ...why(SAY.swap)], why(SAY.swapNext), why(SAY.swapAgain), why(SAY.swapBack)], road(hit.at, hit.to));
  }

  /** Step 5: one corner stays, three go round. */
  function places(hit, now) {
    const name = 'Corners to their places';
    if (!hit.right.length) { round++; return play(name, hit.rule.parts, [[SAY.none]], []); }
    if (now.last !== 'places' && now.last !== 'hold') {
      round++;
      const hold = hit.do === 'hold' ? hit.moves : [], marks = orange(hit.right);
      step({ title: name, acts: [{ say: SAY.one, marks, rest: true }, ...why(SAY.stays), ...whole(hold)], marks: after(marks, hold), wait: slow });
      if (hold.length) return;
    }
    const way = hit.rule.to && SAY.roundWay[hit.to];
    play(name, hit.rule.parts, [now.last === 'places' ? [SAY.roundAgain] : way ? [way] : why(SAY.round)], orange(['UFR']));
  }

  /** Step 6: the corners one after the other at the front right; only U between them. */
  function twist(hit, now) {
    round++;
    if (hit.last) return set('The last turn', why(SAY.sides), hit.moves, []);
    const marks = orange([hit.at]);
    if (hit.do === 'set') return set('The next corner', why(now.last === 'twist' ? SAY.next6 : SAY.find6), hit.moves, marks);
    play('Turn the corner', hit.rule.parts, [[SAY.times[hit.rule.parts.length]]], marks);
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
