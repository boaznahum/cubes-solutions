// Turns the solution (engine.js) into steps for the reader. Every step: what is said, what to turn, what to see. It is data: tests read it too.
// acts, in order: a sentence; {say, marks, rest}: these outlines fade in while it is said, rest: then time to look; {move, say}: first the
// sentence, then the turn. A pink outline goes with its piece when the cube turns, a cyan one is a place and stays; in step 1 it goes with the top, in steps 2 and 3 with the turn that takes its place away and with the one that brings it back.
// Two ways. "beginner": with the reasons; in Step 1 each turn has its own page and its own reason the first time; a row of moves is always on one page, after the arrows that say what it will do (#259). "advanced": what to do.
import { STEPS, next } from './engine.js';
import { carried, movedTo } from './draw.js';
import { NAMES } from './legal.js';
import { ORDER, back, grade, guided, real, startOf, table } from './colours.js';

const NUMBER = ['no', 'one', 'two', 'three', 'four'], Big = t => t[0].toUpperCase() + t.slice(1);
const list = l => (l.length > 2 ? `${l.slice(0, -1).join(', ')} and ${l[l.length - 1]}` : l.join(' and '));
const kind = piece => (piece.length === 3 ? 'corner' : 'edge');
/** The guide's steps as the reader counts them (4a and 4b are both step 4), and their place in the guide's page. */
export const STAGES = { cross: [1, 'White cross', 'cross'], corners: [2, 'White corners', 'corners'], middle: [3, 'Second layer', 'middle'], up: [4, 'Yellow cross', 'yellow-cross'], sides: [4, 'Yellow cross', 'yellow-cross'], places: [5, 'Corners to their places', 'corner-places'], twist: [6, 'Turn the corners', 'twist'] };

