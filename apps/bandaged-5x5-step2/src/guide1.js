// Step 1 for the reader: what engine1.js says, as steps in the form that guide.js explains. Every sentence is in SAY1. (After apps/beginner-3x3/src/guide.js, its steps 1 and 2.)
// The cross is told turn by turn, each with its reason, never as a row of letters; a corner has a row of moves. pale 'cross1', 'corners1': only the pieces of this part have their full colour (guide5.js).
// The cyan outline is a place on top: it goes round with Uw and comes back with it, and the piece goes into it.
import { STAGES1, next as ask } from './engine1.js';
import { STAGES, next as ask5 } from './engine5.js';
import { moved, spot, yellowLayer } from './cube.js';
import { leads } from './arrows.js';
import { simple } from './page.js';
import { NAMES } from './assemble.js';
import { SAY34, SAY_Y } from './guide34.js';
import { FIRST, SECOND } from './layers.js';
import { SAY5, open3, solved5 } from './guide5.js';

const ORDER = 'BRGO', NUMBER = ['', 'One', 'Two', 'Three'];
export const SAY1 = {
  first1: `The ${FIRST}, isn't done yet, so we begin with step 1.`,
  layer1: { first: `Now its ${FIRST}.`, edges1: 'First its cross.', corners1: 'Then its corners.' },
  stage1: { cross: 'First a yellow cross on top.', corners: 'Now the yellow corners.' },
  aim1: { cross: 'The goal: four yellow edges on top, and each also fits the centre below it.', corners: 'The goal: yellow on top, and both sides fit their centres.' },
  already1: { cross: 'The yellow cross is done already.', corners: 'The yellow corners are done already.' },
  some1: (n, what) => (n === 1 ? `One yellow ${what} is in its place already.` : `${NUMBER[n]} yellow ${what}s are in their places already.`),
  edge1: c => `Now the yellow and ${c} edge, highlighted in pink.`,
  corner1: (a, b) => `Now the yellow, ${a} and ${b} corner, highlighted in pink.`,
  place1: { cross: 'Its place, highlighted in cyan, is on top, in front.', corners: 'Its place, highlighted in cyan, is on top, in front, on the right.' },
  topWrong: 'It is on top, but not in its place.',
  topTurned: 'It is in its place, but turned the wrong way.',
  stuckFront1: 'First it must be in front, on the right.',
  frontLeft1: 'First it must be in front, on the left.',
  // the cross
  toRight: 'We turn the top until it is on the right.',
  down1: 'Now it goes down: to the front, on the right.',
  again1: 'We take it down and put it in again.',
  topBack: { none: 'We turn the top back.', it: 'We turn the top back, and the edge is home.', one: 'We turn the top back. The other yellow edge comes home.', all: 'We turn the top back. The other yellow edges come home.' },
  inFront: `It is in the ${SECOND}, in front.`,
  atBack: `It is in the ${SECOND}, at the back.`,
  atBottom: 'It is at the bottom.',
  under: 'Turn Dw until it is right below its place.',
  faces1: { D: 'Yellow faces down.', F: 'Yellow faces the front.', R: 'Yellow faces the right.', L: 'Yellow faces the left.', B: 'Yellow faces the back.' },
  fitsFront: 'Its other colour fits the front: one turn puts it in.',
  comes: 'We turn the top, so that its place comes to it.',
  up1: 'Now the edge goes up into its place.',
  straight: 'Half a turn of the front takes it straight up.',
  toSide: `One turn takes it to the ${SECOND}, on the right.`,
  known1: 'This is a case that you know.',
  // the corners
  takeOut: 'We take it down to the bottom.',
  roll1: "These moves turn it, so that yellow doesn't face down.",
};
const NAME = { cross: 'The yellow cross', corners: 'The yellow corners' }, GOAL = { cross: ['UF', 'UR', 'UB', 'UL'], corners: ['UFR', 'UBR', 'UBL', 'UFL'] };
const eyes = cube => (at, face) => cube.colours[spot(at, face)], after = (at, moves) => moves.reduce(moved, at);

/** Can the big 3x3 be solved from here? A wrong square, or a piece that was put in wrongly: then the rules don't lead to the end. */
export function canSolve(start, later, rules = later[1].cases) {
  const cube = start.copy(), run = (stages, solve, cases) => stages.every(stage => { for (let n = 0, mine = null; ; n++) { const hit = solve(stage, cases, eyes(cube), mine); if (hit.do === 'done') return true; if (hit.do === 'none' || n > 60) return false; mine = hit.piece; cube.turn([...(hit.before || []), ...hit.moves, ...(hit.after || [])].join(' ')); } });
  return run(STAGES1, ask, rules) && yellowLayer(cube) && (!later[5] || run(STAGES, ask5, later[5].cases) && solved5(cube));
}

