// Step 5 for the reader: what engine5.js says, as steps in the form that guide.js explains. Every sentence is in SAY5. (After apps/beginner-3x3/src/guide.js; many sentences are the same.)
// pale: which squares have their full colour, beside the long tiles and the yellow side, which are finished; the others are pale: 'all' = the nine of each face; 'middle', 'up', 'sides' = of these only the ones that this part looks at.
// before: the outlines at the start of a step. "learn": with the reasons; all moves of a row are on one page, after the words and the arrows that say what they will do (#259). "quick": what to do.
import { STAGES, next as ask } from './engine5.js';
import { big, moved, pieceOf, spot } from './cube.js';
import { simple } from './page.js';
import { NAMES } from './assemble.js';
import { SAY34, SAY_Y, signed } from './guide34.js';
import { LAST, SECOND } from './layers.js';

const NOW = 'Now do the moves.', ORDER = 'BRGO', NUMBER = ['', 'One edge is', 'Two edges are', 'Three edges are'];
export const SAY5 = {
  // steps 1 and 5 open with the 3x3: its squares flash in cyan while the first sentence is said (#93)
  in3: { 1: 'This cube has a 3x3: the corners, edge middles and centres.', 5: 'Back to the 3x3: the corners, the edge middles and the centres.' },
  moves3: 'We do the moves of the 3x3, but each turn takes two layers.',
  wide: 'R becomes Rw, U becomes Uw.',
  pale: "The pale squares don't matter now. They just turn along.",
  // the opening: what is done of the 3x3 and what is left, each part lit up while it is said (#80)
  first5: 'The first layer is done: the yellow one.',
  second5: { left: `Still to do: the ${SECOND}, four edges.`, done: `The ${SECOND} is done too.` },
  cross5: { left: `Still to do: the ${LAST}. First its cross.`, done: 'The white cross is done too.' },
  corners5: { left: 'And then its corners.', only: 'Still to do: the white corners.' },
  z2: 'Turn the whole cube over, z2: like a steering wheel.',
  white: 'White is on top now.',
  stage: { middle: `Now the ${SECOND}.`, up: 'Now a white cross on top.', sides: 'Now the side colours of the white cross.', places: 'Now the white corners go to their places.', twist: 'Now we turn the white corners.' },
  aim: { middle: 'Four edges go between the side centres: the ones with no white.', sides: 'The goal: each edge of the cross also fits the centre below it.', places: 'The goal: each corner is between the centres of its three colours.', twist: 'The goal: every corner shows white on top.' },
  turned: 'It may still be turned.',
  already: { middle: `The ${SECOND} is done already.`, up: 'The white cross is there already.', sides: 'The side colours fit already.', places: 'The corners are in their places already.', twist: 'The corners are right already.' },
  finished: { middle: 'The first two layers are done.', up: 'The white cross is there.', sides: 'The white cross is done.', places: 'All four corners are in their places.' },
  some: n => `${NUMBER[n]} in place already.`,
  // the middle layer
  seek: 'We look for an edge on top with no white.',
  edge: (a, b) => `Now the ${a} and ${b} edge, highlighted in pink.`,
  centre: colour => `Its side colour is ${colour}: the ${colour} centre must be in front.`,
  above: 'Turn Uw until it is above that centre.',
  goes: { FR: 'Its top colour fits the right centre: it goes down to the right.', FL: 'Its top colour fits the left centre: it goes down to the left.' },
  home: 'Good, it is in its place.',
  stuck: 'Every edge on top has white. So one is stuck in a wrong place.',
  stuckFront: 'It must be at the front, on the right.',
  lift: 'These moves lift it to the top.',
  // the white cross
  only4: 'Look only at the four edges on top. How many show white?',
  shape: { dot: 'None: only a dot.', L: 'Two, next to each other: an L.', line: 'Two, opposite each other: a line.' },
  hold4: { L: 'Turn Uw until the L is at the left and at the back.', line: 'Turn Uw, so that the line goes from left to right.' },
  makes: { dot: 'The same moves make an L of the dot.', L: 'The same moves make a line of the L.', line: 'The same moves make the cross of the line.' },
  makesFirst: { dot: 'These moves make an L of the dot.', L: 'These moves make a line of the L.', line: 'These moves make the cross of the line.' },
  cross: 'These moves make the cross.',
  right4: 'Turn Uw until the right edge fits the right centre.',
  backLeft: 'The edge for the back, highlighted in pink, is on the left.',
  backFront: 'The edge for the back, highlighted in pink, is in front.',
  lastTwo: 'The right and the back fit. The left and the front must be swapped.',
  swap: 'This is the swap: the left and the front edge change places.',
  sameSwap: 'It is the same swap: the left and the front edge change places.',
  swapReady: 'We turn the top, so that the two edges are in front and on the left.',
  swapBack: 'Turn Uw back.',
  // the corners
  one: 'The corner highlighted in pink is already in its place.',
  none5: 'No corner is in its place. We do the moves once, then one is.',
  stay5: 'It must be at the front, on the right. There it stays.',
  round: 'The moves take the other three corners one place further.',
  roundAgain: 'They are not in their places yet. The same moves once more.',
  noTurn: colour => `From now on, don't turn the whole cube. The ${colour} face stays in front.`,
  broken: 'While we do this, the yellow side looks broken.',
  keep: 'Keep going: it comes back at the end.',
  find: "Turn Uw' until a corner without white on top is at the front, on the right.",
  find1: "White is on top now. Turn Uw' to bring the next corner.",
  times: { 2: 'White is on the right. Do the four moves two times.', 4: 'White is in front. Do the four moves four times.' },
  faces: 'Every corner shows white on top. Turn Uw until the faces fit.',
  odd: "These corners and edges don't fit together. Press Put the colours right.",
};
const NAME = { middle: 'The second layer', up: 'The white cross', sides: 'The side colours', places: 'Corners to their places', twist: 'Turn the corners' };
const eyes = cube => (at, face) => cube.colours[spot(at, face)], after = (at, moves) => moves.reduce(moved, at);

