// Step 6 for the reader: what engine6.js says, as steps in the form that guide.js explains. Every sentence is in SAY6. The form is that of guide5.js.
// pale: 'side' (6a), 'white' (6b): the squares that this part doesn't look at yet. In 6c every square has its colour.
import { next as ask } from './engine6.js';
import { kind, moved, pieceOf } from './cube.js';
import { NAMES } from './assemble.js';
import { SAY34, SAY_Y } from './guide34.js';
import { SAY5, solved5 } from './guide5.js';
import { LAST } from './layers.js';

const COUNT = ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight'], LEFT = ['', 'One place is', 'Two places are', 'Three places are', 'Four places are', 'Five places are'];
export const SAY6 = {
  small6: 'The big 3x3 is solved. Only small pieces are left.',
  pale6: "The pale squares don't matter now.",
  part6: { side: 'First the side edges.', white: 'Now the white edges.', centres: 'Now the last centres.' },
  goal6: { side: 'In each side edge, the upper half must match the rest.', white: 'In each white edge, the two halves next to the middle must match it.', centres: 'We fill one side face after the other, with pieces from the top.' },
  more6: { centres: ['Two kinds of pieces: beside the centre, and at its corners.', 'A piece keeps its kind.'] },
  again6: { side: 'So the side edges once more.', white: 'And the white edges once more.' },
  turnU: { U: 'Turn U: the top layer.', U2: 'Turn U2: the top layer, twice.', "U'": "Turn U': the top layer, the other way." },
  little: 'A small letter turns only one layer: f is the one behind F.',
  slice: { E: 'E is the middle layer that lies flat. It turns like D.', S: 'S is the middle layer behind f. It turns like F.' },
  // 6a
  seekHalf: 'We look for a half on top with no white.',
  half: (a, b) => `Now the ${a} and ${b} half, highlighted in pink.`,
  above6: 'Turn U until its side colour fits the centre below.',
  front6: 'That face must be in front.',
  goes6: { F25: 'Its top colour fits the right centre: it goes to the right.', F21: 'Its top colour fits the left centre: it goes to the left.' },
  stuck6: 'Every half on top has white. So one is stuck in a wrong place.',
  line6: `Turn U until the ${LAST}, fits.`,
  // 6b
  // 6b has two parts, as in the guide (#86)
  half1: 'Part 1: the front and back edges.', half2: 'Part 2: the left and right edges.', now2: 'Now they are in front and at the back.', done1: 'Part 1 is done already: two edges are right.',
  store: 'The left and the right edge are the store.',
  inBack: 'It belongs to the back edge.',
  from: { L: 'It is in the left edge.', R: 'It is in the right edge.', F: 'It is in the front edge, in the wrong half.', B: 'It is in the back edge.' },
  way6: { U: 'Its white square is on top.', side: 'Its white square is on the side.' },
  empty6: 'The store has no half for these two edges.',
  push: 'These moves push a wrong half out to the store.',
  lastEdges: 'Only two edges are left: one in front, one at the back.',
  goodBack: 'A half that is home must be at the back.',
  setup: 'First three moves to prepare.', known6: 'Now the moves that bring it home.', undo6: 'And three moves to put it back.',
  four: 'All four halves are wrong. We do the moves once, then some are home.',
  parity: 'The two halves highlighted in pink are swapped. This is called parity.',
  fault: "It isn't your mistake. It happens on about half of all cubes.",
  turn_u: 'Turn u: only the layer below the top, like U.',
  // 6c
  face6: colour => `Now the ${colour} face.`,
  missing: n => `${LEFT[n]} still wrong, highlighted in cyan.`,
  piece6: colour => `This ${colour} piece goes to the cyan place.`,
  bring6: 'Turn U to bring it above its place.',
  topLater: "The top doesn't have to fit now.",
  noneTop: colour => `No ${colour} piece of this kind is on top.`,
  elsewhere: 'There is one on another side face.',
  up6: 'These moves bring it to the top.',
  back6: colour => `Back to the ${colour} face.`,
  end6: 'All side faces are done. Turn U until the top fits.',
};
const NAME = { side: 'The side edges', white: 'The white edges', centres: 'The last centres' };
const TURN = (layer, n) => [[], [layer], [layer + '2'], [layer + "'"]][n], after = (id, moves) => moves.reduce(moved, id), sides = [...'FRBL'];
/** The top edge halves: their square on top, and the one on the side */
const WHITE = ['U54 F14', 'U52 F12', 'U14 B12', 'U12 B14', 'U41 L14', 'U21 L12', 'U45 R12', 'U25 R14'], SIDE = ['F25', 'R25', 'B25', 'L25'], SPOTS = ['22', '23', '24', '32', '34'];
const other = id => pieceOf(id).find(x => x !== id);

