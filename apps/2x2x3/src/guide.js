// Turns the solution (engine.js) into steps for the reader. Every step: what is said, what to turn, what to see. It is data: tests read it too.
// acts, in order: a sentence; {say, marks, rest}: these outlines fade in while it is said, rest: then time to look; {move, say}: first the
// sentence, then the turn. A pink outline goes with its piece when the cube turns, a cyan one is a place and stays; it goes with the turn that takes its place away and with the one that brings it back.
// Two ways. "beginner": with the reasons. "advanced": what to do. A row of moves is always on one page, after the words and the arrows that say what it will do (#259, #265).
import { LOW, MID, STEPS, TOP, next } from './engine.js';
import { square } from './cube.js';
import { carried } from './draw.js';
import { NAMES } from './legal.js';
import { fits, matched } from './signs.js';

/** The guide's steps as the reader counts them (the two layers of Step 2 are both step 2), and their place in the guide's page. */
export const STAGES = { white: [1, 'White on top', 'white'], first: [2, 'The corners in order', 'corners'], last: [2, 'The corners in order', 'corners'], middle: [3, 'The middle layer', 'middle'] };

/** The names of the layers, here and nowhere else (Boaz, issue 1): the role first, then the colour. Not "top" or "bottom": that changes when the cube is turned over. */
const FIRST = 'first layer, the white one', LAST = 'last layer, the yellow one';
// Every sentence is one of a limited number, so that each can be a sound file. Many are word for word those of the other apps: the same words are the same clip.
export const SAY = {
  cube: { photos: 'This is your cube.', hand: 'This is your cube.', bank: 'This is the cube you chose.', scramble: 'This is the scrambled cube.' },
  like: 'Hold it like the one on the screen.',
  from: `The ${FIRST}, is in order already. We start from it.`,             // only Advanced
  plan: 'We solve it in three steps.',
  start: 'Press Next to start.',
  ready: 'This cube is solved already.',
  // a step begins
  step: { white: 'Step 1: white on top.', first: `Step 2: the corners in order. We begin with the ${FIRST}.`, last: `Now the same for the ${LAST}.`, middle: 'Step 3: the middle layer.' },
  goal: { white: 'The goal: four whites on top.', first: 'The goal: on each side, the two top stickers have one colour.', last: 'The goal is the same: on each side, the two top stickers have one colour.', middle: 'The goal: the cube is solved.' },
  grey: "Grey squares don't matter yet.",
  over: { white: 'Four whites are on top.', first: `Four pairs: the ${FIRST}, is in order.`, last: 'Four pairs: all eight corners are in order.' },
  already: { white: 'Four whites are on top already.', first: `The ${FIRST}, is in order already.`, last: `The ${LAST}, is in order already.` },
  lock: 'The corners with the small lock are finished.', signs: 'Small signs: a tick means that the piece fits, a cross that it doesn\'t fit yet.',
  // turning the whole cube: said each time what it does
  turnTo: { y: 'Turn the whole cube, y: like U, so the right side comes to the front.', y2: 'Turn the whole cube twice, y2: the back side comes to the front.', "y'": "Turn the whole cube the other way, y': the left side comes to the front.", z2: 'Turn the whole cube over, z2: the bottom comes to the top.' },
  yellowUp: 'Turn the whole cube over, z2: yellow comes to the top.',
  moves: 'Now do the moves.', same: 'You know these moves.', move: m => `${m}.`,
  // step 1
  count: 'We count the whites on top.',
  few: { 0: 'No white is on top.', 1: 'Only one white is on top.' }, turnOver: 'Fewer than two: turn the whole cube over. Then three or four are on top.',
  two: { side: 'Two whites are on top, side by side, highlighted in pink.', across: 'Two whites are on top, across from each other, highlighted in pink.' }, three: 'Three whites are on top.',
  low: { side: 'At the bottom two whites are side by side too, highlighted in pink.', across: 'At the bottom the two whites, highlighted in pink, are across from each other.', across2: 'At the bottom the two whites, highlighted in pink, are across from each other too.', side2: 'At the bottom the two whites, highlighted in pink, are side by side.' },
  onLeft: 'These two must be on the left.', any: 'Hold the cube any way.',
  lowRight: 'Turn D until they are on the right.', lowBelow: 'Turn D until each white is right below a white.',
  yellowOne: 'The yellow one on top, highlighted in pink, must be at the front, on the right.',
  lowLeft: 'The white at the bottom, highlighted in pink, must come to the place highlighted in cyan, at the front, on the left. Turn D.',
  up: { 'side/side': 'The right side turns by half: all four whites come to the top.', 'side/across': 'The right side turns by half. Then three whites are on top.', 'across/side': 'The right side turns by half. Then three whites are on top.', 'across/across': 'The right side turns by half. Then two whites are side by side, on top and at the bottom.', three: 'These moves bring the last white to the top.' },
  // step 2
  pair: 'A pair: two top stickers beside each other on one side, in one colour.', here: 'Here is one, highlighted in pink.', notHere: 'These two, highlighted in pink, are not a pair.', all: 'Look at all four sides and count the pairs: there are four, one or none.',
  onePair: 'One side has a pair, highlighted in pink.', pairLeft: 'The pair must be on the left.',
  swapRight: 'The two corners on the right must change places. The moves do it.',
  noPair: 'No side has a pair.', noPairDo: 'Do the same moves as for one pair, from any side. Then there is one pair.',
  acrossDo: 'Two corners across from each other must change places. Do the moves from any side.',      // Advanced
  // step 3
  ready3: 'The corners are in order already.', match: 'Turn U until the side colours on top are those at the bottom.', right8: 'Now all eight corners are right.',
  fit: 'A middle piece fits when both its colours are those of the corners above and below it.',
  piece: (a, b) => `This middle piece, highlighted in pink, is ${a} and ${b}.`, corners: (a, b) => `The corners above and below it, highlighted in cyan: ${a} and ${b}.`,
  both: 'The same two colours: it fits.', half: 'Only one colour is the same. That is not enough: it doesn\'t fit.', flipped: 'The same two colours, but the other way round: it doesn\'t fit.', neither: 'Not the same colours: it doesn\'t fit.', others: 'We look at the other three like that too.',
  find: 'None fits. Turn the middle layer, E, until a piece fits.',
  noFit: 'No piece fits, in any position of the middle layer.', noFitDo: 'Do the moves from any side. Then we look again.',
  fitsSide: 'Two fit, side by side, highlighted in pink.', fitsAcross: 'Two fit, across from each other, highlighted in pink.', acrossHold: 'They must be at the back left and at the front right.',
  fitsOne: 'Only one fits, highlighted in pink.', oneHold: 'It must be at the back, on the left.',
  swapMid: 'The moves swap the two middle pieces on the right, and nothing else.', swapAcross: 'The moves swap the other two, and nothing else.', thenTwo: 'Then two fit.',
  circle: 'The moves take the other three one place further, in a circle.', midLeft: 'They must be on the left.', circleAgain: 'Not solved yet: the same moves once more.',      // Advanced
  broken: 'In the middle of it the cube looks broken. Go on: the corners come back at the end.',
  solved: 'The cube is solved. Well done!',
  none: 'The guide has no answer for this cube.',
};

