// Turns the solution (engine.js) into steps for the reader. Every step: what is said, what to turn, what to see. It is data: tests read it too.
// acts, in order: a sentence; {say, marks, rest}: these outlines fade in while it is said, rest: then time to look; {move, say}: first the
// sentence, then the turn. A pink outline goes with its piece when the cube turns, a cyan one is a place and stays; it goes with the turn that takes its place away and with the one that brings it back.
// Two ways. "beginner": with the reasons. "advanced": what to do. A row of moves is always on one page, after the words and the arrows that say what it will do (#259, #265).
import { STEPS, next } from './engine.js';
import { PLACES, square } from './cube.js';
import { carried } from './draw.js';
import { NAMES } from './legal.js';

const Big = t => t[0].toUpperCase() + t.slice(1), list = l => (l.length > 2 ? `${l.slice(0, -1).join(', ')} and ${l[l.length - 1]}` : l.join(' and '));
/** The guide's steps as the reader counts them (the first corner and the next ones are both step 1), and their place in the guide's page. */
export const STAGES = { first: [1, 'First layer', 'white'], next: [1, 'First layer', 'white'], places: [2, 'Corners to their places', 'places'], twist: [3, 'Turn the corners', 'orient'] };

/** The names of the layers, here and nowhere else (Boaz, issue 1): the role first, then the colour. Not "top" or "bottom": that changes when the cube is turned over. */
const FIRST = 'first layer, the white one,', LAST = 'last layer, the yellow one';
// Every sentence is one of a limited number, so that each can be a sound file (build/voice_list.mjs lists them all). Many are word for word those of the 3x3 app: the same words are the same clip.
export const SAY = {
  cube: { photos: 'This is your cube.', hand: 'This is your cube.', bank: 'This is the cube you chose.', scramble: 'This is the scrambled cube.' },
  like: 'Hold it like the one on the screen.',
  from: `The ${FIRST} is done already. We start from it.`,             // only Advanced
  plan: 'We solve it in three steps.',
  start: 'Press Next to start.',
  ready: 'This cube is solved already.',
  // a step begins
  step: { first: `Step 1: the ${FIRST.slice(0, -1)}.`, places: `Now the ${LAST}. Step 2: the yellow corners go to their places.`, twist: 'Step 3: turn the yellow corners.' },
  goal: { first: `The goal: the whole ${FIRST} with one colour in the top row of each face.`, places: 'The goal: every yellow corner in its place. It may still be turned the wrong way.', twist: 'The goal: the cube is solved.' },
  grey: "Grey pieces don't matter yet.",
  over: { next: `The ${FIRST} is done.`, places: 'All four corners are in their places.' },
  already: { first: `The ${FIRST} is done already.`, places: 'The corners are in their places already.', twist: 'The corners are right already.' },
  // turning the whole cube: said each time what it does
  turnTo: { y: 'Turn the whole cube, y: like U, so the right face comes to the front.', y2: 'Turn the whole cube twice, y2: the back face comes to the front.', "y'": "Turn the whole cube the other way, y': the left face comes to the front.",
    x: 'Turn the whole cube, x: like R, so the front face comes to the top.', "x'": "Turn the whole cube the other way, x': the back face comes to the top.", x2: 'Turn the whole cube over, x2: the bottom face comes to the top.',
    z: 'Turn the whole cube, z: like F, so the left face comes to the top.', "z'": "Turn the whole cube the other way, z': the right face comes to the top." },
  yellowUp: 'Turn the whole cube over, x2: yellow comes to the top.',
  // step 1a: the first corner
  any: 'Any corner with white can be the first one.',
  take: { 1: 'We take this one, highlighted in pink.', 2: 'We start with these two, highlighted in pink, because they fit already.', 3: 'We start with these three, highlighted in pink, because they fit already.' },
  here: 'White on top, and the corner at the front, on the left. It is done, without a turn.',
  hereRow: 'White on top, and the first of them at the front, on the left.',
  fit: 'The two in front fit: they have the same colour there.',
  // step 1b: the next corner
  which: colour => `The corner that is done has ${colour} in front. The next one is the other corner with white and ${colour}.`,
  now: (piece, names) => `Now the ${list(names)} corner, highlighted in pink.`,
  place: 'Its place, highlighted in cyan, is at the top, in front, on the right.',
  fits: 'It is there already: white on top, and the two front stickers match.',
  pass: 'It goes to the left, and the next one comes beside it.',
  good: 'Good, it is in its place.',
  moves: 'Now do the moves.', signs: 'Small signs: a tick is right, a cross is not right yet, a lock is finished.',
  same: 'You know these moves.',
  move: m => `${m}.`,
  topWrong: 'It is on top, but not in its place.',
  topTurned: 'It is in its place, but turned the wrong way.',
  mustRight: 'It must be at the front, on the right.',
  takeOut: 'First we take it down to the bottom.',
  back: 'Now a corner that is done must be at the front, on the left, with the open place beside it.',
  atBottom: 'It is at the bottom.',
  under: 'Turn D until it is right below its place.',
  white: { D: 'White faces down.', F: 'White faces the front.', R: 'White faces the right.' },
  roll: 'These moves turn it, so that white doesn\'t face down.',
  // step 2
  compare: 'Is a corner in its place? Compare it with the corner right below it.',
  above: (a, b) => `The one on top, without yellow: ${a} and ${b}.`,
  below: (a, b) => `The one below it, without white: ${a} and ${b}.`,
  sameTwo: 'The same two colours: it is in its place.',
  notSame: 'Not the same two colours: it is not in its place.',
  others4: 'We look at the others like that too.',
  count: { 0: 'No corner is in its place: turn on.', beside: 'The two corners highlighted in pink are in their places, side by side, and the other two are swapped.', across: 'The two corners highlighted in pink are in their places, across from each other, and the other two are swapped.' },
  turnOn: 'One corner is in its place. We need two side by side, so turn on.',      // Advanced
  none1: 'No corner is in its place.', untilOne: 'Turn the top until a corner is in its place.',      // the beginner's way: one corner first (#197)
  one: 'We need only one corner in its place.',      // then `take`
  stays: 'It must be at the front, on the right. There it stays.',
  noTurnYet: "From now on, until Step 3, don't turn the whole cube.",
  others: 'Now count the other three.', othersAgain: 'Count the other three again.',
  rest: { 0: 'None of them is in its place.', 1: 'Only the one highlighted in pink is in its place, and the other two are swapped.' },
  round: 'The moves take the other three corners one place further.',
  parity: 'This is called parity.', parityWhy: 'A 3x3 never shows it alone: there, edges are swapped too.',      // (#187)
  atLeft: "It doesn't matter which corner is in its place: the moves swap the two on the left.",
  hold: 'Hold them at the back. The two swapped ones are in front.',      // Advanced
  noNew: 'Parity needs no new sequence.', twice: "Do the three-corner cycle, then U2, then the same cycle again, and U' at the end.", alsoNext: 'You use the same cycle next, when none of the three is in its place.', nothingNew: 'And if you know our 3x3 guide, you know it already. So there is nothing new to memorize.',      // why it is easy (Boaz, 2026-12-28, #197)
  between: 'Now the top.', lastTop: 'And the top once more.',
  swap: 'The moves swap the two in front, and nothing else.', swapAcross: 'We do the moves once, from any side, and then count again.',
  roundAgain: 'They are not in their places yet. The same moves once more.',
  // step 3
  noTurn: "From now on, don't turn the whole cube. The same face stays in front until the end.",
  broken: `While we do this, the ${FIRST} looks broken. Keep going: it comes back at the end.`,
  find: "Turn U' until a corner without yellow on top is at the front, on the right.",
  following: "Yellow is on top now. Turn U' to bring the next corner.",
  times: { 2: 'Yellow is on the right. Do the four moves two times.', 4: 'Yellow is in front. Do the four moves four times.' },
  sides: 'Every corner shows yellow on top. Turn U until the sides match.',
  solved: 'The cube is solved. Well done!',
  none: 'The guide has no answer for this cube.',
};