export const solved = cube => Object.keys(cube.colours).every(id => cube.colours[id] === cube.colours[id[0] + '33']);
/** Is the big 3x3 solved, up to turns of the white layer? Then only step 6 is left. */
export const only6 = cube => ['', 'D', 'D2', "D'"].some(m => solved5(cube.copy().turn(cube.colours.U33 === 'W' ? m.replace('D', 'U') : m)));
/** What a reader sees: the colours after some turns y and U */
const eyes = cube => { const seen = {}; return (side, u) => { const k = side * 4 + u; if (!seen[k]) seen[k] = cube.copy().turn([...TURN('y', side), ...TURN('U', u)].join(' ')).colours; return id => seen[k][id]; }; };
/** Do the rules lead to the end? Not when a square is wrong. */
function fitsTogether(start, rules) {
  const cube = start.copy();
  for (let n = 0, mine = null; n < 300; n++) { const hit = ask(rules, eyes(cube), mine); if (hit.do === 'none') return false; if (hit.do === 'done') return solved(cube); mine = hit.piece || hit.face; cube.turn(hit.do === 'case' ? hit.case.moves : hit.moves.join(' ')); }
  return false;
}
/** Is this square pale in 6a or 6b? tiles: the squares that are part of a long tile (they are home) */
export function pale6(cube, id, pale, tiles) {
  const k = kind(id);
  if (tiles[id] || !['wing', 'x', 't'].includes(k) || cube.colours[id] === 'Y') return false;
  return k !== 'wing' || pale === 'side' && pieceOf(id).some(x => cube.colours[x] === 'W');
}