const ORDER = 'WYBRGO', SIDES = ['F', 'R', 'B', 'L'];
/** The colours of a piece as they are named: white first. */
export const names = piece => [...piece].sort((a, b) => ORDER.indexOf(a) - ORDER.indexOf(b)).map(c => NAMES[c]);
/** Which squares have their colour in this step; the others are grey. A piece is named by its colours. */
export const matters = s => ({ white: (piece, colour) => 'WY'.includes(colour), first: (piece, colour) => piece.includes('W') || colour === 'Y', last: piece => piece.length === 3 }[s.stage] || false);
/** The turn of the whole cube that brings the white layer to the bottom, if it is in order ('': it is there); else null. */
export const down = cube => ['', 'z2'].find(m => { const c = cube.copy().turn(m); return LOW.every(at => c.see(at, 'D') === 'W') && SIDES.every(f => { const [a, b] = LOW.filter(at => at.includes(f)); return c.see(a, f) === c.see(b, f); }); }) ?? null;
/** The two top squares on side number k. */
const top2 = k => [TOP[(k + 3) % 4], TOP[k]].map(at => square(at, SIDES[k])), pairs = c => SIDES.filter((_, k) => new Set(top2(k).map(id => c.colours[id])).size === 1);
/** What is counted in a step ("2 of 4"): the whites on top, the pairs, the middle pieces that fit. */
const tally = (stage, c) => ({ white: () => TOP.filter(at => c.see(at, 'U') === 'W').length, first: () => pairs(c).length, last: () => pairs(c).length, middle: () => (matched(c) ? MID.filter(at => fits(c, at)).length : null) }[stage]?.() ?? null);