/** Is the big 3x3 solved, with any side on top? */
export const solved5 = cube => Object.keys(cube.colours).every(id => !big(id) || cube.colours[id] === cube.colours[id[0] + '33']);
/** Can it be solved at all? A wrong square, or a piece that was put in wrongly: then the rules don't lead to the end. */
function fitsTogether(start, rules) {
  const cube = start.copy();
  for (const stage of STAGES) for (let n = 0, mine = null; ; n++) { const hit = ask(stage, rules, eyes(cube), mine); if (hit.do === 'done') break; if (hit.do === 'none' || n > 60) return false; mine = hit.piece; cube.turn(hit.moves.join(' ')); }
  return solved5(cube);
}
/** The parts of the 3x3, by the faces that a place is on (the colours of their centres): the place lights up, whatever stands there. */
const LIT = { first: f => f.includes('Y'), edges1: f => f.length < 3 && f.includes('Y'), corners1: f => f.length === 3 && f.includes('Y'), second: f => f.length === 2 && !f.includes('Y') && !f.includes('W'), cross: f => f.length < 3 && f.includes('W'), corners: f => f.length === 3 && f.includes('W') };
/** The opening of steps 1 and 5: where the 3x3 is, and that R becomes Rw. more: what is said between the two. */
export const open3 = (cube, n, slow, more = []) => [{ say: SAY5.in3[n], flash: Object.keys(cube.colours).filter(big).map(place => ({ place, colour: 'cyan', only: true })) }, ...(slow ? [SAY5.pale, ...more, { say: SAY5.moves3, lit: n === 1 ? 'all1' : 'all' }] : []), SAY5.wide];
/** Is this square pale in a step with `pale`? long: the squares of the long tiles. In step 5 they and the yellow side are finished: they keep their colours (#232); in step 1 ('all1', 'cross1', 'corners1') nothing is yet. */
export function isPale(cube, id, pale, long) {
  if (!pale) return false;
  if (!big(id)) return /1$|^lit-/.test(pale) || !(long[id] || pieceOf(id).some(x => cube.colours[x] === 'Y'));
  if (pale === 'all1') return false;
  if (pale.startsWith('lit-')) return !LIT[pale.slice(4)](pieceOf(id).map(x => cube.colours[x[0] + '33']));
  if (/1$/.test(pale)) { const p = pieceOf(id); return p.length > 1 && !(p.length === (pale === 'cross1' ? 2 : 3) && p.some(x => cube.colours[x] === 'Y') || pale === 'corners1' && p.some(x => cube.colours[x] === 'Y')); }      // step 1: guide1.js
  const piece = pieceOf(id), white = piece.some(x => cube.colours[x] === 'W');
  if (piece.length === 1 || pale === 'all' || !white) return false;
  return !(piece.length === 2 && (pale === 'sides' || pale === 'up' && cube.colours[id] === 'W'));
}