/** The steps of step 1. ctx: as for part() in guide34.js. True when the yellow layer is done. */
export function part1({ cube, step: add, next, slow, later, known }) {
  const S = SAY1, all = later[1].cases, few = simple(all), rules = () => (slow() ? few : all), see = eyes(cube);
  const square = at => spot(at, at[0]), road = (at, to) => [...(to && to !== at ? [{ place: square(to), colour: 'cyan' }] : []), { place: square(at), colour: 'orange' }];
  const why = (...l) => (slow() ? l.flat().filter(Boolean) : []), ride = (marks, moves) => marks.map(m => ({ ...m, place: after(m.place, moves) }));
  /** After a turn of the layers below, the place on top stays where it is. */
  const carry = (marks, moves) => marks.map(m => (m.colour === 'cyan' ? { ...m, place: after(m.place, moves.filter(x => 'Uy'.includes(x[0]))) } : { ...m, place: after(m.place, moves) }));
  const legend = { text: 'Pink: the piece. Cyan: where it goes.' }, right = name => GOAL[name].filter(at => [...at].every(f => see(at, f) === see(f, f))).length;
  let stage = null;
  const step = s => add({ part: 1, pale: stage ? stage + '1' : 'all1', ...s, place: { part: 1, stage: stage && stage + '1', ...s.place } });
  const turns = (moves, marks) => moves.map(move => { const along = marks; marks = carry(marks, [move]); return { move, say: SAY_Y[move] || `${move}.`, along, ...(move[0] === 'y' && { arrows: [['turn', move]] }) }; });
  const whole = (moves, marks) => moves.map(move => ({ move, say: SAY_Y[move], along: marks }));

  next();
  step({ opens: 1, title: 'Step 1, 3x3: the first layer', acts: [SAY34.part[1], ...open3(cube, 1, slow(), Object.entries(S.layer1).map(([part, say]) => ({ say, lit: 'lit-' + part })))] });
  if (!canSolve(cube, later, rules())) { step({ title: 'Some squares are not right', acts: [SAY5.odd], lines: [{ ok: false, text: 'Put the colours right, or take new photos.' }], end: true, mend: true }); return false; }
  for (const name of STAGES1) {
    stage = name; next();
    const now = { piece: null, last: null }, done = right(name);
    let hit = ask(name, rules(), see);
    if (hit.do === 'done') { step({ title: NAME[name], acts: [S.stage1[name], S.already1[name]], wait: false }); continue; }
    step({ title: NAME[name], acts: [S.stage1[name], ...why(S.aim1[name], done && S.some1(done, name === 'cross' ? 'edge' : 'corner'))], wait: slow() });
    for (; hit.do !== 'done'; hit = ask(name, rules(), see, now.piece)) { piece(hit, now, name); now.last = hit.do === 'case' ? hit.rule.case : hit.do; }
  }
  return true;

  /** One answer of the solution: which piece and the hold; a turn of the bottom; or a case. */
  function piece(hit, now, name) {
    const colours = [...hit.piece].filter(c => c !== 'Y').sort((a, b) => ORDER.indexOf(a) - ORDER.indexOf(b)).map(c => NAMES[c]), what = `The yellow-${colours.join('-')} ${name === 'cross' ? 'edge' : 'corner'}`;
    const marks = road(hit.at, hit.to), first = hit.piece !== now.piece, lines = hit.at === hit.to ? [] : [legend];
    if (first || hit.do === 'hold') {
      const hold = hit.do === 'hold' ? hit.moves : [], acts = [];
      if (first) { next(); now.piece = hit.piece; now.last = null; now.told = hit.at === hit.to; acts.push({ say: name === 'cross' ? S.edge1(...colours) : S.corner1(...colours), marks, rest: true }); if (hit.out && hold.length) acts.push(...why(S.topWrong, S.stuckFront1)); }
      acts.push(...whole(hold, marks));
      if (!now.told && !hit.out) { now.told = true; acts.push(...why(S.place1[name])); }
      step({ title: what, acts, ...(first ? {} : { before: marks }), marks: ride(marks, hold), lines, wait: slow() });
      if (hold.length) return;
    }
    if (hit.do === 'set') return set(what, why(!now.last && S.atBottom, S.under), hit.moves, marks, lines);
    if (name === 'cross') return cross(what, hit, now, marks, lines);
    const rule = hit.rule, from = rule.shows && rule.shows.split(' ')[1], out = rule.case === 'corner-out';
    play(rule, out ? why(hit.at === hit.to ? S.topTurned : !(hit.out && now.last === 'hold') && S.topWrong, S.takeOut) : why(!now.last && S.atBottom, S.faces1[from], from === 'D' && S.roll1), marks, out || from === 'D' ? null : SAY5.home, lines);
  }
  /** A turn of the bottom that brings the piece under its place. */
  function set(title, words, moves, marks, lines) { step({ title: `Turn ${moves.join(' ')}`, acts: words.length ? [...words, ...turns(moves, marks)] : turns(moves, marks).map(a => ({ ...a, say: `Turn ${a.move}${{ Dw: ': the bottom two layers', Dw2: ': the bottom two layers, twice', "Dw'": ': the bottom two layers, the other way' }[a.move]}.` })), before: marks, marks: carry(marks, moves), lines, wait: slow() }); }
  /** A row of moves, all on one page (#259); the first time there is a moment before them. */
  function play(rule, words, marks, tail, lines) {
    const moves = rule.moves, row = moves.join(' '), fresh = slow() && moves.length > 1 && !known.has(row), at = moves.reduce((l, m) => [...l, carry(l[l.length - 1], [m])], [marks]), acts = turns(moves, marks), done = why(tail);
    const base = { big: true, place: { id: rule.case }, sequence: moves, lines }; known.add(row);
    step({ ...base, title: row, together: true, acts: [...words, ...(fresh ? ['Now do the moves.', { rest: true }] : []), ...acts, ...done], before: marks, marks: at[moves.length] });
  }
  /** The cross, all turns on one page (#259), each after its reason. list: [move, its reasons]. Advanced: the row without them. */
  function thoughts(key, list, marks, lines) {
    const moves = list.map(l => l[0]), acts = turns(moves, marks), held = moves[0][0] === 'y', way = held ? leads(ride(marks, moves.slice(0, 1)).filter(m => m.colour === 'orange').map(m => m.place), moves.slice(1, -1)) : [];      // the whole cube turns first: after that the arrow from the piece to its place
    const again = known.has('case ' + key); if (slow()) known.add('case ' + key);
    step({ title: moves.join(' '), big: true, place: { id: key }, sequence: moves, together: true, acts: [...(again && slow() ? [S.known1] : []), ...list.flatMap(([, say], k) => { const l = slow() ? say.filter(Boolean) : []; if (k === 1 && way.length) { if (l.length) l[0] = { say: l[0], arrows: way }; else acts[k] = { ...acts[k], arrows: way }; } return [...l, acts[k]]; }), ...(slow() && /^in/.test(key) ? [SAY5.home] : [])], before: marks, marks: carry(marks, moves), lines });
  }
  /** The top turns so that the place comes to the edge, the edge goes in, the top goes back. */
  function cross(what, hit, now, marks, lines) {
    // the other yellow edges that are home when the top is back: also one that comes home by luck (#122)
    const end = eyes(cube.copy().turn([...hit.before, ...hit.moves, ...hit.after].join(' '))), others = GOAL.cross.filter(at => [...at].every(f => end(at, f) === end(f, f)) && [...at].map(f => end(at, f)).sort().join('') !== hit.piece).length, back = it => (others ? S.topBack[others === 1 ? 'one' : 'all'] : S.topBack[it ? 'it' : 'none']);
    if (hit.rule.case === 'cross-out') {
      const reasons = hit.at === hit.to ? [S.topTurned, S.again1] : [S.topWrong], [there] = hit.before, [home] = hit.after;
      return thoughts('out ' + hit.at, [...(there ? [[there, [...reasons, S.toRight]]] : []), [hit.moves[0], [...(there ? [] : reasons), S.down1]], ...(home ? [[home, [back(false)]]] : [])], marks, lines);
    }
    const { at, shows, moves, parts } = hit.rule, side = shows.split(' ')[1], where = now.last ? null : at === 'DF' ? S.atBottom : at[0] === 'B' ? S.atBack : S.inFront;
    const row = ([there, into, home], lead) => [[there, [...lead, S.comes]], [into, [S.up1]], [home, [back(true)]]];
    if (parts.length === 3) {                                         // at the back, step by step: the whole cube turns, so that the edge is in front, and back at the end (#102)
      const [[there], three, [home]] = parts;
      return thoughts('in ' + at + side, [[there, [where, S.faces1[side], at === 'BR' ? S.stuckFront1 : S.frontLeft1]], ...row(three, [S.faces1.F]), [home, []]], marks, lines);
    }
    if (parts.length === 2) {                                         // to the front right first; from there it is the case of that place
      if (!slow()) return thoughts('in ' + at + side, moves.map(m => [m, []]), marks, lines);
      const same = known.has('case in FRF'); known.add('case in FRF');
      return thoughts('in ' + at + side, [[moves[0], [where, S.faces1[side], S.toSide]], ...row(parts[1], [same && S.known1, S.faces1.F])], marks, lines);
    }
    if (moves.length === 1) return thoughts('in ' + at + side, [[moves[0], at === 'DF' ? [where, S.faces1.D, S.straight] : [where, S.fitsFront]]], marks, lines);
    return thoughts('in ' + at + side, row(moves, [where, S.faces1[side]]), marks, lines);
  }
}
