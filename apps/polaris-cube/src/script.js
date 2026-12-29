// Turns the solution (engine.js) into steps for the reader. Every step: what is said, what to turn, what to see. It is data: tests read it too.
// acts, in order: a sentence; {say, marks, rest}: these outlines fade in while it is said, rest: then time to look; {move, say}: first the sentence, with an arrow, then the movement: a step of cube.js.
// marks: {piece: 'corner:URF', colour: 'orange'} goes with its piece; {place: 'DRF', colour: 'cyan'} is a place and goes only with the whole puzzle.
// close: {place, round}: a small picture beside the cube, the corner at this place as you look straight at it; round: with the arrow from white to the next colour.
// faces: the hidden faces ('B') that float beside the cube, because a piece in question is there; then: the ones after its movements, if they are others. sequence: the moves of the title, one after the other; arrows: each of them has its arrow, because they are not always the same ones.
// Two ways. "beginner": with the reasons; "advanced": what to do.
import { AXIS, cap, held as turned, nameOf, on, corner, solved, spin, step as move } from './cube.js';
import { next } from './engine.js';
import { AFTER, leafPlace, look, rightLeaves } from './see.js';
import { CLOSE, OPEN, act } from './way.js';
import { NAMES, SAY } from './say.js';
import { NAMED, pairOf, short } from './notation.js';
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
export const called = m => (m.kind === 'all' ? `every corner was twisted ${m.what < 0 ? 'back ' : ''}half a click` : m.kind === 'hold' ? (m.what === 'UR' ? 'the turn to the left' : 'the whole puzzle was turned') : { "URF'": 'Right down', URF: 'Right up', ULF: 'Left down', "ULF'": 'Left up', URB: 'Up', "URB'": 'Down' }[m.what] || 'a twist');
/** A movement of Step 3 in the title. */
const called3 = a => short(a.m);
/** The side colours of the white corner at a place, in the order of the ring. */
const pairAt = (cube, place) => { const see = look(cube); return pairOf([...place].map(f => see[`${place}.${f}`])); };
export const Big = t => t[0].toUpperCase() + t.slice(1);

/** All steps from this cube to the end. Each: {stage, round, count, cube (before the movement), after, turn: [movements], title, acts, before, marks (the outlines at its start and its end), close, wait, ...}
 *  open: {stage, intro}: begin in this stage, with or without its first words (the reader changed the way); mine: what they had in mind then (engine.js). */