/** The steps of step 5. ctx: as for part() in guide34.js. True when the big 3x3 is solved. */
export function part5({ cube, step: add, next, slow, later, known }) {
  const S = SAY5, all = later[5].cases, few = simple(all), rules = () => (slow() ? few : all), see = eyes(cube);
  const square = at => spot(at, at[0]), orange = ats => ats.map(at => ({ place: square(at), colour: 'orange' })), cyan = at => ({ place: square(at), colour: 'cyan' }), stays = marks => marks.map(m => (m.colour === 'cyan' ? { ...m, stays: true } : m)), road = (at, to) => [...(to && to !== at ? [cyan(to)] : []), ...orange([at])];
  const why = (...l) => (slow() ? l.flat().filter(Boolean) : []), once = t => { if (known.has(t)) return []; known.add(t); return why(t); };
  const carry = (marks, moves) => marks.map(m => (m.colour === 'cyan' ? m : { ...m, place: after(m.place, moves) }));      // a cyan place: slot.js says where it goes
  const ride = (marks, moves) => marks.map(m => ({ ...m, place: after(m.place, moves) })), legend = { text: 'Pink: the piece. Cyan: where it goes.' };
  let stage = 'all', pale = 'all';
  const step = s => add({ part: 5, pale, ...s, place: { part: 5, stage: stage === 'all' ? null : stage, ...s.place } });
  /** Turns of the whole cube: the outlines go with it. */
  const whole = (moves, marks) => moves.map(move => ({ move, say: move === 'z2' ? S.z2 : SAY_Y[move], along: marks }));
  /** The arrows of this step are those of the 3x3 app (arrows.js, #81). For turns that only bring something to where it must be: from the orange piece to where it goes. Of two, the one that ends on the left. */
  const way1 = (marks, moves) => { const l = marks.filter(m => m.colour === 'orange'), m = l.find(m => pieceOf(after(m.place, moves)).includes(spot('UL', 'U'))) || l[0]; return m && [['turn', moves[0], pieceOf(m.place).find(id => id[0] !== 'U') || m.place, ...(moves.length > 1 ? [moves.length] : [])]]; };
  /** The words and the turns, with the arrows at the last of the words, or at the first turn. */
  const showing = (words, turns, arrows = []) => { const all = [...words, ...turns], i = arrows.length && words.length ? words.length - 1 : words.length; all[i] = { ...(typeof all[i] === 'string' ? { say: all[i] } : all[i]), arrows }; return all; };
  /** A turn that brings something to where it must be, with an arrow that shows the way: of a pink piece, or of the one in `from`. */
  const set = (words, moves, marks, more = {}, from = marks) => { let at = marks; const turns = moves.map(move => { const along = at; at = carry(at, [move]); return { move, say: `${move}.`, along }; }); step({ title: moves.join(' '), big: true, sequence: moves, together: true, place: { id: 'set' }, acts: showing(words, turns, way1(from, moves) || []), before: marks, marks: at, wait: slow(), ...more }); };
  /** A case, one part after the other ("Uw'", the swap, "Uw"). words[k]: before its part k. marks: the outlines at the start; the orange ones go with their pieces, and also[k] are orange only in part k. arrows[k]: what this part does. */
  function play(id, parts, words, marks, { tail = null, arrows = [], also = [] } = {}) {
    parts.forEach((moves, k) => {
      const more = (also[k] || []).filter(m => !marks.some(o => o.colour === m.colour && pieceOf(o.place).includes(m.place))), extra = !k || also[k - 1] || more.length;
      const row = moves.join(' '), last = k === parts.length - 1, fresh = slow() && moves.length > 1 && !known.has(row), at = moves.reduce((l, m) => [...l, carry(l[l.length - 1], [m])], [[...marks, ...more]]), done = why(last && tail);
      const say = (words[k] || []).filter(Boolean).map((t, i, l) => (extra && i === l.length - 1 ? { say: t, marks: at[0] } : i || !extra ? t : { say: t, marks }));
      const base = { big: true, place: { id }, sequence: moves, lines: parts.length > 1 ? [{ text: `Part ${k + 1} of ${parts.length}` }] : [], more: k > 0 }, turns = moves.map((m, i) => ({ move: m, say: `${m}.`, along: at[i] }));
      const words1 = fresh && !say.length ? [NOW] : say, all = showing(words1, turns, arrows[k]), n = words1.length, lead = all.slice(0, n), calm = fresh ? [...(words1 === say ? [NOW] : []), { rest: true }] : [];      // the first time: a moment before the moves
      known.add(row); marks = carry(marks, moves);
      step({ ...base, title: row, together: true, acts: [...lead, ...calm, ...all.slice(n), ...done], before: at[0], marks: at[moves.length], wait: slow() || last });
    });
  }

  next();
  step({ opens: 5, title: 'Step 5: back to the 3x3', acts: [SAY34.part[5], ...open3(cube, 5, slow())] });
  if (!fitsTogether(cube, rules())) { step({ title: 'Some squares are not right', acts: [S.odd], lines: [{ ok: false, text: 'Put the colours right, or take new photos.' }], end: true, mend: true }); return false; }
  // what is done and what is left. A later part counts as done only when the ones before it are: they turn it again
  const right5 = part => Object.keys(cube.colours).every(id => !big(id) || !LIT[part](pieceOf(id).map(x => cube.colours[x[0] + '33'])) || cube.colours[id] === cube.colours[id[0] + '33']);
  const lit = (part, say) => ({ say, lit: 'lit-' + part }), second = right5('second'), cross = second && right5('cross'), corners = cross && right5('corners');
  if (!corners) step({ opens: 5, title: 'What is left', acts: [...(slow() ? [lit('first', S.first5)] : []), ...(second && !slow() ? [] : [lit('second', S.second5[second ? 'done' : 'left'])]), ...(cross && !slow() ? [] : [lit('cross', S.cross5[cross ? 'done' : 'left'])]), lit('corners', S.corners5[cross ? 'only' : 'left'])], wait: slow() });
  for (const name of STAGES) {
    stage = name; pale = { places: 'all', twist: 'all' }[name] || name; next();
    let hit = ask(name, rules(), see), last = null, mine = null, side = null;
    if (hit.over) { pale = 'all'; step({ opens: 5, title: 'Turn z2', acts: [...whole(hit.moves, []), S.white], place: { stage: null } }); pale = name; hit = ask(name, rules(), see); }
    const right = name === 'middle' ? ['FR', 'BR', 'BL', 'FL'].filter(at => [...at].every(f => see(at, f) === see(f, f))).length : 0;
    if (hit.do === 'done') { step({ title: NAME[name], acts: [S.stage[name], S.already[name]], wait: false }); continue; }
    step({ title: NAME[name], acts: [S.stage[name], ...why(S.aim[name], name === 'places' && S.turned, right && S.some(right)), ...(name === 'twist' ? [S.noTurn(NAMES[see('F', 'F')]), S.broken, S.keep] : []), ...(name === 'middle' ? [] : signed(known))], wait: slow() });
    for (; hit.do !== 'done'; hit = ask(name, rules(), see, mine)) {
      ({ middle, up, sides, places, twist })[name](hit);
      last = hit.do === 'case' ? hit.rule.case : hit.do; mine = hit.piece || null;
    }
    if (slow() && S.finished[name]) step({ title: NAME[name], acts: [S.finished[name]], ends: true, wait: false });
    /** One edge after the other goes down into the middle layer. */
    function middle(hit) {
      const marks = road(hit.at, hit.to), first = hit.piece !== mine, turn = side !== hit.piece && !hit.stuck;
      if (first || hit.do === 'hold' || turn && slow()) {
        const hold = hit.do === 'hold' ? hit.moves : [], acts = [], colours = [...hit.piece].sort((a, b) => ORDER.indexOf(a) - ORDER.indexOf(b)).map(c => NAMES[c]);
        if (first) { next(); acts.push(...(hit.stuck ? [S.stuck] : once(S.seek)), { say: S.edge(...colours), marks, rest: true }); }
        if (hit.stuck) acts.push(...why(S.stuckFront));
        if (turn) { side = hit.piece; acts.push(...why(S.centre(NAMES[hit.side]))); }
        step({ title: `The ${colours.join('-')} edge`, acts: [...acts, ...whole(hold, marks)], marks: ride(marks, hold), lines: hit.to ? [legend] : [], wait: slow(), ...(first ? {} : { before: marks }) });
        if (hold.length) return;
      }
      if (hit.do === 'set') return set(why(S.above), hit.moves, marks, { lines: [legend] });
      play(hit.rule.case, hit.rule.parts, [why(hit.stuck ? S.lift : S.goes[hit.to])], marks, { tail: hit.stuck ? null : S.home, arrows: [hit.stuck ? [['pop']] : [['in', hit.to === 'FR' ? 1 : -1]]] });
    }
    /** The white edges on top: a dot, an L or a line. Only their white squares count. */
    function up(hit) {
      const marks = hit.up.map(at => ({ place: spot(at, 'U'), colour: 'orange', only: true }));
      if (last !== 'set') { next(); step({ title: { dot: 'A dot', L: 'An L', line: 'A line' }[hit.shape], acts: [...once(S.only4).map(say => ({ say, marks: [], rest: true })), marks.length ? { say: S.shape[hit.shape], marks, rest: true } : S.shape[hit.shape]], marks, wait: slow() }); }
      if (hit.do === 'set') return set(why(S.hold4[hit.shape]), hit.moves, marks);
      const row = hit.rule.parts[0].join(' ');
      const does = ways(hit.rule.parts);
      play('cross-up', hit.rule.parts, [slow() ? [(known.has(row) ? S.makes : S.makesFirst)[hit.shape]] : [S.cross]], [], { arrows: does.map(d => d.arrows), also: does.map(d => d.marks) });
    }
    /** For each part of a row that makes the cross: the edges of the top that go to another place (always three), and the way of the white of each, from the square where it is to the square where it ends.
     *  So the same row looks the same on a dot, an L and a line (as in the 3x3 app, #277). A turn between two rows: where the white ones go. */
    function ways(parts) {
      const c = cube.copy(), TOP = ['UF', 'UR', 'UB', 'UL'].map(at => spot(at, 'U')), white = id => pieceOf(id).find(x => c.colours[x] === 'W');
      return parts.map(moves => {
        const was = TOP.map(white), now = was.map(id => after(id, moves)); c.turn(moves.join(' '));
        if (moves.length === 1) { const marks = was.filter(id => id[0] === 'U').map(place => ({ place, colour: 'orange' })); return { marks, arrows: way1(marks, moves) }; }
        const gone = TOP.map((place, i) => ({ place, i })).filter(({ place, i }) => !pieceOf(place).includes(now[i]));
        return { marks: gone.map(({ place }) => ({ place, colour: 'orange' })), arrows: gone.map(({ i }) => ['go', was[i], now[i]]) };
      });
    }
    /** The right edge, then the back, then the last two. */
    function sides(hit) {
      next();
      if (hit.do === 'set') return set(why(S.right4), hit.moves, stays(road(hit.at, hit.to)), { lines: [legend] });
      const swap = () => { const t = known.has('swap') ? S.sameSwap : S.swap; known.add('swap'); return t; }, both = orange(['UF', 'UL']), arrow = [['swap', spot('UF', 'U'), spot('UL', 'U')]];
      if (hit.last) return play('swap', hit.rule.parts, [[S.lastTwo, swap()]], both, { arrows: [arrow] });
      const left = hit.at === 'UL', words = left ? [[S.backLeft, S.swapReady], [swap()], [S.swapBack]] : [[S.backFront, swap()], [S.swapReady], [swap()], [S.swapBack]];
      const marks = stays(road(hit.at, hit.to)); let at = marks; const arrows = hit.rule.parts.map(p => { const l = p.length > 1 ? arrow : way1(at, p); at = carry(at, p); return l; });
      play('sides', hit.rule.parts, words, marks, { arrows, also: hit.rule.parts.map(p => (p.length > 1 ? both : null)) });
    }
    /** One corner stays, three go round. */
    function places(hit) {
      const three = orange(['UFL', 'UBR', 'UBL']), arrows = [[['round', ...['UFL', 'UBR', 'UBL'].map(at => spot(at, 'U'))]]];
      if (!hit.right.length) { next(); return play('places-none', hit.rule.parts, [[S.none5]], three, { arrows }); }
      if (last !== 'places' && last !== 'hold') {
        next();
        const hold = hit.do === 'hold' ? hit.moves : [], marks = orange(hit.right);
        step({ title: NAME.places, acts: [{ say: S.one, marks, rest: true }, ...why(S.stay5), ...whole(hold, marks)], marks: ride(marks, hold), wait: slow() });
        if (hold.length) return;
      }
      play('places', hit.rule.parts, [last === 'places' ? [S.roundAgain] : why(S.round)], three, { arrows });
    }
    /** The corners one after the other at the front right; only Uw between them. */
    function twist(hit) {
      if (last !== 'set') next();                                      // the turn that brings a corner to the front belongs to it
      if (hit.last) return set(why(S.faces), hit.moves, [], {}, orange(['UFR']));
      const marks = orange([hit.at]);
      if (hit.do === 'set') return set(why(last === 'twist' ? S.find1 : S.find), hit.moves, marks);
      play('twist', hit.rule.parts, [[S.times[hit.rule.parts.length]]], marks, { arrows: [[['roll', spot(hit.at, hit.rule.shows.split(' ')[1]), spot(hit.at, 'U')]]] });
    }
  }
  stage = 'all'; pale = 'all';
  return true;
}
