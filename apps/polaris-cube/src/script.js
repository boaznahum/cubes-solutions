// Turns the solution (engine.js) into steps for the reader. Every step: what is said, what to turn, what to see. It is data: tests read it too.
// acts, in order: a sentence; {say, marks, rest}: these outlines fade in while it is said, rest: then time to look; {move, say}: first the sentence, with an arrow, then the movement: a step of cube.js.
// marks: {piece: 'corner:URF', colour: 'orange'} goes with its piece; {place: 'DRF', colour: 'cyan'} is a place and goes only with the whole puzzle.
// close: {place, round}: a small picture beside the cube, the corner at this place as you look straight at it; round: with the arrow from white to the next colour.
// Two ways. "beginner": with the reasons; "advanced": what to do. The steps after Step 1 are not in the app yet.
import { cap, held as turned, nameOf, on, corner, spin, step as move } from './cube.js';
import { next } from './engine.js';
import { look } from './see.js';
import { OPEN, act } from './way.js';
import { NAMES, SAY } from './say.js';
export { SAY };

/** The guide's steps: their number, their name, their place in the guide's page. */
export const STAGES = { corners: [1, 'The corners', 'corners'], stars: [2, 'The stars', 'stars'], leaves: [3, 'The leaves', 'leaves'] };
/** Which pieces have their colour in this step; the others are grey. */
const MATTERS = { corners: q => q.startsWith('corner') };
export const matters = s => MATTERS[s.stage] || null;
/** The corner piece at a place. */
export const pieceAt = (cube, place) => Object.keys(cube.pose).find(q => q.startsWith('corner') && nameOf(cap(cube.pose[q], q)) === place);
/** Where a place goes when the whole puzzle is turned. */
const gone = (place, m) => { if (m.kind !== 'hold' && m.kind !== 'cube') return place; const [axis, degrees] = m.kind === 'cube' ? [[0, 1, 0], m.what] : turned(m.what); return nameOf(on(spin(axis, degrees), corner(place))); };
export const carried = (marks, m) => marks.map(x => (x.place ? { ...x, place: gone(x.place, m) } : x));
/** A movement in words, for "I'm lost". */
export const called = m => (m.kind === 'all' ? 'every corner was twisted half a click' : m.kind === 'hold' ? (m.what === 'UR' ? 'the turn to the left' : 'the whole puzzle was turned') : { "URF'": 'Right down', URF: 'Right up', ULF: 'Left down', "ULF'": 'Left up' }[m.what]);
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
  stage = 'corners'; round++;
  let mine = open?.mine || null, hit = mine?.done === 4 ? { do: 'done' } : next('corners', look(cube), mine);
  if (hit.do === 'done' && !mine) step({ title: STAGES.corners[1], acts: [SAY.step.corners, SAY.already.corners], intro: true, wait: false });
  else {
    if (!open || open.intro) step({ title: STAGES.corners[1], acts: [SAY.step.corners, ...why(SAY.goal, SAY.common, SAY.grey)], intro: true });
    for (let n = 0; hit.do !== 'done'; n++) {
      if (hit.do === 'none' || n > 20) { round++; step({ title: 'No answer', acts: [SAY.no], end: true, none: true }); return steps; }
      corners(hit); mine = hit.mine;
      hit = mine.done === 4 ? { do: 'done' } : next('corners', look(cube), mine);
    }
    if (!open?.end) round++, count = 4, step({ title: STAGES.corners[1], acts: [...why(SAY.four), SAY.over.corners], over: true, wait: false });
  }
  round++; count = null; step({ title: 'The corners are done', acts: [SAY.soon], end: true, wait: false });
  return steps;

  // ---- Step 1: one answer of the engine -> steps for the reader
  function corners(hit) {
    if (hit.case === 'first') {
      round++; count = 0; const mark = orange(hit.corner), hold = hit.acts.map(act), row = hit.ready + 1;
      step({ title: 'The first corner', acts: [...why(SAY.any), { say: SAY.take[row], marks: [mark], rest: true }, ...(hold.length ? hold.map(m => ({ move: m, say: SAY.bring })) : [SAY.here]), { say: SAY.into, marks: [PLACE, mark] }], close: { place: hit.corner }, marks: [PLACE, mark], mine: null, wait: slow });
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
}

/** The way back for "I'm lost": every look that the cube had, the newest first: {step, done (movements of that step), cube}. */
export function history(steps, at) {
  const out = [];
  for (let i = at; i >= 0; i--) for (let done = steps[i].turn.length; done >= 0; done--) {
    const cube = steps[i].turn.slice(0, done).reduce((c, m) => move(c, m).next, steps[i].cube), last = out[out.length - 1];
    if (last && last.cube.moves.length === cube.moves.length && last.cube.open === cube.open && last.cube.whole.every((v, k) => v === cube.whole[k])) out.pop();      // the same look: the earlier step has the movement that led to it
    out.push({ step: i, done, cube });
  }
  return out;
}