const ORDER = 'WYBRGO';
/** The colours of a piece as they are named: white first. */
export const names = piece => [...piece].sort((a, b) => ORDER.indexOf(a) - ORDER.indexOf(b)).map(c => NAMES[c]);
/** Which squares have their colour in this step; the others are grey. A piece is named by its colours. */
export const matters = s => ['first', 'next'].includes(s.stage) && (piece => piece.includes('W'));
/** The turn of the whole cube that brings the white layer to the bottom, if it is done, however the cube is held ('': it is there); else null. */
export function down(cube) {
  const done = c => PLACES.filter(at => at[0] === 'D').every(at => c.see(at, 'D') === 'W') && [...'FRBL'].every(f => { const [a, b] = PLACES.filter(at => at[0] === 'D' && at.includes(f)); return c.see(a, f) === c.see(b, f); });
  return ['', 'x2', 'x', "x'", 'z', "z'"].find(m => done(cube.copy().turn(m))) ?? null;
}
/** The corners that are done stand in a row: at the top front left, and before it. */
const ROW = ['UFL', 'UBL', 'UBR'];

/** All steps from this cube to the end. Each: {stage, round, count, cube (before the turn), after, turn: [moves], title, acts, before, marks (the outlines at its start and its end), wait, ...}
 *  open: {stage, intro, done}: begin in this stage, with or without its first words, with so many corners done (the reader changed the way). */
