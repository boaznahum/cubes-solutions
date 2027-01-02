// Turns the solution (engine.js) into steps for the reader. Every step: what is said, what to turn, what to see. It is data: tests read it too.
// acts, in order: a sentence; {say, marks, rest}: these outlines fade in while it is said, rest: then time to look; {move, say}: first the sentence, with an arrow, then the movement: a step of cube.js.
// marks: {piece: 'corner:URF', colour: 'orange'} goes with its piece; {place: 'DRF', colour: 'cyan'} is a place and goes only with the whole puzzle.
// {star, badge: 'yes' | 'no' | 'safe', ids}: a small sign on a star, it goes with its star; ids: how fade() knows it.
// close: {place, round}: a small picture beside the cube, the corner at this place as you look straight at it; round: with the arrow from white to the next colour.
// faces: the hidden faces ('B') that float beside the cube, because a piece in question is there; then: the ones after its movements, if they are others. sequence: the moves of the title, one after the other; arrows: each of them has its arrow, because they are not always the same ones.
// Two ways. "beginner": with the reasons; "advanced": what to do.
import { AXIS, CORNERS, cap, held as turned, nameOf, on, corner, solved, spin, step as move } from './cube.js';
import { next } from './engine.js';
import { lesson } from './lesson.js';
import { AFTER, leafPlace, look, rightLeaves } from './see.js';
import { CLOSE, OPEN, act } from './way.js';
import { NAMES, SAY } from './say.js';
import { HIDDEN } from './flat.js';
import { pairOf, short } from './notation.js';
export { SAY };
const G = SAY.guide;
const faceOf = v => Object.keys(AXIS).find(f => AXIS[f].every((x, i) => Math.abs(x - v[i]) < 1e-3));

/** The guide's steps: their number, their name, their place in the guide's page. */
export const STAGES = { corners: [1, 'The corners', 'corners'], stars: [2, 'The stars', 'stars'], leaves: [3, 'The leaves', 'leaves'] };
/** Which pieces have their colour in this step; the others are grey. */
const MATTERS = { corners: q => q.startsWith('corner'), stars: q => !q.startsWith('leaf') };      // of the leaves only the ones at the corners in question: see leaves()
/** How many there are to do. */
export const ALL = { corners: 4, stars: 6, leaves: 24 };
export const matters = s => s.colour3 || MATTERS[s.stage] || null;
/** The piece at a place: 'URF' the corner, 'U' the star, 'URF:U' the leaf in the gap of the upper star at that corner. */
export const pieceAt = (cube, place) => (place.includes(':') ? Object.keys(cube.pose).find(q => q.startsWith('leaf') && leafPlace(cube, q) === place) : place.length === 1 ? Object.keys(cube.pose).find(q => q.startsWith('star') && faceOf(on(cube.pose[q], AXIS[q.slice(5)])) === place) : Object.keys(cube.pose).find(q => q.startsWith('corner') && nameOf(cap(cube.pose[q], q)) === place));
/** Where a place goes when the whole puzzle is turned. */
const gone = (place, m) => { if (m.kind !== 'hold' && m.kind !== 'cube') return place; const [axis, degrees] = m.kind === 'cube' ? [[0, 1, 0], m.what] : turned(m.what); const m3 = spin(axis, degrees), face = f => faceOf(on(m3, AXIS[f])); if (place.includes(':')) { const [c, f] = place.split(':'); return `${nameOf(on(m3, corner(c)))}:${face(f)}`; } return place.length === 1 ? faceOf(on(m3, AXIS[place])) : nameOf(on(m3, corner(place))); };
export const carried = (marks, m) => marks.map(x => (x.place ? { ...x, place: gone(x.place, m) } : x));
/** A movement in words, for "I'm lost". */
export const called = m => (m.kind === 'all' ? `every corner was twisted ${m.what < 0 ? 'back ' : ''}half a click` : m.kind === 'hold' ? (m.what === 'UR' ? 'the turn to the left' : 'the whole puzzle was turned') : { "URF'": 'Right down', URF: 'Right up', ULF: 'Left down', "ULF'": 'Left up', }[m.what] || 'a twist');
/** A movement of Step 3 in the title. */
const called3 = a => short(a.m);
/** The side colours of the white corner at a place, in the order of the ring. */
const pairAt = (cube, place) => { const see = look(cube); return pairOf([...place].map(f => see[`${place}.${f}`])); };
export const Big = t => t[0].toUpperCase() + t.slice(1);