/** The steps of step 6. ctx: as for part() in guide34.js. True when the cube is solved. */
export function part6({ cube, step: add, next, slow, later, known }) {
  const S = SAY6, rules = later[6], colour = id => cube.colours[id], centre = f => cube.colours[f + '33'];
  const orange = ids => ids.map(place => ({ place, colour: 'orange' })), cyan = ids => ids.map(place => ({ place, colour: 'cyan' })), ride = (marks, moves) => marks.map(m => ({ ...m, place: after(m.place, moves) }));
  const why = (...l) => (slow() ? l.flat().filter(Boolean) : []), once = t => { if (!t || known.has(t)) return []; known.add(t); return why(t); }, legend = { text: 'Pink: the piece. Cyan: where it goes.' };
  const back = (id, side) => after(id, TURN('y', (4 - (side || 0)) % 4)), road = (at, to) => [...(to ? cyan([to]) : []), ...orange([at])];
  let part = null, pale = 'side', rounds = 0, half = 0;      // half: which part of 6b
  const step = s => add({ part: 6, pale, ...s, place: { part: 6, stage: part, ...(part === 'white' && half ? { half } : {}), ...s.place } });
  const whole = (moves, marks) => moves.map(move => ({ move, say: SAY_Y[move], along: marks }));
  /** Turns of the whole cube, or of the white layer. words: why. */
  const turn = (words, moves, marks, more = {}) => step({ title: `Turn ${moves.join(' ')}`, acts: [...words, ...moves.map(move => ({ move, say: move[0] === 'y' ? SAY_Y[move] : words.length ? `${move}.` : S.turnU[move], along: marks }))], before: marks, marks: ride(marks, moves), wait: slow(), ...more });
  /** The moves of a case, one part after the other. words[k]: before its part k. A row that comes for the first time: one move at a time. */
  function play(id, parts, words, marks, tail = [], more = {}) {
    parts.forEach((moves, k) => {
      const row = moves.join(' '), last = k === parts.length - 1, fresh = slow() && moves.length > 1 && !known.has(row), at = moves.reduce((l, m) => [...l, ride(l[l.length - 1], [m])], [marks]), done = last ? tail : [];
      const notes = [...(moves.some(m => /^[fbrlu]/.test(m)) ? once(S.little) : []), ...moves.flatMap(m => once(S.slice[m[0]]))], say = [...(words[k] || []), ...notes];
      const base = { big: true, place: { id }, sequence: moves, lines: parts.length > 1 ? [{ text: `Part ${k + 1} of ${parts.length}` }] : more.lines || [], more: k > 0 }, go = (m, i) => ({ move: m, say: `${m}.`, along: at[i] });
      known.add(row);
      if (fresh) moves.forEach((m, i) => step({ ...base, title: m, at: i, acts: [...(i ? [] : [...say, ...(more.start === false ? [] : ['Now do the moves.'])]), go(m, i), ...(i === moves.length - 1 ? done : [])], before: at[i], marks: at[i + 1] }));
      else step({ ...base, title: row, together: true, acts: [...say, ...moves.map(go), ...done], before: at[0], marks: at[moves.length], wait: slow() || last });
      marks = at[moves.length];
    });
  }

  next();
  step({ opens: 6, title: 'Step 6', acts: [SAY34.part[6], S.small6, ...why(S.pale6)], place: { stage: null } });
  if (!fitsTogether(cube, rules)) { step({ title: 'Some squares are not right', acts: [SAY5.odd], lines: [{ ok: false, text: 'Put the colours right, or take new photos.' }], end: true, mend: true }); return false; }
  for (let hit, mine = null, last = {}; ; last = hit, mine = hit.piece || hit.face || null) {
    hit = ask(rules, eyes(cube), mine);
    if (hit.do === 'done') return true;
    if (hit.over) { step({ opens: 6, title: 'Turn z2', acts: [{ move: 'z2', say: SAY5.z2, along: [] }, SAY5.white], place: { stage: null } }); continue; }
    if (hit.line) { turn(why(hit.part === 'centres' ? S.end6 : S.line6), hit.moves, []); continue; }
    if (hit.part !== part) {
      part = hit.part; pale = part === 'centres' ? null : part; next();
      const again = known.has(part), here = { side: SIDE.filter(id => [id, other(id)].every(x => colour(x) === centre(x[0]))), white: WHITE.flatMap(p => p.split(' ').slice(0, 1)).filter(id => [id, other(id)].every(x => colour(x) === centre(x[0]))), centres: [] }[part];
      half = part !== 'white' || hit.last || hit.kind === 'swapped' ? 0 : 1;
      const two = part !== 'white' ? [] : half ? [S.half1, ...(again ? [] : why(S.store))] : hit.last ? [S.done1] : [];
      step({ title: half ? 'White edges: front and back' : NAME[part], acts: again ? [S.again6[part], ...two] : [S.part6[part], ...why(S.goal6[part], S.more6[part]), ...two], marks: orange([]), lines: here.length ? [{ ok: true, text: `${COUNT[here.length]} of ${part === 'side' ? 'four' : 'eight'} in place already` }] : [], wait: slow() });
      known.add(part); last = {};
    }
    ({ side, white, centres })[part](hit, last, mine);
  }

  /** 6a: a half on top with no white, U, the face in front, the case. */
  function side(hit, last, mine) {
    const at = back(hit.at, hit.side), words = [];
    if (hit.kind === 'out' || hit.out) {
      if (!last.out) { next(); words.push(S.stuck6, ...why(SAY5.stuckFront)); }
      if (hit.do === 'hold') return turn(words, hit.moves, orange([at]), { title: 'A stuck half' });
      return play(hit.case.id, [hit.case.moves.split(' ')], [[...words, ...why(SAY5.lift)]], orange([hit.at]));
    }
    const c = colour(at), f = sides.find(x => centre(x) === c), top = colour(other(at)), right = sides[(sides.indexOf(f) + 1) % 4], to = f + (centre(right) === top ? '25' : '21'), marks = road(at, to);
    if (hit.piece !== mine) { next(); rounds++; step({ title: `The ${NAMES[c]}-${NAMES[top]} half`, acts: [...once(S.seekHalf), { say: S.half(NAMES[c], NAMES[top]), marks, rest: true }], marks, lines: [legend], wait: false }); }
    if (hit.do === 'set') return turn(why(S.above6), hit.moves, marks, { lines: [legend], wait: slow() && rounds < 3, marks: [...cyan([to]), ...orange([after(at, hit.moves)])], acts: [...why(S.above6), ...hit.moves.map(move => ({ move, say: slow() ? `${move}.` : S.turnU[move], along: orange([at]) }))] });
    if (hit.do === 'hold') return turn(why(S.front6), hit.moves, marks, { lines: [legend], wait: slow() && rounds < 3 });
    return play(hit.case.id, [hit.case.moves.split(' ')], [why(S.goes6[hit.to])], orange([hit.at]), why(SAY5.home));
  }

  /** 6b: the front and the back edge from the store, then the last two; parity. */
  function white(hit, last) {
    if (hit.kind === 'swapped') { next(); return step({ title: 'Two halves are swapped', acts: [{ say: S.parity, marks: orange(hit.at), rest: true }, ...why(S.fault), { move: 'u', say: S.turn_u, along: orange(hit.at) }], marks: orange(hit.at), place: { id: hit.case.id } }); }
    if (hit.last && half !== 2) { half = 2; if (hit.do !== 'hold' || hit.at) { next(); step({ title: 'The last two edges', acts: [S.lastEdges], wait: false }); } }
    if (hit.last && hit.do === 'hold' && !hit.at) { next(); return turn([], hit.moves, [], { title: 'White edges: left and right', acts: [S.half2, ...whole(hit.moves, []), S.now2] }); }
    const at = back(hit.at, hit.side), to = hit.to && back(hit.to, hit.side), out = hit.out || hit.kind === 'out', marks = out ? orange([at]) : road(at, to), first = last.do !== 'hold' || !last.at;
    const words = [];
    if (first) {
      next();
      if (out) words.push(hit.last ? S.four : S.empty6);
      else { const c = [at, other(at)].map(colour).find(x => x !== 'W'); step({ title: `The white-${NAMES[c]} half`, acts: [{ say: S.half('white', NAMES[c]), marks, rest: true }], marks, lines: [legend], wait: false }); }
    }
    if (hit.do === 'hold') return turn([...words, ...(out ? [] : why(hit.last ? S.goodBack : S.inBack))], hit.moves, marks, { lines: out ? [] : [legend], wait: slow() });
    if (out && !hit.last) words.push(...why(S.push));
    if (!out) words.push(...why(S.from[other(hit.at)[0]], S.way6[colour(hit.at) === 'W' ? 'U' : 'side']));
    const l = hit.case.moves.split(' '), parts = hit.last ? [l.slice(0, 3), l.slice(3, -3), l.slice(-3)] : [l];
    play(hit.case.id, parts, hit.last ? [[...words, ...why(S.setup)], why(S.known6), why(S.undo6)] : [words], orange([hit.at]), out ? [] : why(SAY5.home), { start: !hit.last, lines: [{ ok: true, text: hit.case.title }] });
  }

  /** 6c: one side face after the other, from the top. */
  function centres(hit, last, mine) {
    const name = NAMES[hit.face];
    if (hit.face !== mine) {
      next();
      const f = sides.find(x => centre(x) === hit.face), wrong = SPOTS.map(k => f + k).filter(id => colour(id) !== hit.face), marks = cyan(wrong), hold = hit.do === 'hold' && !hit.fetch ? hit.moves : [];
      step({ title: `The ${name} face`, acts: [S.face6(name), ...whole(hold, []), { say: S.missing(wrong.length), marks: ride(marks, hold), rest: true }], marks: ride(marks, hold), wait: slow() });
      if (hold.length) return;
    }
    if (hit.do === 'hold' && !hit.fetch) return turn([S.back6(name)], hit.moves, [], { wait: false });
    const at = hit.do === 'set' ? after(hit.at, [hit.moves[0], hit.moves[0], hit.moves[0]]) : back(hit.at, hit.side);      // the solution names the place after U; three times more is one back: where the piece is now
    if (hit.fetch) {
      const words = last.fetch ? [] : [S.noneTop(name), { say: S.elsewhere, marks: orange([at]), rest: true }];
      if (words.length) next();
      if (hit.do === 'hold') return turn(words, hit.moves, orange([at]), { title: 'None on top', acts: [...words, ...whole(hit.moves, orange([at]))], before: [], wait: slow() });
      return play(hit.case.id, [hit.case.moves.split(' ')], [[...words, ...why(S.up6)]], orange([hit.at]));
    }
    const marks = road(at, hit.to), row = hit.case.moves, told = known.has(row), words = { say: S.piece6(name), marks };
    if (last.do !== 'set') next();
    if (hit.do === 'set') return step({ title: `Turn ${hit.moves.join(' ')}`, acts: [words, ...why(!told && S.bring6), ...hit.moves.map(move => ({ move, say: slow() && !told ? `${move}.` : S.turnU[move], along: orange([at]) })), ...once(S.topLater)], marks: [...cyan([hit.to]), ...orange([after(at, hit.moves)])], lines: [legend], wait: slow() && !told });
    if (last.do !== 'set') step({ title: `The ${name} face`, acts: [words], marks, lines: [legend], wait: false });
    play(hit.case.id, [row.split(' ')], [[]], orange([hit.at]), told ? [] : why(SAY5.home));
  }
}
