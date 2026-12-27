// Turns the solution (engine.js) into steps for the reader. Every step: what is said, what to turn, what to see. It is data: tests read it too.
// acts, in order: a sentence; {say, marks, rest}: these outlines fade in while it is said, rest: then time to look; {move, say}: first the sentence, with an arrow, then the movement: a step of cube.js.
// marks: {piece: 'corner:URF', colour: 'orange'} goes with its piece; {place: 'DRF', colour: 'cyan'} is a place and goes only with the whole puzzle.
// close: {place, round}: a small picture beside the cube, the corner at this place as you look straight at it; round: with the arrow from white to the next colour.
// faces: the hidden faces ('B') that float beside the cube, because a piece in question is there; then: the ones after its movements, if they are others. sequence: the moves of the title, one after the other.
// Two ways. "beginner": with the reasons; "advanced": what to do. In work: Step 3, only its elevator has its words.
import { AXIS, cap, held as turned, nameOf, on, corner, spin, step as move } from './cube.js';
import { next } from './engine.js';
import { AFTER, leafPlace, look, rightLeaves } from './see.js';
import { OPEN, act } from './way.js';
import { NAMES, SAY } from './say.js';
export { SAY };
const faceOf = v => Object.keys(AXIS).find(f => AXIS[f].every((x, i) => Math.abs(x - v[i]) < 1e-3));

/** The guide's steps: their number, their name, their place in the guide's page. */
export const STAGES = { corners: [1, 'The corners', 'corners'], stars: [2, 'The stars', 'stars'], leaves: [3, 'The leaves', 'leaves'] };
/** Which pieces have their colour in this step; the others are grey. */
const MATTERS = { corners: q => q.startsWith('corner'), stars: q => !q.startsWith('leaf') },      // of the leaves only the ones at the corners in question: see leaves()
  HIDDEN = ['L', 'B', 'D'];
/** How many there are to do. */
export const ALL = { corners: 4, stars: 6, leaves: 24 };
export const matters = s => s.colour3 || MATTERS[s.stage] || null;
/** The piece at a place: 'URF' the corner, 'U' the star, 'URF:U' the leaf in the gap of the upper star at that corner. */
export const pieceAt = (cube, place) => (place.includes(':') ? Object.keys(cube.pose).find(q => q.startsWith('leaf') && leafPlace(cube, q) === place) : place.length === 1 ? Object.keys(cube.pose).find(q => q.startsWith('star') && faceOf(on(cube.pose[q], AXIS[q.slice(5)])) === place) : Object.keys(cube.pose).find(q => q.startsWith('corner') && nameOf(cap(cube.pose[q], q)) === place));
/** Where a place goes when the whole puzzle is turned. */
const gone = (place, m) => { if (m.kind !== 'hold' && m.kind !== 'cube') return place; const [axis, degrees] = m.kind === 'cube' ? [[0, 1, 0], m.what] : turned(m.what); const m3 = spin(axis, degrees), face = f => faceOf(on(m3, AXIS[f])); if (place.includes(':')) { const [c, f] = place.split(':'); return `${nameOf(on(m3, corner(c)))}:${face(f)}`; } return place.length === 1 ? faceOf(on(m3, AXIS[place])) : nameOf(on(m3, corner(place))); };
export const carried = (marks, m) => marks.map(x => (x.place ? { ...x, place: gone(x.place, m) } : x));
/** A movement in words, for "I'm lost". */
export const called = m => (m.kind === 'all' ? 'every corner was twisted half a click' : m.kind === 'hold' ? (m.what === 'UR' ? 'the turn to the left' : 'the whole puzzle was turned') : { "URF'": 'Right down', URF: 'Right up', ULF: 'Left down', "ULF'": 'Left up', URB: 'Up', "URB'": 'Down' }[m.what] || 'a twist');
export const Big = t => t[0].toUpperCase() + t.slice(1);

/** All steps from this cube to the end. Each: {stage, round, count, cube (before the movement), after, turn: [movements], title, acts, before, marks (the outlines at its start and its end), close, wait, ...}
 *  open: {stage, intro}: begin in this stage, with or without its first words (the reader changed the way); mine: what they had in mind then (engine.js). */