/** The introduction before the reader's cube: the lesson "puzzle" (lesson.js). page: [its page, of how many]; the lesson's own last words, "go to Step 1", are not said here; done: no look at the reader's cube, it has none yet (bar.js). */
export const introduction = () => lesson('puzzle').map((s, i, l) => ({ ...s, stage: 'intro', done: true, last: false, page: [i + 1, l.length], acts: [...(i ? [] : [SAY.intro]), ...s.acts.filter(a => a !== SAY.lesson.toStep)] }));

/** All steps from this cube to the end. Each: {stage, round, count, cube (before the movement), after, turn: [movements], title, acts, before, marks (the outlines at its start and its end), close, wait, ...}
 *  intro: a beginner's solve starts with the introduction on a solved puzzle: the pieces and the moves together, with a button to skip it (Boaz, 2026-12-31).
 *  open: {stage, intro}: begin in this stage, with or without its first words (the reader changed the way); mine: what they had in mind then (engine.js). */
export function script(start, way, { from = 'bank', open = null, intro = false } = {}) {
  const steps = [], slow = way === 'beginner', known = new Set(), runs = {}; let cube = start, stage = open ? open.stage : 'start', round = 0, count = null;
  const step = s => {
    const before = cube, turn = s.acts.filter(a => a.move).map(a => a.move);
    turn.forEach(m => { cube = move(cube, m).next; });
    steps.push({ stage, round, count, before: [], marks: [], wait: true, ...s, turn, cube: before, after: cube });
  };
  const orange = place => ({ piece: pieceAt(cube, place), colour: 'orange' }), PLACE = { place: 'DRF', colour: 'cyan' };
  const why = (...l) => (slow ? l.flat().filter(Boolean) : []), once = t => { if (known.has(t)) return []; known.add(t); return why(t); };      // only the beginner hears these; once: only the first time

  if (!open) {
    const taught = intro && slow; if (taught) for (const s of introduction()) steps.push(s);
    const see = cube.open ? look(cube) : look(move(cube, OPEN).next);
    step({ title: { scramble: 'The scrambled cube', hand: 'The cube you entered', photos: 'The cube from your photos' }[from] || 'The cube you chose', acts: [SAY.cube[from] || SAY.cube.bank, SAY.hold(see.U, see.F), ...(taught ? [] : why(SAY.front, SAY.small)), ...why(SAY.plan), SAY.start] }); known.add(SAY.hidden);
    if (!cube.open) { round++; step({ title: 'Half a click', acts: [...why(SAY.nothing), SAY.half, { say: SAY.way, move: OPEN }, ...why(SAY.can)] }); }
    const N = SAY.names;
    round++;
    if (taught) ;      // the introduction said it
    else if (slow) {
      const label = (place, l) => ({ place, label: l }), four = [label('ULF', 'Left'), label('URF', 'Right'), label('DLF', 'Front'), label('ULB', 'Back')], star = { piece: pieceAt(cube, 'F'), colour: 'orange' };
      step({ title: 'Which side is the front?', acts: [SAY.star1, { say: SAY.star2, marks: [star], rest: true }], marks: [star] });
      step({ title: 'Four corners have a name', acts: [N.four, ...'LRFB'.split('').map((k, i) => ({ say: N.where[k], marks: four.slice(0, i + 1) })), N.place], marks: four });
      step({ title: 'The names of the moves', acts: [N.letter, N.clock, N.prime], chart: ['URF', "URF'"] });
      step({ title: 'Capital or small letter', acts: [N.arrow, N.capital, N.small, N.pale], chart: ['URF', 'urf'] });
    } else step({ title: 'The names of the moves', acts: [N.letter, N.clock, N.prime, N.capital, N.small], chart: true });
  }
  /** One stage of the guide, from here to its end: its first words, the answers of the engine as steps (tell), its last words. mine: what a new part has in mind. */
  const go = (name, all, tell, words, last, after) => {
    const here = open?.stage === name ? open : null; stage = name; round++; count = null;
    let mine = here?.mine || null, hit = mine?.done === 4 ? { do: 'done' } : next(name, look(cube), mine);
    if (hit.do === 'done' && !here) { step({ title: STAGES[name][1], acts: [SAY.step[name], SAY.already[name]], intro: true, wait: false }); return true; }
    if ((!here || here.intro) && name === 'corners') {      // a solved cube, white below: only a picture, the reader's cube stays as it is
      const turnedSo = move(move(solved(), OPEN).next, { kind: 'hold', what: 'FD' }).next;
      const M = SAY.map; if (slow) { step({ title: 'A simple cube', acts: [SAY.step.corners, M.two, M.hold], intro: true, simple: { cube: turnedSo, numbers: null } }); const eight = CORNERS.map(c => ({ place: nameOf(c), colour: 'cyan' }));      // the pieces that are like the 2x2 flash while the page says so (#284)
        step({ title: 'The goal of Step 1', acts: [{ say: M.same, marks: eight, flash: 'cyan' }, { say: SAY.goal, marks: [] }, M.twist], intro: true, picture: turnedSo, map: { front: 'R', numbers: null } }); }
      step({ title: 'Which corner comes next?', acts: [...(slow ? [] : [SAY.step.corners]), M.one, M.next, ...why(M.all, M.other, M.other2)], intro: true, simple: { cube: turnedSo, numbers: { DLF: '1', DRF: '2' } } });
    } else if (!here || here.intro) step({ title: STAGES[name][1], acts: [SAY.step[name], ...why(words)], intro: true });
    if ((!here || here.intro) && name === 'stars' && slow) { const marks = signs([...'UDFBRL']); step({ title: 'Is a star in place?', acts: [G.look4, G.whenPlace, G.itsHome, SAY.twisted2, { say: SAY.signs, marks, rest: true }], marks, intro: true }); }
    for (let n = 0; hit.do !== 'done'; n++) {
      if (hit.do === 'none' || n > 60) { round++; step({ title: 'No answer', acts: [SAY.no], end: true, none: true }); return false; }
      tell(hit, mine); mine = hit.mine || null; hit = mine?.done === 4 ? { do: 'done' } : next(name, look(cube), mine);
    }
    if (!here?.end) { round++; count = all; step({ title: STAGES[name][1], acts: [...why(last), SAY.over[name]], over: true, wait: after }); }
    return true;
  };
  if (!open || open.stage === 'corners') { if (!go('corners', 4, corners, [], SAY.four, true)) return steps; }
  if (!go('stars', 6, stars, [SAY.aim, SAY.plan2, G.oneSequence, G.calledSo, SAY.grey], [], false)) return steps;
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
      step({ title: 'y', sequence: ['y'], part: 'Turn left', acts: [{ move: m, say: SAY.left }, ...once(SAY.goes), ...once(SAY.beside)], map: { front: pair[1], numbers: { DLF: `${n}` } }, numbers: sofar(n, 'DRF'), mine: { done: hit.mine.done, turned: false }, wait: slow }); return;
    }
    const c = hit.colour, mark = orange(hit.corner), marks = [PLACE, mark], there = hit.case === 'there', title = `White-${NAMES[c]} corner`, now = { done: hit.mine.done - 1, turned: true }, did = pairAt(cube, 'DLF'), pair = pairAt(cube, hit.corner), n = hit.mine.done, map = { front: pair[0], numbers: { DLF: `${n - 1}`, DRF: `${n}` } }, numbers = { ...sofar(n - 1, 'DLF'), [mark.piece]: `${n}` };
    if (slow) step({ title: 'Which corner is next?', acts: [SAY.colour(...did), { say: SAY.piece(...pair), marks, rest: true }, there ? SAY.there : SAY.come[hit.case]], map, numbers, marks, mine: now });
    if (there) { if (!slow) step({ title, acts: [{ say: SAY.now(c), marks }, SAY.there], map, numbers, marks, mine: now, wait: false }); return; }
    const m = act(hit.acts[0]);
    step({ title: short(m), big: true, colour: c, acts: [...(slow ? [] : [{ say: SAY.now(c), marks }, SAY.come[hit.case]]), { move: m, say: SAY.move[m.what] }, ...once(SAY.twisted)], map, numbers, before: slow ? marks : [], marks, mine: now });
  }
  // ---- Step 2: the first star, the opposite star, the last four. was: what the reader had in mind before this answer
  /** The sign on a star: yes (a green tick, in place), no (a red cross), safe (a lock: it doesn't move). It goes with its star. */
  function sign(badge, places, c = cube) { return places.map(f => { const star = pieceAt(c, f); return { star, badge, ids: `${badge} ${star}` }; }); }
  function inPlace(c = cube) { const see = look(c); return [...'UDFBRL'].filter(f => Object.keys(AFTER).filter(p => p.includes(f)).every(p => [...p].some(x => see[`${p}.${x}`] === see[f]))); }
  function signs(l, c = cube) { const right = inPlace(c); return l.flatMap(f => sign(right.includes(f) ? 'yes' : 'no', [f], c)); }
  function stars(hit, was) {
    const see = look(cube), name = hit.case, at = piece => [...'UDFBRL'].find(f => pieceAt(cube, f) === piece), own = c => [...'UDFBRL'].find(f => see[f] === c), told = was?.first, OPPOSITE = { W: 'Y', Y: 'W', B: 'G', G: 'B', R: 'O', O: 'R' };
    if (hit.first && !told) { round++; count = 1; const c = see[hit.first]; step({ title: 'The first star', acts: [{ say: SAY.firstIs(c), marks: [orange(hit.first), ...sign('yes', [hit.first])], rest: true }, SAY.firstStar], marks: [orange(hit.first), ...sign('yes', [hit.first])], mine: null, wait: slow }); }
    if (hit.safe.length > 1 && !was?.opposite) { round++; count = 2; const f = own(OPPOSITE[see[hit.first]]), marks = [orange(f), ...sign('yes', [hit.first, f])]; step({ title: 'The opposite star', acts: [{ say: SAY.oppositeIs(see[f]), marks, rest: true }], marks, mine: { first: see[hit.first] }, wait: slow }); }
    round++; count = hit.safe.length; const mine = hit.first ? { first: see[hit.first], ...(count > 1 && { opposite: true }) } : null, part = count > 1 ? 'The last four' : count ? 'The opposite star' : 'The first star';
    const [hold] = hit.acts.length === 11 ? [act(hit.acts[0])] : [], run = hit.acts.slice(-10).map(act), held = hold ? move(cube, hold).next : cube, end = run.reduce((c, m) => move(c, m).next, held), done = inPlace(end).length === 6, from = name === 'first-opposite' ? 'F' : 'B', to = from === 'F' ? 'B' : 'U', four = [...'UDFBRL'].filter(f => !hit.safe.slice(0, 2).includes(f));
    const spot = place => ({ place, colour: 'cyan' }), star = { piece: pieceAt(held, from), colour: 'orange' }, colour = look(held)[from], none = name === 'none', safe = sign('safe', hit.safe), pair = none ? [] : [spot(to), star], now = [...pair, ...safe], key = { first: 'B', 'first-opposite': 'F', second: 'D', none: 'LR', last: 'D2' }[name], turnto = hold ? { move: hold, say: SAY.turnto[key] } : SAY.held[key];
    // the three stars that go one place further: the reader's own first, the others with broken arrows, or all of them alike
    const trips = [['B', 'U'], ['U', 'F'], ['F', 'B']].map(([a, b]) => [a, b, a !== from && !done && !none]).sort((a, b) => (b[0] === from) - (a[0] === from)), first = trips.slice(0, 1);
    if (none || name === 'last') {
      const seen = [...safe.slice(0, 2), ...signs(four)], one = none ? null : hit.safe[2];
      step({ title: part, acts: [...(known.has('four') ? [] : [{ say: SAY.last4, marks: safe.slice(0, 2), rest: true }]), { say: none ? SAY.none4 : SAY.one4(see[one]), marks: seen, rest: true }, turnto, ...(none ? [...once(SAY.safe.LR), ...why(SAY.any4)] : [...once(SAY.safe.D2), { say: SAY.back(colour), marks: now, rest: true }, ...once(SAY.other)])], marks: none ? seen : now, flies: none ? undefined : first, mine }); known.add('four');
    } else {
      const small = [hit.star, hit.home].some(f => HIDDEN.includes(f)) ? once(SAY.hidden) : [], before = [spot(hit.home), star];
      step({ title: part, acts: [...(count ? [{ say: SAY.opposite(see[hit.first], colour), marks: [star] }] : [{ say: SAY.noStar, marks: signs([...'UDFBRL']), rest: true }, { say: SAY.star(colour), marks: [star] }]), ...small, { say: SAY.home(colour), marks: before }, ...(name === 'first-opposite' ? [SAY.facing] : [{ say: SAY.goal2, flies: [[hit.star, hit.home]], rest: true }]), turnto, ...(count ? [{ say: SAY.safe.D, marks: now }] : [])], marks: now, flies: first, mine });
    }
    const alone = held === cube ? cube : held, three = sign('safe', ['L', 'R', 'D'], alone), tell = none ? [{ say: SAY.trip.all, flies: trips }, SAY.after4] : [{ say: SAY.trip[from], flies: first }, { say: SAY.along[done ? 'home' : 'on'], flies: trips }];
    if (slow) step({ title: 'What the star moves do', part, acts: [SAY.three, ...tell, ...(known.has('safe') ? [] : [{ say: SAY.safe.all, marks: [...pair, ...three], rest: true }]), ...once(SAY.stay)], before: none ? safe : now, marks: known.has('safe') ? (none ? safe : now) : [...pair, ...three], flies: trips, mine }); known.add('safe');
    const names = run.map(m => (m.kind === 'hold' ? 'y2' : short(m))), good = none ? signs(['U', 'F', 'B', 'D'], end) : [...pair, ...sign('yes', done ? [...'UDFBRL'] : [to], end)], says = done ? SAY.six : none ? SAY.now4 : SAY.inPlace(colour);
    step({ title: names[0], sequence: names, part, acts: [...(slow ? [{ say: SAY.ten, flies: trips, rest: true }] : tell), ...run.map(m => ({ move: m, say: m.kind === 'hold' ? SAY.names.y2 : SAY.go[m.what] })), { say: says, marks: good, rest: true }, ...(name.startsWith('first') ? [SAY.firstStar] : [])], before: none ? safe : now, marks: good, inSight: true, wait: slow, mine });      // the locks stay on their stars while they turn (#276)
  }
  // ---- Step 3: one answer of the engine: a leaf from the source (Right) to the target (Front), a wrong leaf from the target to the source, or at the end the three leaves of a corner one place round; only the half round Back turns
  function leaves(hit) {
    const A = SAY.leaf, L = { store: A.fetch, away: A.away, round: A.round }[hit.case], see = look(cube), was = rightLeaves(see).length, moves = hit.acts.map(a => ({ ...a, m: act(a) })), hold = moves.find(a => a.hold)?.m, turns = moves.filter(a => !a.hold), round3 = hit.case === 'round', away = hit.case === 'away';
    const by = l => [...l].sort((a, b) => 'WYBGRO'.indexOf(a) - 'WYBGRO'.indexOf(b)), at = (place, colour) => ({ piece: pieceAt(cube, place), colour }), target = { place: hit.corner, colour: 'cyan' }, spot = place => ({ place, colour: 'cyan' });
    const [off, to] = round3 ? [] : away ? [`${hit.corner}:${hit.place}`, `${hit.source}:${hit.leaf}`] : [`${hit.source}:${hit.leaf}`, `${hit.corner}:${hit.place}`], mine = round3 ? [...hit.corner].map(f => at(`${hit.corner}:${f}`, 'orange')) : [at(off, 'orange')], room = round3 ? [] : [at(to, 'cyan')], seen = [...room, ...mine];
    const names = by([...hit.corner].map(f => see[`${hit.corner}.${f}`])), two = round3 ? null : by([...see[off]]); round++; count = was; const nth = (runs[hit.case] = (runs[hit.case] || 0) + 1), long = slow && nth === 1;      // the reasons: only for the beginner's first one of each kind
    const all = (c, l) => l.reduce((o, m) => move(o, m).next, c), start = hold ? all(cube, [hold]) : cube, after = all(start, turns.map(a => a.m)), flies = round3 ? mine.map(m => [m.piece, pieceAt(start, leafPlace(after, m.piece))]) : [[mine[0].piece, room[0].piece]];
    const corners3 = [hit.source, hit.corner, hit.store], where = q => (q.startsWith('leaf') ? leafPlace(cube, q).split(':')[0] : nameOf(cap(cube.pose[q], q))), good = rightLeaves(see), finished = CORNERS.map(nameOf).filter(c => [...c].every(f => good.includes(`${c}:${f}`)));      // what is finished keeps its colours in all that comes after (Boaz, 2026-12-30)
    const near = new Set(Object.keys(cube.pose).filter(q => !q.startsWith('leaf') || corners3.includes(where(q)) || finished.includes(where(q)))), colour3 = q => near.has(q), title = round3 ? 'The last corner: wrong order' : `${Big(NAMES[two[0]])}-${NAMES[two[1]]} leaf`;
    const nr = hit.first ? 1 : 2, four = round3 ? undefined : `Part ${nr} of 2: the ${nr === 1 ? 'first' : 'last'} four corners`, line = round3 ? title : `Part ${nr} of 2 · ${title}`;      // which four it is on, on every page; at the very end a corner of either four can wait
    if (slow && !round3 && !known.has(A.shape)) { const l = [{ place: 'DLF', label: 'Front' }, { place: 'URF', label: 'Right' }]; known.add(A.shape); step({ title: 'The target and the source', acts: [{ say: A.work, marks: [l[0]] }, { say: A.store, marks: l }, A.shape], part: four, marks: l, colour3 }); }
    const base = hit.mine.base, unfinished = CORNERS.map(nameOf).some(c => [...c].some(f => see[f] === base) && !finished.includes(c)), now4 = (key, t) => { if (known.has(key)) return []; known.add(key); return [t]; };      // both ways say it, once; not when the reader comes back in the middle of the last four: the first four are at the back already. A corner of the first four can wait with its own leaves in the wrong order
    const order = round3 ? once(L.end) : hit.first ? now4('first4', A.first4) : see.B === base ? [] : now4('last4', unfinished ? A.wait4 : A.last4), holds = round3 ? [L.hold, L.held] : [away ? A.hold : hit.corner === 'DLF' ? A.tilt : A.both, A.held], first3 = hold ? [{ move: hold, say: holds[0] }] : known.has(hit.corner + hit.mine.corner) ? [] : [holds[1]]; known.add(hit.corner + hit.mine.corner);
    step({ title: round3 ? title : 'Which leaf?', part: four, acts: [...order, { say: A.corner(...names), marks: [target] }, ...first3, ...(round3 || away ? [] : [A.needs(...two)]), { say: L.there, marks: seen }, { say: L.goal, flies, rest: true }, ...once(SAY.hidden)], marks: seen, flies, colour3, wait: true });
    const way = m => (m.what.endsWith("'") ? "'" : ''), said = a => { const w = L[a.say === 'between' ? 'twist' : a.say]; return typeof w === 'function' ? w(round3 ? way(a.m) : short(a.m)) : w; };
    if (long) step({ title: 'What the moves do', part: line, acts: [...(round3 ? [L.why, L.against[hit.clockwise ? 1 : 0]] : L.why).map(say => ({ say, flies }))], before: seen, marks: seen, flies, colour3 });
    const goal = round3 ? [] : [spot(leafPlace(after, mine[0].piece))], end = rightLeaves(look(after)).length - was, marksOf = a => (round3 ? mine : ['in', 'out', 'Up'].includes(a.say) ? [...(a.say === 'Up' ? goal : []), ...mine] : seen);
    step({ title: called3(turns[0]), sequence: turns.map(called3), arrows: true, part: line, acts: [{ say: round3 ? A.all : turns.length > 3 ? A.five : A.same, flies, rest: true }, ...turns.map(a => ({ move: a.m, say: said(a), marks: marksOf(a) })), round3 || away ? L.home : A.home(...two), ...(!round3 && !away && end > 1 ? [A.more[end - 1]] : end < (away ? 0 : 1) ? [A.left] : [])], before: seen, marks: round3 ? mine : [...goal, ...mine], colour3, inSight: true, wait: slow });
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
  for (let i = at; i >= 0 && steps[i].stage !== 'intro'; i--) for (let done = steps[i].turn.length; done >= 0; done--) {
    let on = { step: i, done };
    const cube = steps[i].turn.slice(0, done).reduce((c, m) => move(c, m).next, steps[i].cube), last = out[out.length - 1];
    if (last && last.cube.moves.length === cube.moves.length && last.cube.open === cube.open && last.cube.whole.every((v, k) => v === cube.whole[k])) { out.pop(); if (last.on.done === steps[last.on.step].turn.length) on = last.on; }      // the same look: the earlier step has the movement that led to it, but nobody reads the pages between again
    out.push({ step: i, done, cube, on });
  }
  return out;
}