/** All steps from this cube to the end. Each: {stage, round, count, cube (before the turn), after, turn: [moves], title, acts, before, marks (the outlines at its start and its end), wait, ...}
 *  open: {stage, intro}: begin in this stage, with or without its first words (the reader changed the way). */
export function script(start, rules, way, { from = 'photos', open = null } = {}) {
  const steps = [], cube = start.copy(), slow = way === 'beginner', known = new Set(), told = new Set(), see = (a, f) => cube.see(a, f), layer = down(cube);
  let stage = open ? open.stage : 'start', round = 0, played = null, counted = [null, null];      // counted: it is shown as it was when a round began
  const step = s => {
    const before = cube.copy(), turn = s.acts.filter(a => a.move).map(a => a.move);
    turn.forEach(m => cube.turn(m));
    if (s.over || counted[0] !== round) counted = [round, s.intro ? null : tally(stage, before)];
    steps.push({ stage, round, count: counted[1], before: [], marks: [], wait: true, ...s, turn, cube: before, after: cube.copy() });
  };
  const after = (marks, moves) => moves.reduce(carried, marks), pink = ids => (ids.length ? [{ ids, colour: 'orange' }] : []), pieces = ats => ats.map(at => ({ at, colour: 'orange' }));
  const turns = moves => moves.map(m => ({ move: m, say: SAY.move(m) })), whole = (moves, say = m => SAY.turnTo[m]) => moves.map(m => ({ move: m, say: say(m), arrows: [['layer', m]] }));
  /** Only the beginner hears these; only the first time. */
  const why = (...l) => (slow ? l.flat().filter(Boolean) : []), once = (...l) => (known.has(l[0]) ? [] : (known.add(l[0]), why(l)));

  /** The words and the turns, with the arrows at the last of the words, or at the first turn. */
  function showing(words, turns, arrows) {
    if (arrows && words.length) words = [...words.slice(0, -1), { ...(t => (t.say ? t : { say: t }))(words[words.length - 1]), arrows }]; else if (arrows) Object.assign(turns[0], { arrows });
    return [...words, ...turns];
  }
  /** A case: its words, its moves. arrows: what it does (the kinds in arrows.js), shown with the last of its words; gone when the first turn starts. The first time the Beginner hears "Now do the moves" and has a moment before them. */
  function play(name, moves, words, marks, arrows, tail = null) {
    const row = moves.join(' '), fresh = slow && moves.length > 1 && !known.has('row ' + row), again = slow && moves.length > 1 && !fresh && !told.has(row); known.add('row ' + row); if (again) told.add(row);
    step({ big: true, name, sum: '', sequence: moves, rule: played, title: row, acts: [...showing(words, turns(moves), arrows).slice(0, words.length), ...(again ? [SAY.same] : fresh ? [SAY.moves, { rest: true }] : []), ...turns(moves).map((t, i) => (i || words.length ? t : { ...t, arrows })), ...why(tail)], together: true, before: first(words), marks: after(marks, moves), wait: true });
  }
  /** The outlines that stand from the first word on. */
  const first = words => (words[0] && words[0].marks) || [];
  /** A turn that brings something to where it must be; a round arrow shows the way. */
  const set = (name, words, moves, marks, from) => step({ title: moves.join(' '), name, big: true, sequence: moves, together: true, acts: showing(words, turns(moves), [['layer', moves[0], from]]), before: first(words), marks: after(marks, moves), wait: slow });
  /** The whole cube is held in another way for what comes. */
  const held = (title, words, moves, marks) => step({ title, acts: [...words, ...whole(moves)], before: first(words), marks: after(marks, moves), wait: slow });

  if (!open) {
    const over = cube.solved(), title = { bank: 'The cube you chose', scramble: 'The scrambled cube' }[from] || 'Your cube';
    step({ title, acts: over ? [SAY.cube[from], SAY.ready] : [SAY.cube[from], { rest: true }, ...(from === 'bank' ? [] : [SAY.like]), ...(slow ? [SAY.plan] : layer !== null ? [SAY.from] : []), SAY.start], end: over });
    if (over) return steps;
  }
  for (const name of STEPS.slice(open ? STEPS.indexOf(open.stage) : !slow && layer !== null ? STEPS.indexOf('last') : 0)) {      // (Advanced: the first words have spoken of the layer that is in order)
    if (cube.solved()) break;
    stage = name; round++;
    const title = STAGES[name][1], mid = open && open.stage === name && !open.intro, now = { kind: null, last: null };
    if (!mid) {
      const over = name === 'last' && see('UFR', 'U') === 'W' ? ['z2'] : [], c = cube.copy().turn(over.join(' ')), done = next(name, rules, (a, f) => c.see(a, f), way).do === 'done';
      step({ title, acts: [SAY.step[name], ...whole(over, () => SAY.yellowUp), ...(done ? [SAY.already[name]] : [...why(SAY.goal[name]), ...(name === 'white' ? once(SAY.grey) : name === 'middle' ? why(SAY.ready3) : []), ...(name === 'last' ? [{ say: SAY.lock, signs: true }] : name === 'middle' ? [{ say: SAY.signs, signs: true }] : [])])], intro: true, already: done, wait: !done && slow });
      if (done) continue;
    }
    for (let n = 0; ; n++) {
      if (n > 40) throw new Error('no end');
      const hit = next(name, rules, see, way);
      if (hit.do === 'none') { round++; step({ title: 'No answer', acts: [SAY.none], end: true, none: true }); return steps; }
      if (hit.do === 'done') break;
      played = hit.rule || null; ({ white, first: corners, last: corners, middle })[name](hit, now); now.last = hit.do === 'case' ? 'case' : hit.do;
    }
    if (slow && SAY.over[name]) round++, step({ title, acts: [SAY.over[name]], over: true, wait: false });
  }
  stage = 'middle'; round++;                                            // the closing words are a sub-step of their own (Boaz, issue 83)
  step({ title: 'Solved!', acts: [SAY.solved], end: true, done: true, wait: false });
  return steps;

  // ---- One answer of the engine -> a step for the reader
  /** Is this another thing than on the page before: another case, or something was turned by a case? Then a round begins, with what one sees. */
  function anew(now, kind) { const is = now.kind !== kind || now.last === 'case'; now.kind = kind; if (is) round++; return is; }

  /** Step 1: count the whites on top, then look at those at the bottom. */
  function white(hit, now) {
    const name = 'Count the whites', { kind, tops, lows, moves } = hit, is = anew(now, kind), up = pink(tops.map(k => square(TOP[k], 'U'))), low = pink(lows.map(k => square(LOW[k], 'D'))), begin = is ? once(SAY.count) : [];
    if (kind === 'over') return step({ title: name, rule: played, acts: [...begin, SAY.few[tops.length], ...why(SAY.turnOver), ...whole(moves)], wait: slow });
    if (kind === 'three') {
      const seen = is ? [...begin, SAY.three] : [], open = pink(TOP.filter((_, k) => !tops.includes(k)).map(at => square(at, 'U'))), place = [...low, { ids: [square('DFL', 'D')], colour: 'cyan' }];
      if (hit.do === 'hold') return held(name, [...seen, { say: SAY.yellowOne, marks: open, rest: true }], moves, open);
      if (hit.do === 'set') return set(name, [...seen, { say: SAY.lowLeft, marks: place }], moves, place, LOW[lows[0]]);
      return play(name, moves, [...seen, { say: SAY.up.three, marks: low }], low, [['half', 'R2']]);
    }
    const [a, b] = kind.split('/'), seen = is ? [...begin, { say: SAY.two[a], marks: up, rest: true }, ...(a === 'across' ? why(SAY.any) : [])] : [];
    if (hit.do === 'hold') return held(name, [...seen, SAY.onLeft], moves, up);
    const below = now.low === round ? [] : [{ say: SAY.low[a === b ? (a === 'side' ? 'side' : 'across2') : b === 'side' ? 'side2' : 'across'], marks: low, rest: true }]; now.low = round;
    if (hit.do === 'set') return set(name, [...seen, ...below, b === 'side' ? SAY.lowRight : SAY.lowBelow], moves, low, LOW[lows[0]]);
    play(name, moves, [...seen, ...below, { say: SAY.up[kind], marks: low }], low, [['half', 'R2']]);
  }

  /** Step 2, each of its two layers: count the pairs. */
  function corners(hit, now) {
    const name = 'Count the pairs', is = anew(now, hit.pairs.length), pair = pink(hit.pairs.flatMap(f => top2(SIDES.indexOf(f))));
    if (is && slow && !known.has(SAY.pair)) {                             // the first time: what a pair is, shown on the front or the right
      known.add(SAY.pair); const k = Math.max(0, SIDES.indexOf(hit.pairs[0])), its = pink(top2(k));
      step({ title: 'What is a pair?', acts: [SAY.pair, { say: hit.pairs.length ? SAY.here : SAY.notHere, marks: its, rest: true }, SAY.all], marks: its }); round++;
    }
    if (!hit.pairs.length) return way === 'advanced' ? play(name, hit.moves, [SAY.noPair, SAY.acrossDo], [], [['swap', 'UFL', 'UBR']]) : play(name, hit.moves, [SAY.noPair, SAY.noPairDo], [], [['swap', 'UFR', 'UBR']]);
    const seen = is ? [{ say: SAY.onePair, marks: pair, rest: true }] : [];
    if (hit.do === 'hold') return held(name, [...seen, SAY.pairLeft], hit.moves, pair);
    play(name, hit.moves, [...seen, { say: SAY.swapRight, marks: pair }], pair, [['swap', 'UFR', 'UBR']]);
  }

  /** Step 3: the last layer above the first one; then the middle pieces that fit. */
  function middle(hit, now) {
    const name = 'Which pieces fit?';
    if (hit.match) { round++; return step({ title: hit.moves[0], name: 'The layers match', big: true, sequence: hit.moves, together: true, acts: [...showing([SAY.match], turns(hit.moves), [['layer', hit.moves[0], 'UFR']]), ...why(SAY.right8)], wait: true }); }
    const marks = pieces(hit.fits.map(k => MID[k])), n = hit.fits.length, is = anew(now, hit.find ? 'find' : n);
    if (is && slow && !known.has(SAY.fit)) {                              // the first time: how one sees it, at the front right
      known.add(SAY.fit); const its = [{ at: 'FR', colour: 'orange' }], both = [...its, { ids: ['UFR', 'DFR'].flatMap(at => [square(at, 'F'), square(at, 'R')]), colour: 'cyan' }], [a, b] = ['F', 'R'].map(f => see('FR', f)), [c, d] = ['F', 'R'].map(f => see('DFR', f)), same = [a, b].filter(x => [c, d].includes(x)).length;
      step({ title: 'Does it fit?', acts: [SAY.fit, { say: SAY.piece(...names(a + b)), marks: its }, { say: SAY.corners(...names(c + d)), marks: both, rest: true }, fits(cube, 'FR') ? SAY.both : same === 2 ? SAY.flipped : same ? SAY.half : SAY.neither, SAY.others], marks: both }); round++;
    }
    if (hit.find) return set(name, [SAY.find], hit.moves, [], 'FR');
    const swap = [['swap', 'FR', 'BR']];
    if (!n) return play(name, hit.moves, [SAY.noFit, SAY.noFitDo, ...once(SAY.broken)], [], swap);
    const seen = is ? [{ say: n === 1 ? SAY.fitsOne : hit.across ? SAY.fitsAcross : SAY.fitsSide, marks, rest: true }] : [];
    if (hit.do === 'hold') return held(name, [...seen, n === 1 ? SAY.oneHold : hit.across ? SAY.acrossHold : SAY.midLeft], hit.moves, marks);
    const say = (t, more = []) => [...seen, { say: t, marks }, ...more, ...once(SAY.broken)];
    if (n === 1 && way === 'advanced') { const again = now.circle; now.circle = true; return play(name, hit.moves, say(again ? SAY.circleAgain : SAY.circle), marks, [['round', 'FL', 'FR', 'BR']]); }
    if (n === 1) return play(name, hit.moves, say(SAY.swapMid, why(SAY.thenTwo)), marks, swap);
    play(name, hit.moves, say(hit.across ? SAY.swapAcross : SAY.swapMid), marks, hit.across ? [['swap', 'FL', 'BR']] : swap);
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