export function script(start, rules, way, { from = 'photos', open = null } = {}) {
  const steps = [], cube = start.copy(), slow = way === 'beginner', known = new Set(), told = new Set(), see = (a, f) => cube.see(a, f), layer = down(cube);
  let stage = open ? open.stage : 'start', round = 0, played = null, count = null, counted = [null, null], safe = null, signed = !!open;       // count: how many corners of step 1 are done; it is shown as it was when a round began
  const step = s => {
    const before = cube.copy(), turn = s.acts.filter(a => a.move).map(a => a.move);
    turn.forEach(m => cube.turn(m));
    if (s.over || counted[0] !== round) counted = [round, stage === 'twist' ? ['UFL', 'UFR', 'UBR', 'UBL'].filter(at => before.see(at, 'U') === 'Y').length : count];      // (Step 3: those with yellow on top, #286)
    const lock = safe; if (s.stays) safe = s.stays;                       // the corner that stays in Step 2: its lock (signs.js)
    steps.push({ stage, round, count: counted[1], before: [], marks: [], wait: true, ...s, turn, cube: before, after: cube.copy(), safe: lock, safeThen: safe });
  };
  const after = (marks, moves) => moves.reduce(carried, marks), orange = ats => ats.map(at => ({ at, colour: 'orange' }));
  const road = (at, to) => [...(to && to !== at ? [{ at: to, colour: 'cyan', trip: true }] : []), { at, colour: 'orange' }];
  const turns = moves => moves.map(m => ({ move: m, say: SAY.move(m) })), whole = (moves, say = m => SAY.turnTo[m]) => moves.map(m => ({ move: m, say: say(m), arrows: [['layer', m]] }));
  /** Only the beginner hears these; only the first time. */
  const why = (...l) => (slow ? l.flat().filter(Boolean) : []), once = t => { if (known.has(t)) return []; known.add(t); return why(t); };

  /** The words and the turns, with the arrows at the last of the words, or at the first turn. */
  function showing(words, turns, arrows) {
    if (arrows && words.length) words = [...words.slice(0, -1), { ...(t => (t.say ? t : { say: t }))(words[words.length - 1]), arrows }]; else if (arrows) Object.assign(turns[0], { arrows });
    return [...words, ...turns];
  }
  /** A case: words[k] before its part number k. arrows[k]: what this part does (the kinds in arrows.js), shown with the last of its words, or with the name of its first turn if there
   *  are none; gone when that turn starts. The first time the Beginner hears "Now do the moves" and has a moment before them. */
  function play(name, parts, words, marks, tail = null, arrows = []) {
    parts.forEach((moves, k) => {
      const row = moves.join(' '), last = k === parts.length - 1, sum = parts.length > 1 ? `${k + 1} of ${parts.length}` : '', say = (words[k] || []).filter(Boolean);
      const lead = say.map((t, i) => (i || k ? t : { say: t, marks })), done = why(last && tail), base = { big: true, name, sum, sequence: moves, rule: played, part: k, last }, row1 = turns(moves), said = showing(lead, row1, arrows[k]).slice(0, lead.length);
      const fresh = slow && moves.length > 1 && !known.has('row ' + row), again = slow && moves.length > 1 && !fresh && !k && !told.has(row);
      known.add('row ' + row); if (again) told.add(row);
      step({ ...base, title: row, acts: [...said, ...(again ? [SAY.same] : fresh ? [SAY.moves, { rest: true }] : []), ...row1, ...done], together: true, before: marks, marks: after(marks, moves), wait: slow || last }); marks = after(marks, moves);
    });
  }
  /** A row that has the moves of the case "places" in it twice, in its parts: these moves, the turn between, these moves, and what comes after. */
  function pieces(moves) {
    const row = rules.find(r => r.case === 'places').moves, out = [], fits = k => row.every((m, i) => moves[k + i] === m);
    for (let k = 0; k < moves.length;) { const n = fits(k) ? row.length : 1; out.push(moves.slice(k, k + n)); k += n; }
    return out;
  }
  /** The round arrow for turns that only bring something to where it must be: from the orange piece to where it goes. */
  const way1 = (marks, moves, from = 'UFR') => [['layer', moves[0], marks.find(m => m.colour === 'orange')?.at || from, ...(moves.length > 1 ? [moves.length] : [])]];
  /** A turn that brings something to where it must be; a round arrow shows the way. */
  const set = (name, words, moves, marks) => step({ title: moves.join(' '), name, big: true, sequence: moves, together: true, acts: showing(words, turns(moves), way1(marks, moves)), before: marks, marks: after(marks, moves), wait: slow });

  if (!open) {
    const over = cube.solved(), title = { bank: 'The cube you chose', scramble: 'The scrambled cube' }[from] || 'Your cube';
    step({ title, acts: over ? [SAY.cube[from], SAY.ready] : [SAY.cube[from], { rest: true }, ...(from === 'bank' ? [] : [SAY.like]), ...(slow ? [SAY.plan] : layer !== null ? [SAY.from] : []), SAY.start], end: over });
    if (over) return steps;
  }
  for (const name of STEPS.slice(open ? STEPS.indexOf(open.stage) : !slow && layer !== null ? STEPS.indexOf('places') : 0)) {      // (Advanced: the first words have spoken of the layer that is done)
    if (cube.solved()) break;
    if (name === 'next' && count === 4) continue;
    stage = name; round++; safe = null;
    const title = STAGES[name][1], mid = open && open.stage === name && !open.intro, now = { piece: null, last: null };
    let mine = name === 'next' ? { done: ROW.slice(0, mid ? open.done : 1).map(at => cube.piece(at)) } : null;
    if (name === 'next') count = mine.done.length;
    if (!mid && name !== 'next') {
      if (name === 'first') {
        count = layer !== null ? 4 : 0;
        if (layer !== null) { step({ title, acts: [SAY.step.first, SAY.already.first], intro: true, wait: false }); continue; }
        step({ title, acts: [SAY.step.first, ...why(SAY.goal.first), ...once(SAY.grey)], intro: true });
      } else {
        count = null;
        const over = name === 'places' ? whole([down(cube)].filter(Boolean), m => (m === 'x2' ? SAY.yellowUp : SAY.turnTo[m])) : [], c = cube.copy().turn(over.map(a => a.move).join(' ')), done = next(name, rules, (a, f) => c.see(a, f)).do === 'done';
        step({ title, acts: [SAY.step[name], ...over, ...(done ? [SAY.already[name]] : [...why(SAY.goal[name]), ...(name === 'twist' ? [SAY.noTurn, SAY.broken] : []), ...(signed ? [] : [{ say: SAY.signs, signs: true }])])], intro: true, wait: !done }); if (!done) signed = true;      // what the signs mean: once, where they first come
        if (done) continue;
      }
    } else if (mid && name !== 'next') count = name === 'first' ? 0 : null;
    for (let n = 0; ; n++) {
      if (n > 80) throw new Error('no end');
      const hit = next(name, rules, see, mine, way);
      if (hit.do === 'none') { round++; step({ title: 'No answer', acts: [SAY.none], end: true, none: true }); return steps; }
      played = hit.rule || null; mine = hit.mine || null;
      const over = { first, next: beside, places, twist }[name](hit, now);
      now.last = hit.do === 'case' ? hit.rule.case : hit.do;
      if (over || hit.do === 'done') break;
    }
    if (slow && SAY.over[name]) round++, step({ title, acts: [SAY.over[name]], over: true, wait: false });
  }
  stage = 'twist'; round++;                                             // the closing words are a sub-step of their own (Boaz, issue 83)
  step({ title: 'Solved!', acts: [SAY.solved], end: true, done: true, wait: false });
  return steps;

  // ---- One answer of the engine -> steps for the reader. true: this part of the way is over

  /** Step 1a: which corner is the first, and why this one; it needs no turn, the cube is only held for it. */
  function first(hit) {
    const moves = hit.do === 'hold' ? hit.moves : [], held = cube.copy().turn(moves.join(' ')), row = ['UFL', 'UFR', 'UBR'].slice(0, hit.row).map(at => cube.find(held.piece(at))), marks = orange(row); round++;
    step({ title: 'The first corner', acts: [...why(SAY.any), { say: SAY.take[hit.row], marks, rest: true }, ...whole(moves), hit.row > 1 ? SAY.hereRow : SAY.here, ...why(hit.row > 1 && SAY.fit)], marks: after(marks, moves), wait: slow });
    count = 1; return true;
  }

  /** Step 1b: the corner beside the one that is done. */
  function beside(hit, now) {
    const what = Big(names(hit.piece).join('-')) + ' corner', marks = road(hit.at, hit.to), rule = hit.rule && hit.rule.case, first = hit.piece !== now.piece, home = hit.mine.done.includes(hit.piece), hold = hit.do === 'hold' ? hit.moves : [];
    const which = () => { round++; now.piece = hit.piece; now.last = null; return [...why(SAY.which(NAMES[see('UFL', 'F')])), { say: SAY.now(hit.piece, names(hit.piece)), marks, rest: true }]; };
    const where = () => { if (!now.place) return []; now.place = false; const say = slow || !known.has(SAY.place); known.add(SAY.place); return say ? [SAY.place] : []; };      // once for each corner, when its place is at the front right
    if (home) {                                                          // it is in its place: the next one comes, or the layer is done
      const go = hold.length ? [...why(SAY.pass), ...whole(hold)] : [];
      if (first) step({ title: what, acts: [...which(), SAY.fits, ...go], marks: after(marks, hold), wait: slow }); else if (go.length) step({ title: what, acts: go, before: marks, marks: after(marks, hold), wait: false });
      count = hit.mine.done.length; return !hold.length;
    }
    if (first || hold.length) {
      const acts = first ? which() : [];
      if (first) now.place = hit.at !== hit.to;
      if (hit.out) acts.push(...why(SAY.topWrong, SAY.mustRight)); if (hit.back) acts.push(...why(SAY.back));
      acts.push(...whole(hold));
      if (!hit.out) acts.push(...where());
      step({ title: what, acts, before: first ? [] : marks, marks: after(marks, hold), wait: slow });
      if (hold.length) return;
    }
    if (hit.do === 'set') return set(what, [...where(), ...why(!now.last && SAY.atBottom, SAY.under)], hit.moves, marks);
    const white = hit.rule.shows && hit.rule.shows.split(' ')[1];
    if (rule === 'corner-out') return now.place = true, play(what, hit.rule.parts, [why(hit.at === hit.to ? SAY.topTurned : now.last !== 'hold' && SAY.topWrong, SAY.takeOut)], marks, null, [[['down', hit.at, cube.copy().turn(hit.rule.moves.join(' ')).find(cube.piece(hit.at))]]]);
    return play(what, hit.rule.parts, [[...where(), ...why(!now.last && SAY.atBottom, SAY.white[white], white === 'D' && SAY.roll)]], marks, white === 'D' ? null : SAY.good, [[white === 'D' ? ['tip'] : ['rise', white]]]);
  }

  /** Two swapped corners have a name; said once for a cube. */
  function parity() { if (known.has(SAY.parity)) return []; known.add(SAY.parity); return [SAY.parity, ...why(SAY.parityWhy)]; }
  /** Step 2: count the corners in their places; what one sees says what to do. */
  function places(hit, now) {
    const name = 'Corners to their places', hold = hit.do === 'hold' ? hit.moves : [];
    if (hit.do === 'done') return;
    if (!now.last) {                                                     // the counting begins: first how one sees it
      round++;
      if (slow && !known.has(SAY.compare)) {
        known.add(SAY.compare);
        const both = (at, not) => [...at].filter(f => see(at, f) !== not), up = both('UFR', 'Y'), low = both('DFR', 'W'), said = (at, l) => names(l.map(f => see(at, f)).join('')), a = { ids: up.map(f => square('UFR', f)), colour: 'orange' }, b = { ids: low.map(f => square('DFR', f)), colour: 'cyan' };
        step({ title: 'In its place?', acts: [SAY.compare, { say: SAY.above(...said('UFR', up)), marks: [a] }, { say: SAY.below(...said('DFR', low)), marks: [a, b], rest: true }, hit.right.includes('UFR') ? SAY.sameTwo : SAY.notSame, SAY.others4], marks: [a, b] });
      }
    }
    return (slow ? oneFirst : swapTwo)(hit, now, name, hold);
  }
  /** A turn of the top, and what one sees before it. */
  function turnOn(name, hit, seen) { step({ title: hit.moves[0], name, big: true, sequence: hit.moves, together: true, acts: showing(seen, turns(hit.moves), [['layer', hit.moves[0], hit.from || 'UFR']]), marks: [], wait: slow }); }
  /** Beginner (Boaz, 2026-12-27, #197): one corner in its place, held at the front right; then the other three are counted: none: they go round; only one: parity, and count again. */
  function oneFirst(hit, now, name, hold) {
    if (hit.do === 'set') return turnOn(name, hit, [SAY.none1, SAY.untilOne]);
    if (!now.one) {
      const marks = orange([hit.one]); now.one = true;
      step({ title: name, acts: [SAY.one, { say: SAY.take[1], marks, rest: true }, SAY.stays, ...whole(hold), SAY.noTurnYet], marks: after(marks, hold), stays: cube.piece(hit.one) });
      if (hold.length) return;
    }
    if (now.last === 'places') return void play(name, hit.rule.parts, [[SAY.roundAgain]], orange(['UFL', 'UBR', 'UBL']), null, [[['round', 'UFL', 'UBR', 'UBL']]]);
    const others = hit.right.filter(at => at !== 'UFR'), marks = orange(others); round++;
    step({ title: name, acts: [now.last === 'places-parity' ? SAY.othersAgain : SAY.others, { say: SAY.rest[others.length], marks, rest: true }, ...(others.length ? parity() : [])], marks });
    if (!others.length) return void play(name, hit.rule.parts, [[SAY.round]], orange(['UFL', 'UBR', 'UBL']), null, [[['round', 'UFL', 'UBR', 'UBL']]]);
    const parts = pieces(hit.rule.moves);                                 // the same moves twice, the top between them: a row for each
    play(name, parts, parts.map((_, k) => (k === 0 ? [SAY.atLeft, SAY.noNew, SAY.twice, SAY.alsoNext, SAY.nothingNew] : k === 1 ? [SAY.between] : k === 3 ? [SAY.lastTop] : [])), orange(['UFL', 'UBL']), null, parts.map((p, k) => (!k ? [['swap', 'UFL', 'UBL']] : p.length > 1 ? [['round', 'UFL', 'UBR', 'UBL']] : way1(after(orange(['UFL', 'UBL']), parts.slice(0, k).flat()), p))));
  }
  /** Advanced: two side by side, held at the back; a sequence of its own swaps the two in front. */
  function swapTwo(hit, now, name, hold) {
    const n = hit.right.length, marks = orange(hit.right), counted = { say: n === 1 ? SAY.turnOn : SAY.count[n && (hit.across ? 'across' : 'beside')], ...(n ? { marks } : {}), rest: true };
    if (now.last === 'places-swap') round++;
    if (hit.do === 'set') return turnOn(name, hit, [counted]);
    if (now.last !== 'hold') {                                            // what one sees now, and how to hold it
      step({ title: name, acts: [counted, ...parity(), ...(hit.across ? [] : [SAY.hold]), ...whole(hold)], marks: after(marks, hold), wait: slow });
      if (hold.length) return;
    }
    round++;
    play(name, hit.rule.parts, [[hit.across ? SAY.swapAcross : SAY.swap]], orange(['UFR', 'UFL']), null, [[['swap', 'UFL', 'UFR']]]);
  }

  /** Step 3: the corners one after the other at the front right; only U' between them. */
  function twist(hit, now) {
    if (hit.do === 'done') return;
    round++;
    if (hit.last) return set('The last turn', why(SAY.sides), hit.moves, []);
    const marks = orange([hit.at]);
    if (hit.do === 'set') return set('The next corner', why(now.last === 'twist' ? SAY.following : SAY.find), hit.moves, marks);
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