export function script(start, way, { from = 'bank', open = null } = {}) {
  const steps = [], slow = way === 'beginner', known = new Set(), runs = {}; let cube = start, stage = open ? open.stage : 'start', round = 0, count = null;
  const step = s => {
    const before = cube, turn = s.acts.filter(a => a.move).map(a => a.move);
    turn.forEach(m => { cube = move(cube, m).next; });
    steps.push({ stage, round, count, before: [], marks: [], wait: true, ...s, turn, cube: before, after: cube });
  };
  const orange = place => ({ piece: pieceAt(cube, place), colour: 'orange' }), PLACE = { place: 'DRF', colour: 'cyan' };
  const why = (...l) => (slow ? l.flat().filter(Boolean) : []), once = t => { if (known.has(t)) return []; known.add(t); return why(t); };      // only the beginner hears these; once: only the first time

  if (!open) {
    const see = cube.open ? look(cube) : look(move(cube, OPEN).next);
    step({ title: { scramble: 'The scrambled cube', hand: 'The cube you entered' }[from] || 'The cube you chose', acts: [SAY.cube[from] || SAY.cube.bank, SAY.hold(see.U, see.F), ...why(SAY.front, SAY.small, SAY.plan), SAY.start] }); known.add(SAY.hidden);
    if (!cube.open) { round++; step({ title: 'Half a click', acts: [...why(SAY.nothing), SAY.half, { say: SAY.way, move: OPEN }, ...why(SAY.can)] }); }
    const N = SAY.names, named = (title, l, first = []) => step({ title, sequence: l.map(short), arrows: true, part: title, acts: [...first, ...l.map(m => ({ move: m, say: N.move[m.what] }))], wait: true });
    round++;
    if (slow) {
      const label = (place, l) => ({ place, label: l }), four = [label('URF', 'Right'), label('ULF', 'Left'), label('URB', 'Back'), label('DRF', 'Down')], star = { piece: pieceAt(cube, 'F'), colour: 'orange' };
      step({ title: 'Which side is the front?', acts: [SAY.star1, { say: SAY.star2, marks: [star], rest: true }], marks: [star] });
      step({ title: 'Four corners have a name', acts: [N.four, ...'RLBD'.split('').map((k, i) => ({ say: N.where[k], marks: four.slice(0, i + 1) })), N.place], marks: four });
      step({ title: 'The names of the moves', acts: [N.letter, N.clock, N.prime], chart: ['URF', "URF'"] });
      step({ title: 'Capital or small letter', acts: [N.arrow, N.capital, N.small, N.pale], chart: ['ULF', 'ulf'] });
    } else step({ title: 'The names of the moves', acts: [N.letter, N.clock, N.prime, N.capital, N.small], chart: true });
    if (slow) { named('Half the puzzle turns', NAMED.slice(0, 6), [N.try]); named('One corner twists', NAMED.slice(6)); }
  }
  /** One stage of the guide, from here to its end: its first words, the answers of the engine as steps (tell), its last words. mine: what a new part has in mind. */
  const go = (name, all, tell, words, last, after) => {
    const here = open?.stage === name ? open : null; stage = name; round++; count = null;
    let mine = here?.mine || null, hit = mine?.done === 4 ? { do: 'done' } : next(name, look(cube), mine);
    if (hit.do === 'done' && !here) { step({ title: STAGES[name][1], acts: [SAY.step[name], SAY.already[name]], intro: true, wait: false }); return true; }
    if ((!here || here.intro) && name === 'corners') {      // a solved cube, white below: only a picture, the reader's cube stays as it is
      const turnedSo = move(move(solved(), OPEN).next, { kind: 'hold', what: 'FD' }).next;
      const M = SAY.map; if (slow) { step({ title: 'A simple cube', acts: [SAY.step.corners, M.two, M.hold], intro: true, simple: { cube: turnedSo, numbers: null } }); step({ title: 'The goal of Step 1', acts: [M.same, M.goal, M.twist], intro: true, picture: turnedSo, map: { front: 'R', numbers: null } }); }
      step({ title: 'Which corner comes next?', acts: [...(slow ? [] : [SAY.step.corners]), M.one, M.next, ...why(M.all, M.other, M.other2)], intro: true, simple: { cube: turnedSo, numbers: { DLF: '1', DRF: '2' } } });
    } else if (!here || here.intro) step({ title: STAGES[name][1], acts: [SAY.step[name], ...why(words)], intro: true });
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
  close();
  return steps;

  // ---- Step 1: one answer of the engine -> steps for the reader
  /** The numbers of the n corners that are done; the last one is at `last`. */
  function sofar(n, last) { const round3 = ['DRF', 'DLF', 'DLB', 'DRB']; return Object.fromEntries(Array.from({ length: n }, (_, i) => [pieceAt(cube, round3[round3.indexOf(last) + i]), `${n - i}`]).filter(([q]) => q)); }
  function corners(hit) {
    if (hit.case === 'first') {
      round++; count = 0; const mark = orange(hit.corner), hold = hit.acts.map(act), row = hit.ready + 1, numbers = { [mark.piece]: '1' }, pair = pairAt(cube, hit.corner);
      step({ title: 'The first corner', acts: [...why(SAY.any), { say: SAY.take[row], marks: [mark], rest: true }, ...(hold.length ? hold.map(m => ({ move: m, say: SAY.bring })) : [SAY.here]), ...why(SAY.any2)], map: { front: pair[0], numbers: { DRF: '1' } }, numbers, marks: [mark], mine: null, wait: slow });
      return;
    }
    if (hit.case === 'left') {
      round++; count = hit.mine.done; const m = act(hit.acts[0]), n = hit.mine.done, pair = pairAt(cube, 'DRF');
      step({ title: 'Turn left', acts: [{ move: m, say: SAY.left }, ...once(SAY.goes)], map: { front: pair[1], numbers: { DLF: `${n}` } }, numbers: sofar(n, 'DRF'), mine: { done: hit.mine.done, turned: false }, wait: slow }); return;
    }
    const c = hit.colour, mark = orange(hit.corner), marks = [PLACE, mark], there = hit.case === 'there', title = `White-${NAMES[c]} corner`, now = { done: hit.mine.done - 1, turned: true }, did = pairAt(cube, 'DLF'), pair = pairAt(cube, hit.corner), n = hit.mine.done, map = { front: pair[0], numbers: { DLF: `${n - 1}`, DRF: `${n}` } }, numbers = { ...sofar(n - 1, 'DLF'), [mark.piece]: `${n}` };
    if (slow) step({ title: 'Which corner is next?', acts: [SAY.colour(...did), { say: SAY.piece(...pair), marks, rest: true }, there ? SAY.there : SAY.come[hit.case]], map, numbers, marks, mine: now });
    if (there) { if (!slow) step({ title, acts: [{ say: SAY.now(c), marks }, SAY.there], map, numbers, marks, mine: now, wait: false }); return; }
    const m = act(hit.acts[0]);
    step({ title: short(m), big: true, colour: c, acts: [...(slow ? [] : [{ say: SAY.now(c), marks }, SAY.come[hit.case]]), { move: m, say: SAY.move[m.what] }, ...once(SAY.twisted)], map, numbers, before: slow ? marks : [], marks, mine: now });
  }
  // ---- Step 2: one run of the algorithm
  function stars(hit) {
    const at = place => ({ piece: 'star:' + [...'UDFBRL'].find(f => pieceAt(cube, place) === 'star:' + f), colour: 'orange' }), spot = place => ({ place, colour: 'cyan' }), name = hit.case, colour = look(cube)[hit.star], n = hit.wrong.length, mark = at(hit.star), hides = [hit.star, hit.home].filter(f => HIDDEN.includes(f));
    const [hold] = hit.acts[0].hold && hit.acts.length === 10 ? [act(hit.acts[0])] : [], run = hit.acts.slice(-9).map(act), Name = Big(NAMES[colour]);
    round++; count = 6 - n;
    const two = [{ ...spot('URF'), label: 'R' }, { ...spot('ULF'), label: 'L' }];
    if (slow && !known.has('two')) { known.add('two'); step({ title: 'Right and Left', acts: [SAY.four1, { say: SAY.two, marks: two, rest: true }, SAY.places, SAY.down], marks: two }); }
    const marks = [spot(hit.home), mark], now = [spot(hold ? gone(hit.home, hold) : hit.home), mark];
    step({ title: 'Which star?', acts: [...(slow ? [SAY.wrong[n], ...(name === 'two-opposite' ? [SAY.opposite] : name === 'at-a-corner' ? [SAY.meet] : [])] : []), { say: SAY.star(colour), marks: [mark] }, ...(hides.length ? once(SAY.hidden) : []), { say: SAY.home(colour), marks, rest: true }, hold ? { move: hold, say: SAY.turnto[name] } : SAY.held[name]], marks: now, faces: hides, then: ['B'], wait: true });
    const four = run.slice(0, 4), title = `${Name} star`;
    step({ title: short(four[0]), sequence: four.map(short), part: title, acts: four.map(m => ({ move: m, say: SAY.go[m.what] })), before: now, marks: now, faces: ['B'], wait: slow });
    const see = look(run.slice(4).reduce((c, m) => move(c, m).next, cube)), then = next('stars', see, null), same = then.do !== 'done' && then.wrong.length === n;      // the count stays: one that was at home had to leave it
    const turned = now.map(m => (m.place ? spot(gone(m.place, run[4])) : m));
    step({ title: 'Half way round', part: title, acts: [{ move: run[4], say: SAY.halfround }], before: now, marks: turned, faces: ['B'], wait: slow });
    step({ title: short(four[0]), sequence: four.map(short), part: title, acts: [...why(SAY.again), ...run.slice(5).map(m => ({ move: m, say: SAY.go[m.what] })), name === 'two-opposite' ? SAY.all3 : SAY.athome(colour), ...(same ? [SAY.leftHome] : [])], before: turned, marks: turned, faces: ['B'], wait: slow });
  }
  // ---- Step 3: one answer of the engine: a leaf from an opposite corner, a leaf at its own corner in the wrong place, or the last three leaves of a corner
  function leaves(hit) {
    const L = SAY.leaf[hit.case], A = SAY.leaf, see = look(cube), was = rightLeaves(see).length, moves = hit.acts.map(a => ({ ...a, m: act(a) })), hold = moves.find(a => a.hold)?.m, turns = moves.filter(a => !a.hold), way = m => (m.what.endsWith("'") ? "'" : '');
    const by = l => [...l].sort((a, b) => 'WYBGRO'.indexOf(a) - 'WYBGRO'.indexOf(b)), pair = f => by([see[`${hit.corner}.${f}`], see[`${hit.corner}.${AFTER[hit.corner][f]}`]]), names = by([...hit.corner].map(f => see[`${hit.corner}.${f}`])), round3 = hit.case === 'round', two = round3 ? null : pair(hit.place);
    round++; count = was; const nth = (runs[hit.case] = (runs[hit.case] || 0) + 1), long = slow && nth <= (hit.case === 'elevator' ? 3 : 1), tell = (...l) => (long ? l.flat() : []);      // the reasons and a page of its own for the preparation: only for the beginner's first ones of each kind
    const at = (place, colour) => ({ piece: pieceAt(cube, place), colour }), mine = round3 ? [...hit.corner].map(f => at(`${hit.corner}:${f}`, 'orange')) : [at(`${hit.source || hit.corner}:${hit.leaf}`, 'orange')], target = { place: hit.corner, colour: 'cyan' }, spot = place => ({ place, colour: 'cyan' });
    const held = { elevator: 'DRF', short: 'DRF', round: 'ULF' }[hit.case], room = round3 ? [] : [at(`${hit.corner}:${hit.place}`, 'cyan')], corners3 = [hit.source, hit.corner], where = q => (q.startsWith('leaf') ? leafPlace(cube, q).split(':')[0] : nameOf(cap(cube.pose[q], q)));
    const near = new Set(Object.keys(cube.pose).filter(q => q.startsWith('star') || corners3.includes(where(q)))), colour3 = q => near.has(q), hidden = [...corners3.filter(Boolean)].every(c => [...c].some(f => !HIDDEN.includes(f))) ? [] : ['L'], faces = [...new Set([...(round3 ? [...hit.corner] : [hit.leaf]).filter(f => HIDDEN.includes(f)), ...hidden])];
    const floats = c => [...new Set([...room, ...mine].map(m => leafPlace(c, m.piece).split(':')[1]).filter(f => HIDDEN.includes(f)))], after = l => l.reduce((c, a) => move(c, a.m).next, cube);      // the hidden faces with the leaf or its place, before and after the movements
    const now = [{ ...target, place: held }, ...mine], seen = [...room, ...mine], title = round3 ? 'The last three leaves' : `${Big(NAMES[two[0]])}-${NAMES[two[1]]} leaf`;
    step({ title: round3 ? title : 'Which leaf?', acts: [{ say: A.corner(...names), marks: [target] }, ...(round3 ? [] : [A.needs(...two)]), ...(hit.case === 'elevator' ? once(A.twin) : []), { say: L.there, marks: [target, ...mine], rest: true }, ...(faces.length ? once(SAY.hidden) : []), ...tell(L.why), hold ? { move: hold, say: L.turnto } : L.held], marks: now, faces, then: floats(hold ? move(cube, hold).next : cube), colour3, wait: true });
    const first = turns.findIndex(a => a.turn), ready = turns.slice(0, first), run = turns.slice(first), said = a => (a.turn ? L[a.say] : (long ? L.twist : L.short)[a.say](way(a.m)));
    if (long && !round3) {
      const parts = { elevator: ['source', 'target'], short: ['the leaf into the gap'] }[hit.case];
      step({ title: 'Get ready', part: title, acts: [...once(A.gap), ...parts.map(p => { const a = ready.find(x => x.say === p); return a ? { move: a.m, say: said(a), marks: seen } : { say: L.is[p], marks: seen, rest: true }; })], before: now, marks: seen, faces: floats(cube), then: floats(after(ready)), colour3, wait: true });
    }
    const row = long || round3 ? run : turns, end = rightLeaves(look(row.reduce((c, a) => move(c, a.m).next, cube))).length - was, last = 'DRF:R', gapNow = { elevator: 'ULF:U' }[hit.case];
    const marksOf = a => (round3 ? mine : a.say === 'Down' ? [...(hit.case === 'short' ? [spot(last)] : []), ...mine] : a.say === 'into the gap' ? [spot(gapNow), ...mine] : seen);
    step({ title: called3(row[0]), sequence: row.map(called3), arrows: true, part: title, acts: [...(round3 ? tell(L.against[hit.clockwise ? 1 : 0]) : []), ...row.map(a => ({ move: a.m, say: said(a), marks: marksOf(a) })), round3 ? L.home : A.home(...two), ...(!round3 && end > 1 ? [A.more[end - 1]] : end < 1 ? [A.left] : [])], before: long && !round3 ? seen : now, marks: round3 ? mine : [spot(last), ...mine], faces: floats(cube), then: round3 ? floats(after(row)) : [], colour3, wait: slow });
  }
  // ---- The end: every corner back half a click; before it one more click for those that would close with the wrong colours
  function close() {
    round++; count = null; const hit = next('end', look(cube)), one = place => ({ piece: pieceAt(cube, place), colour: 'orange' }), l = hit.close.filter(x => x.clicks);
    if (l.length) step({ title: 'One more click', acts: [...why(SAY.end.wrong), ...l.map(x => ({ move: act({ twist: x.corner.toLowerCase() + (x.clicks === 2 ? "'" : '') }), say: SAY.end.click[x.clicks], marks: [one(x.corner)] }))], marks: [one(l.at(-1).corner)], faces: l.some(x => x.corner === 'DLB') ? ['B'] : [], wait: true });
    step({ title: 'The cube is solved', acts: [{ move: CLOSE, say: SAY.end.back }, SAY.end.solved], end: true, solved: true, wait: false });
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