/** The names of the layers, here and nowhere else (Boaz, issue 1): the role first, then the colour. Not "top" or "bottom": that changes when the cube is turned over. */
const FIRST = 'first layer, the white one,', SECOND = 'second layer', LAST = 'last layer, the yellow one', TWO = 'first two layers';
// Every sentence is one of a limited number, so that each can be a sound file (build/voice_list.mjs lists them all).
export const SAY = {
  cube: { photos: 'This is your cube.', hand: 'This is your cube.', bank: 'This is the cube you chose.', scramble: 'This is the scrambled cube.' },
  facing: (up, front) => `The ${up} face is on top, the ${front} face is in front.`,
  from: { layer: `The ${FIRST} is done already. We start from it.`, cross: `The cross of the ${FIRST} is done already. We start from it.` },      // only Advanced: what is done, in any colour
  plan: 'We solve it in six steps, layer by layer.',
  start: 'Press Next to start.',
  ready: 'This cube is solved already.',
  // the reader has played with the cube (#279): by the number of the step that is next
  played: { 1: 'You changed the cube. We go on with Step 1.', 2: 'You changed the cube. Step 1 is done, we go on with Step 2.', ...Object.fromEntries([3, 4, 5, 6].map(n => [n, `You changed the cube. Steps 1 ${n === 3 ? 'and' : 'to'} ${n - 1} are done, we go on with Step ${n}.`])), solved: 'You changed the cube. Now it is solved!' },
  alike: 'Does your cube look like this now?',
  // a step begins
  step: { cross: 'Step 1: the white cross.', corners: 'Step 2: the white corners.', middle: `Step 3: the ${SECOND}.`, up: `Now the ${LAST}. Step 4: the yellow cross.`, sides: 'Now the side colours of the yellow cross.', places: 'Step 5: the yellow corners go to their places.', twist: 'Step 6: turn the yellow corners.' },
  goal: { cross: 'The goal: a white cross on top, and each white edge also fits the centre below it.', corners: `The goal: the whole ${FIRST} with one colour in the top row of each face.`, middle: `The goal: the ${TWO}. Four edges are missing, the ones with no yellow.`, up: 'The goal: a yellow cross on top.', sides: 'The goal: each edge of the cross also fits the centre below it.', places: 'The goal: each corner is between the centres of its three colours. It may still be turned.', twist: 'The goal: the cube is solved.' },
  grey: "Grey pieces don't matter yet.",
  over: { cross: 'The white cross is done.', corners: `The ${FIRST} is done.`, middle: `The ${TWO} are done.`, up: 'The yellow cross is there.', sides: 'The yellow cross is done.', places: 'All four corners are in their places.' },
  already: { cross: 'The white cross is done already.', corners: 'The white corners are done already.', middle: `The ${SECOND} is done already.`, up: 'The yellow cross is there already.', sides: 'The side colours fit already.', places: 'The corners are in their places already.', twist: 'The corners are right already.' },
  some: (n, what) => (n === 1 ? `One ${what} is in its place already.` : `${Big(NUMBER[n])} ${what}s are in their places already.`),
  // turning the whole cube: said each time what it does
  turnTo: { y: 'Turn the whole cube, y: like U, so the right face comes to the front.', y2: 'Turn the whole cube twice, y2: the back face comes to the front.', "y'": "Turn the whole cube the other way, y': the left face comes to the front.", x2: 'Turn the whole cube over, x2: yellow comes to the top.' },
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

/** The colours of a piece as they are named: the start colour first. In the colours of the guide. */
export const names = (piece, base = 'W') => { const at = c => (c === 'W' ? -1 : ORDER.indexOf(table(base).back[c])); return [...piece].sort((a, b) => at(a) - at(b)).map(c => NAMES[c]); };

/** Which squares have their colour in this step; the others are grey. A piece is named by its colours. */
const MATTERS = {
  cross: piece => piece.length === 2 && piece.includes('W'), corners: piece => piece.includes('W'), middle: piece => !piece.includes('Y'),
  up: (piece, colour) => !piece.includes('Y') || (piece.length === 2 && colour === 'Y'), sides: piece => !piece.includes('Y') || piece.length === 2,
};
export const matters = s => s.lesson ? s.grey : MATTERS[s.stage] && ((piece, colour) => { const { to } = table(s.base); return MATTERS[s.stage]([...piece].map(c => to[c]).join(''), to[colour]); });
/** The places that a step fills, one after the other. */
const GOAL = { cross: ['UF', 'UR', 'UB', 'UL'], corners: ['UFR', 'UBR', 'UBL', 'UFL'], middle: ['FR', 'BR', 'BL', 'FL'] };
const fits = (cube, at) => [...at].every(f => cube.see(at, f) === cube.see(f, f));
/** How many pieces of this step are right, or null if the step isn't one piece after the other. */
function count(cube, stage) {
  if (!GOAL[stage]) return null;
  const c = cube.copy(); if (c.see('U', 'U') !== (stage === 'middle' ? 'Y' : 'W')) c.turn('x2');
  return GOAL[stage].filter(at => fits(c, at)).length;
}
/** The turns of the whole cube that bring it to the hold of the start: white on top and blue in front; if the white layer is done already, yellow on top.
 *  base: the same with another start colour in the place of white. */
export function holding(cube, base = 'W') {
  const moves = [], c = guided(cube, base), bring = (list, face, colour) => { const m = list.find(m => c.copy().turn(m).see(face, face) === colour); if (m) { moves.push(m); c.turn(m); } }, Y = ['', 'y', 'y2', "y'"];
  bring(['', 'x2', 'x', "x'", 'z', "z'"], 'U', 'W'); bring(Y, 'F', 'B');
  if (count(c, 'cross') === 4 && count(c, 'corners') === 4) { moves.push('x2'); c.turn('x2'); bring(Y, 'F', 'B'); }
  return moves.join(' ');
}
export const held = (cube, base = 'W') => cube.copy().turn(holding(cube, base));

/** All steps from this cube to the end. Each: {stage, round, count, cube (before the turn), after, turn: [moves], title, acts, before, marks (the outlines at its start and its end), wait, ...}
 *  base: the start colour; left out: chosen here (colours.js), and then the cube is held for it. Every step has it: a new part of the same solve must get it.
 *  open: {stage, intro}: begin in this stage, with or without its first words (the reader changed the way). */
export function script(start, rules, way, { from = 'photos', open = null, base = open ? 'W' : startOf(start, way) } = {}) {
  const steps = [], cube = guided(open ? start : held(start, base), base), inReal = a => (typeof a === 'string' ? back(a, base) : a.say ? { ...a, say: back(a.say, base) } : a), slow = way === 'beginner', known = new Set(), told = new Set(), see = (a, f) => cube.see(a, f);
  let stage = open ? open.stage : 'start', round = 0, played = null, counted = [null, null];       // how many pieces are right, counted when a round begins
  const step = s => {
    const before = cube.copy(), turn = s.acts.filter(a => a.move).map(a => a.move);
    turn.forEach(m => cube.turn(m));
    if (s.over || counted[0] !== round) counted = [round, count(before, stage)];
    steps.push({ stage, round, base, count: counted[1], before: [], marks: [], wait: true, ...s, title: back(s.title, base), name: back(s.name, base), acts: s.acts.map(inReal), turn, cube: real(before, base), after: real(cube, base) });
  };
  const after = (marks, moves) => moves.reduce(carried, marks), orange = ats => ats.map(at => ({ at, colour: 'orange' }));
  const road = (at, to) => [...(to && to !== at ? [{ at: to, colour: 'cyan', ...(stage === 'cross' ? { rides: true } : ['corners', 'middle'].includes(stage) && { trip: true }) }] : []), { at, colour: 'orange' }];
  const turns = moves => moves.map(m => ({ move: m, say: SAY.move(m) })), whole = moves => moves.map(m => ({ move: m, say: SAY.turnTo[m], arrows: [['layer', m]] }));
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
  const way1 = (marks, moves) => { const l = marks.filter(m => m.colour === 'orange'), m = l.find(m => after([m], moves)[0].at === 'UL') || l[0]; return m && [['layer', moves[0], m.at, ...(moves.length > 1 ? [moves.length] : [])]]; };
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
    const front = NAMES[see('F', 'F')], up = NAMES[see('U', 'U')], over = cube.solved(), what = way === 'advanced' && !over ? [null, 'cross', 'layer'][grade(start, base)] : null;
    step({ title: { bank: 'The cube you chose', scramble: 'The scrambled cube' }[from] || 'Your cube', acts: over ? [SAY.cube[from], SAY.ready] : [SAY.cube[from], { rest: true }, ...(what ? [SAY.from[what]] : []), SAY.facing(up, front), ...why(SAY.plan), SAY.start], end: over });
    if (over) return steps;
  }
  const ready = open || way !== 'advanced' ? 0 : grade(start, base);      // the steps that the first words have spoken of already
  let signed = !!open;                                                // the signs on the last layer (signs.js) are explained once, where they first come
  for (const name of STEPS.slice(open ? STEPS.indexOf(open.stage) : ready)) {
    if (cube.solved()) break;
    stage = name; round++;
    const title = STAGES[name][1], ask = piece => next(name, rules, see, piece), now = { piece: null, last: null, side: null };
    let hit = ask(null);
    if (!(open && open.stage === name && !open.intro)) {
      // the white layer was done from the start: the cube is held with yellow on top
      const under = 'cross corners'.includes(name) && see('U', 'U') === 'Y', over = hit.over ? whole(hit.moves) : [], c = cube.copy(); over.forEach(a => c.turn(a.move));
      const n = count(c, name), done = under || next(name, rules, (a, f) => c.see(a, f)).do === 'done', facing = over.length ? [SAY.facing('yellow', NAMES[c.see('F', 'F')])] : [];
      if (done) { step({ title, acts: [SAY.step[name], ...over, SAY.already[name]], intro: true, wait: false }); continue; }
      step({ title, acts: [SAY.step[name], ...over, ...facing, ...why(SAY.goal[name]), ...(MATTERS[name] ? once(SAY.grey) : []), ...why(n && SAY.some(n, { cross: 'white edge', corners: 'white corner', middle: 'middle edge' }[name])), ...(name === 'twist' ? [SAY.noTurn(NAMES[see('F', 'F')]), SAY.broken] : []), ...(signed || !['up', 'sides', 'places', 'twist'].includes(name) ? [] : [{ say: SAY.signs, signs: true }])], intro: true }); if (['up', 'sides', 'places', 'twist'].includes(name)) signed = true;
      hit = ask(null);
    }
    for (let n = 0; hit.do !== 'done'; n++) {
      if (hit.do === 'none') { round++; step({ title: 'No answer', acts: [SAY.none6], end: true, none: true }); return steps; }
      if (n > 80) throw new Error('no end');
      played = hit.rule || null;
      (GOAL[name] ? pieces : { up, sides, places, twist }[name])(hit, now, name);
      now.last = hit.do === 'case' ? hit.rule.case : hit.do;
      hit = ask(now.piece);
    }
    if (slow && SAY.over[name]) round++, step({ title, acts: [SAY.over[name]], over: true, wait: false });
  }
  stage = 'twist'; round++;                                             // the closing words are a sub-step of their own (Boaz, issue 83)
  step({ title: 'Solved!', acts: [SAY.solved], end: true, done: true, wait: false });
  return steps;

  // ---- One answer of the engine -> steps for the reader

  /** Steps 1 to 3: one piece after the other. */
  function pieces(hit, now, name) {
    const what = Big(names(hit.piece, base).join('-')) + ' ' + kind(hit.piece), marks = road(hit.at, hit.to), rule = hit.rule && hit.rule.case, first = hit.piece !== now.piece;
    if (first) round++;
    // which piece, and the cube is turned so that its place is in front
    const side = name === 'middle' && !hit.stuck && now.side !== hit.piece;
    if (first || hit.do === 'hold' || side) {
      const hold = hit.do === 'hold' ? hit.moves : [], acts = [];
      if (first && hit.stuck) acts.push(SAY.stuck); else if (first && name === 'middle') acts.push(...once(SAY.look3));
      if (first) acts.push({ say: SAY.now(hit.piece, names(hit.piece, base)), marks, rest: true });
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
    if (rule === 'corner-out') return play(what, hit.rule.parts, [why(hit.at === hit.to ? SAY.topTurned : !(hit.out && now.last === 'hold') && SAY.topWrong, SAY.takeOut)], marks, null, [[['down', hit.at, cube.copy().turn(hit.rule.parts.flat().join(' ')).find(cube.piece(hit.at))]]]);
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
    const row = hit.rule.parts[0].join(' '), one = rules.filter(c => c.case === 'cross-up' && c.moves.length > 1).every(c => c.moves.join(' ') === row);       // one row for all three
    const does = ways(hit.rule.parts);
    play(name, hit.rule.parts, [why(!one || hit.shape === 'L' && !known.has('row ' + row) ? SAY.cross : (known.has('row ' + row) ? SAY.makes : SAY.makesFirst)[hit.shape])], [], null, does.map(d => d.arrows), does.map(d => d.marks));
  }

  /** For each part of a row that makes the cross: the edges of the top that go to another place (always the same three), and the way of the yellow of each: from the square where it is to the
   *  square where it ends. So the same row looks the same on a dot, an L and a line. A turn between two rows: where the yellow ones go. */
  function ways(parts) {
    const c = cube.copy(), TOP = ['UF', 'UR', 'UB', 'UL'], yellow = at => [...at].find(f => c.see(at, f) === 'Y');
    return parts.map(moves => {
      const was = TOP.map(at => [at, c.piece(at), yellow(at)]); c.turn(moves.join(' '));
      if (moves.length === 1) { const marks = orange(was.filter(w => w[2] === 'U').map(w => w[0])); return { marks, arrows: way1(marks, moves) }; }
      const gone = was.filter(([at, piece]) => c.piece(at) !== piece);
      return { marks: orange(gone.map(w => w[0])), arrows: gone.map(([at, piece, face]) => { const to = TOP.find(x => c.piece(x) === piece); return ['go', at, face, to, yellow(to)]; }) };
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