export function script(start, way, { from = 'bank', open = null } = {}) {
  const steps = [], slow = way === 'beginner', known = new Set(); let cube = start, stage = open ? open.stage : 'start', round = 0, count = null;
  const step = s => {
    const before = cube, turn = s.acts.filter(a => a.move).map(a => a.move);
    turn.forEach(m => { cube = move(cube, m).next; });
    steps.push({ stage, round, count, before: [], marks: [], wait: true, ...s, turn, cube: before, after: cube });
  };
  const orange = place => ({ piece: pieceAt(cube, place), colour: 'orange' }), PLACE = { place: 'DRF', colour: 'cyan' };
  const why = (...l) => (slow ? l.flat().filter(Boolean) : []), once = t => { if (known.has(t)) return []; known.add(t); return why(t); };      // only the beginner hears these; once: only the first time

  if (!open) {
    const see = cube.open ? look(cube) : look(move(cube, OPEN).next);
    step({ title: from === 'scramble' ? 'The scrambled cube' : 'The cube you chose', acts: [SAY.cube[from] || SAY.cube.bank, SAY.hold(see.U, see.F), ...why(SAY.plan), SAY.start] });
    if (!cube.open) { round++; step({ title: 'Half a click', acts: [...why(SAY.nothing), SAY.half, { say: SAY.way, move: OPEN }, ...why(SAY.can)] }); }
  }
  /** One stage of the guide, from here to its end: its first words, the answers of the engine as steps (tell), its last words. mine: what a new part has in mind. */
  const go = (name, all, tell, words, last, after) => {
    const here = open?.stage === name ? open : null; stage = name; round++; count = null;
    let mine = here?.mine || null, hit = mine?.done === 4 ? { do: 'done' } : next(name, look(cube), mine);
    if (hit.do === 'done' && !here) { step({ title: STAGES[name][1], acts: [SAY.step[name], SAY.already[name]], intro: true, wait: false }); return true; }
    if (!here || here.intro) step({ title: STAGES[name][1], acts: [SAY.step[name], ...why(words)], intro: true });
    for (let n = 0; hit.do !== 'done'; n++) {
      if (hit.do === 'none' || n > 60) { round++; step({ title: 'No answer', acts: [SAY.no], end: true, none: true }); return false; }
      tell(hit); mine = hit.mine || null; hit = mine?.done === 4 ? { do: 'done' } : next(name, look(cube), mine);
    }
    if (!here?.end) { round++; count = all; step({ title: STAGES[name][1], acts: [...why(last), SAY.over[name]], over: true, wait: after }); }
    return true;
  };
  if (!open || open.stage === 'corners') { if (!go('corners', 4, corners, [SAY.goal, SAY.common, SAY.grey], SAY.four, true)) return steps; }
  if (!go('stars', 6, stars, [SAY.aim, SAY.face, SAY.grey], [], false)) return steps;
  if (!go('leaves', 24, leaves, [SAY.leaf.aim, SAY.leaf.each, SAY.leaf.still], [], false)) return steps;
  round++; count = null; step({ title: 'The leaves are done', acts: [SAY.soon], end: true, wait: false });
  return steps;

  // ---- Step 1: one answer of the engine -> steps for the reader
  function corners(hit) {
    if (hit.case === 'first') {
      round++; count = 0; const mark = orange(hit.corner), hold = hit.acts.map(act), row = hit.ready + 1;
      step({ title: 'The first corner', acts: [...why(SAY.any), { say: SAY.take[row], marks: [mark], rest: true }, ...(hold.length ? hold.map(m => ({ move: m, say: SAY.bring })) : [SAY.here]), { say: SAY.into, marks: [PLACE] }], close: { place: hit.corner }, marks: [PLACE], mine: null, wait: slow });
      return;
    }
    if (hit.case === 'left') {
      round++; count = steps.at(-1)?.mine?.done ?? hit.mine.done; const m = act(hit.acts[0]), done = orange('DRF');
      step({ title: 'Turn left', acts: [{ move: m, say: SAY.left }, ...once(SAY.goes)], before: slow ? [done] : [], marks: slow ? [done] : [], mine: { done: hit.mine.done, turned: false }, wait: slow }); return;
    }
    const c = hit.colour, mark = orange(hit.corner), marks = [PLACE, mark], there = hit.case === 'there', title = `White-${NAMES[c]} corner`, now = { done: hit.mine.done - 1, turned: true };
    if (slow) step({ title: 'Which corner is next?', acts: [...once(SAY.look), ...once(SAY.round), SAY.colour(c), { say: SAY.piece(c), marks, rest: true }, ...(there ? [SAY.there] : [])], close: { place: 'DLF', round: true }, marks, mine: now });
    if (there) { if (!slow) step({ title, acts: [{ say: SAY.now(c), marks }, SAY.there], marks, mine: now, wait: false }); return; }
    const m = act(hit.acts[0]);
    step({ title: hit.acts[0].say, big: true, colour: c, acts: [...(slow ? [SAY.come[hit.case], ...once(SAY.right)] : [{ say: SAY.now(c), marks }]), { move: m, say: SAY.move[m.what] }, ...once(SAY.twisted)], close: { place: hit.corner }, before: slow ? marks : [], marks, mine: now });
  }
  // ---- Step 2: one run of the algorithm
  function stars(hit) {
    const at = place => ({ piece: 'star:' + [...'UDFBRL'].find(f => pieceAt(cube, place) === 'star:' + f), colour: 'orange' }), spot = place => ({ place, colour: 'cyan' }), name = hit.case, colour = look(cube)[hit.star], n = hit.wrong.length, mark = at(hit.star), hides = [hit.star, hit.home].filter(f => HIDDEN.includes(f));
    const [hold] = hit.acts[0].hold && hit.acts.length === 10 ? [act(hit.acts[0])] : [], run = hit.acts.slice(-9).map(act), Name = Big(NAMES[colour]);
    round++; count = 6 - n;
    const two = [{ ...spot('URF'), label: 'Right' }, { ...spot('ULF'), label: 'Left' }];
    if (slow && !known.has('two')) { known.add('two'); step({ title: 'Right and Left', acts: [SAY.four1, { say: SAY.two, marks: two, rest: true }, SAY.places, SAY.down], marks: two }); }
    const marks = [spot(hit.home), mark], now = [spot(hold ? gone(hit.home, hold) : hit.home), mark];
    step({ title: 'Which star?', acts: [...(slow ? [SAY.wrong[n], ...(name === 'two-opposite' ? [SAY.opposite] : name === 'at-a-corner' ? [SAY.meet] : [])] : []), { say: SAY.star(colour), marks: [mark] }, ...(hides.length ? once(SAY.hidden) : []), { say: SAY.home(colour), marks, rest: true }, hold ? { move: hold, say: SAY.turnto[name] } : SAY.held[name]], marks: now, faces: hides, then: ['B'], wait: true });
    const four = run.slice(0, 4), title = `${Name} star`;
    step({ title: called(four[0]), sequence: four.map(called), part: title, acts: four.map(m => ({ move: m, say: SAY.go[m.what] })), before: now, marks: now, faces: ['B'], wait: slow });
    const see = look(run.slice(4).reduce((c, m) => move(c, m).next, cube)), then = next('stars', see, null), same = then.do !== 'done' && then.wrong.length === n;      // the count stays: one that was at home had to leave it
    const turned = now.map(m => (m.place ? spot(gone(m.place, run[4])) : m));
    step({ title: 'Half way round', part: title, acts: [{ move: run[4], say: SAY.halfround }], before: now, marks: turned, faces: ['B'], wait: slow });
    step({ title: called(four[0]), sequence: four.map(called), part: title, acts: [...why(SAY.again), ...run.slice(5).map(m => ({ move: m, say: SAY.go[m.what] })), name === 'two-opposite' ? SAY.all3 : SAY.athome(colour), ...(same ? [SAY.left] : [])], before: turned, marks: turned, faces: ['B'], wait: slow });
  }
  // ---- Step 3: one leaf with the elevator
  function leaves(hit) {
    const see = look(cube), L = SAY.leaf, was = rightLeaves(see).length, colours = [...hit.corner].map(f => see[`${hit.corner}.${f}`]), order = 'WYBGRO', by = l => [...l].sort((a, b) => order.indexOf(a) - order.indexOf(b)), pair = [see[`${hit.corner}.${hit.place}`], see[`${hit.corner}.${AFTER[hit.corner][hit.place]}`]], two = by(pair), moves = hit.acts.map(a => ({ ...a, m: act(a) }));
    round++; count = was;
    if (hit.case !== 'elevator') { step({ title: hit.case, acts: moves.map(a => ({ move: a.m, say: a.say || 'the hold' })), wait: true }); return; }
    const leaf = { piece: pieceAt(cube, `${hit.source}:${hit.leaf}`), colour: 'orange' }, wrong = pieceAt(cube, `${hit.corner}:${hit.place}`), target = { place: hit.corner, colour: 'cyan' }, hold = moves.find(a => a.hold)?.m, title = `${Big(NAMES[two[0]])}-${NAMES[two[1]]} leaf`, way = m => (m.what.endsWith("'") ? "'" : '');
    const pieces = Object.keys(cube.pose), near = pieces.filter(q => q.startsWith('star') || [hit.source, hit.corner].includes(q.startsWith('leaf') ? leafPlace(cube, q).split(':')[0] : nameOf(cap(cube.pose[q], q)))), colour3 = q => near.includes(q);
    const faces = [...new Set([hit.leaf, ...([...hit.corner].every(f => HIDDEN.includes(f)) ? [hit.place] : [])])].filter(f => HIDDEN.includes(f)), now = [{ ...target, place: 'DRF' }, leaf];
    step({ title: 'Which leaf?', acts: [{ say: L.corner(...by(colours)), marks: [target] }, L.needs(...two), ...once(L.twin), { say: L.there, marks: [target, leaf], rest: true }, ...(faces.length ? once(SAY.hidden) : []), hold ? { move: hold, say: L.turnto } : L.held], marks: now, faces, then: [], colour3, wait: true });
    const source = moves.find(a => a.say === 'source')?.m, room = moves.find(a => a.say === 'target')?.m, place = { piece: wrong, colour: 'cyan' };
    step({ title: 'Get ready', part: title, acts: [source ? { move: source, say: L.stay(way(source)) } : L.stays, ...(room ? [{ move: room, say: L.room(way(room)), marks: [place, leaf] }] : [{ say: L.rooms, marks: [place, leaf], rest: true }])], before: now, marks: now, colour3, wait: true });
    const [up, into, down] = moves.slice(-3).map(a => a.m), then = rightLeaves(look(moves.reduce((c, a) => move(c, a.m).next, { ...steps.at(-2).cube }))).length - was;
    step({ title: 'Up', sequence: ['Up', 'Twist', 'Down'], part: title, acts: [{ move: up, say: L.up }, { move: into, say: L.into(way(into)) }, { move: down, say: L.down }, L.home(...two), ...(then > 1 ? [L.more[then - 1]] : then < 1 ? [L.left] : [])], before: now, marks: now, colour3, wait: slow });
  }
}

/** The way back for "I'm lost": every look that the cube had, the newest first: {step, done (movements of that step), cube, on: where to go on, the last page that ends with this look}. */
export function history(steps, at) {
  const out = [];
  for (let i = at; i >= 0; i--) for (let done = steps[i].turn.length; done >= 0; done--) {
    let on = { step: i, done };
    const cube = steps[i].turn.slice(0, done).reduce((c, m) => move(c, m).next, steps[i].cube), last = out[out.length - 1];
    if (last && last.cube.moves.length === cube.moves.length && last.cube.open === cube.open && last.cube.whole.every((v, k) => v === cube.whole[k])) { out.pop(); if (last.on.done === steps[last.on.step].turn.length) on = last.on; }      // the same look: the earlier step has the movement that led to it, but nobody reads the pages between again
    out.push({ step: i, done, cube, on });
  }
  return out;
}
