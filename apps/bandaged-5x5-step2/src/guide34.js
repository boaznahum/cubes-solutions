// Steps 3 and 4 for the reader: what engine34.js says, as steps in the form that guide.js explains. Every sentence is in SAY34.
// First the piece (orange) and where it goes (cyan) in the hold that the cube has, then the turns to the case's hold, then the case.
// "learn": the first time that a case comes, one move at a time; after that its moves go on by themselves. "quick": always.
import { step3, step4 } from './engine34.js';
import { kind, moved } from './cube.js';
import { apart } from './apart.js';
import { NAMES } from './assemble.js';
import { solved5 } from './guide5.js';
import { FIRST } from './layers.js';
import { only6, solved } from './guide6.js';

export const SAY34 = {
  part: { 1: `Step 1: the ${FIRST}.`, 2: 'Step 2: the long tiles up.', 3: 'Step 3: the long tiles home.', 4: 'Step 4: the yellow centres.', 5: 'Step 5: finish the 3x3.', 6: 'Step 6: the small pieces.' },
  goal: { 2: ['Eight long tiles must stand at the top, next to the yellow face.', 'On which side face is not important yet.'], 3: 'Each long tile goes to the face of its colour.', 4: 'The small pieces inside the yellow face must all be yellow.' },
  stays: 'A tile left of the centre stays left, a tile right of the centre stays right.',
  compare: "Compare your cube with the picture. If it isn't the same, press I'm lost.",
  small: 'From here every small square matters.',
  good: 'Good.',
  wrong: n => `${n} long tiles are on the wrong face.`,
  below: n => (n === 1 ? 'One yellow piece is not on top yet.' : `${n} yellow pieces are not on top yet.`),
  line: `The ${FIRST}, must match the centres of the sides.`,
  tile: c => `This tile is ${c}. It belongs on the ${c} face, in the cyan outline.`,
  two: 'Two swaps at once: these two tiles go home.',
  bring: 'One of the two places must be in front.',
  piece: 'This yellow piece goes to the top.',
  front: 'First it must be in front.',
  spot: 'It goes to the cyan outline.',
  yellow: 'That place is yellow already.',
  // "Elsewhere on the front": the setup, the case, the undo (apart.js)
  elsewhere4: ['No case starts from this place.', 'But one turn of the front takes the piece to a place that has a case.'],
  never4: ['Always one quarter turn, never F2.', 'F2 puts long tiles at the bottom, and they block D.'],
  middle4: 'M is the middle layer between left and right. It turns like L.',
  setup4: 'First the setup.',
  case4: 'Now the case.',
  other4: 'Here f turns the other way.',
  undo4: 'And the undo: the front turns back.',
  merged4: { Fw: 'The f of the case and the undo F together are one turn, Fw.', "Fw'": "The f' of the case and the undo F' together are one turn, Fw'." },
  turnUw: { Uw: 'Turn Uw: the top two layers.', Uw2: 'Turn Uw2: the top two layers, twice.', "Uw'": "Turn Uw': the top two layers, the other way." },
  over: { 1: `The ${FIRST}, is done. Step 1 is done.`, 3: 'All long tiles are home. Step 3 is done.', 4: 'The whole yellow side is done. Step 4 is done.', 5: 'The big 3x3 is solved. Step 5 is done.', 6: 'The whole cube is solved. Well done!' },
  misread: 'Some small squares were not read right. Press Put the colours right.',
  noCase: 'The guide has no case for this cube.',
};
const TURN = (layer, n) => [[], [layer], [layer + '2'], [layer + "'"]][n], sides = [...'FRBL'];

/** What a reader sees: the colours after some turns y and Uw. Nothing else of the cube goes to the solution. */
const eyes = cube => { const seen = {}; return (side, uw) => { const k = side * 4 + uw; if (!seen[k]) seen[k] = cube.copy().turn([...TURN('y', side), ...TURN('Uw', uw)].join(' ')); return id => seen[k].colours[id]; }; };
/** Can this cube be read right? Step 3: each side colour once left and once right of a centre. Step 4: four yellow pieces of each kind. */
function readRight(cube, part) {
  const c = cube.colours;
  if (part === 3) return ['12', '14'].every(k => new Set(sides.map(f => c[f + k])).size === 4 && sides.every(f => sides.some(g => c[g + '33'] === c[f + k]) && c[f + k] === c[f + '2' + k[1]]));
  return ['x', 't'].every(k => Object.keys(c).filter(id => kind(id) === k && c[id] === c.U33).length === 4);
}
/** With which step does this cube go on? 3, 4, 5, 6, or 7: it is solved. For a cube whose 8 long tiles are up. */
export function partOf(cube, later) {
  const see = eyes(cube), first = step3(later[3], see), lined = first?.line ? step3(later[3], (side, uw) => see(side, (uw + first.line) % 4)) : first;
  return !lined?.done ? 3 : !step4(later[4], see)?.done ? 4 : only6(cube) ? (solved(cube) ? 7 : 6) : 5;
}

/** The steps of part 3 or 4. ctx: {cube, step(s): adds a step and turns the cube, next(): the next round, slow(): is the reader in step by step now, later, known} */
export function part(n, { cube, step, next, slow, later, known }) {
  const S = SAY34, solve = n === 3 ? step3 : step4, name = S.part[n].slice(0, -1), out = (colour, places) => places.map(place => ({ place, colour }));
  const place = more => ({ part: n, ...more });
  const turn = m => ({ move: m, say: `${m}.` }), once = t => { if (known.has(t)) return []; known.add(t); return [t]; }, middle = moves => (n === 4 && moves.some(m => m[0] === 'M') ? once(S.middle4) : []);      // what a sentence explains, it explains once
  /** The moves of a case that is another one after a turn of the front. Step by step: the setup, the case as always, the undo, and nothing is merged; the first time a move at a time (the case only if it is new).
   *  Advanced: the guide's short row, and what its last turn is made of. from: [the piece, where it goes]; one: what these steps have in common; short: where the piece is, move by move, in the short row. */
  function elsewhere({ setup, core, undo, base, other, wide }, from, one, short) {
    const { id } = one.place, fresh = !known.has(id), goes = [['turn', setup, from[0]]], takes = [['to', moved(from[0], setup), from[1]]], orange = p => out('orange', [p]);
    if (fresh) step({ ...one, big: false, sequence: null, title: 'No case starts here', acts: [S.elsewhere4[0], { say: S.elsewhere4[1], arrows: goes }, ...S.never4.flatMap(once)], marks: [...orange(from[0]), ...out('cyan', [from[1]])] });
    if (!slow()) step({ ...one, title: one.sequence.join(' '), acts: [...middle(one.sequence), { say: 'Now do the moves.', arrows: [...goes, ...takes] }, ...one.sequence.slice(0, -1).map(turn), ...(fresh ? [S.merged4[wide]] : []), turn(wide)], together: true, sum: `(= ${core[core.length - 1]} ${undo})`, tiles: short.slice(0, 1), marks: orange(short[short.length - 1]) });
    else {
      const all = [setup, ...core, undo], end = all.length - 1, way = all.reduce((l, m) => [...l, moved(l[l.length - 1], m)], [from[0]]), caseId = other ? `${id} f` : base.id;
      const row = { ...one, sequence: all, gaps: [1, end] }, line = a => [a ? a === end ? { text: 'Undo' } : { ok: true, text: base.title } : { text: 'Setup' }];
      const words = { 0: [{ say: S.setup4, arrows: goes }], 1: [S.case4, { say: base.title.replace(/\.?$/, '.'), arrows: takes }, ...(other ? [S.other4] : []), ...middle(core)], [end]: [S.undo4] };
      const play = (a, b) => step({ ...row, lines: line(b > end && !a ? 1 : a), title: all.slice(a, b).join(' '), acts: all.slice(a, b).flatMap((m, i) => [...(words[a + i] || []), turn(m)]), ...(b - a > 1 ? { together: true, start: a } : { at: a }), tiles: [way[a]], marks: orange(way[b]) });
      if (!fresh) play(0, end + 1);
      else { play(0, 1); if (known.has(caseId)) play(1, end); else core.forEach((_, i) => play(i + 1, i + 2)); play(end, end + 1); }
      known.add(caseId);
    }
    known.add(id);
  }
  next();
  step({ opens: n, title: `Step ${n}`, place: place(), acts: [S.part[n], S.goal[n], n === 3 ? S.stays : S.small, S.compare], part: n });
  if (!readRight(cube, n)) { step({ title: 'Some squares are not right', place: place(), acts: [S.misread], lines: [{ ok: false, text: 'Put the colours right, or take new photos.' }], end: true, mend: true, part: n }); return false; }
  for (let k = 0; ; k++) {
    const hit = solve(later[n], eyes(cube));
    if (!hit || k > 40) { step({ title: 'No case fits', place: place(), acts: [S.noCase], end: true, part: n }); return false; }
    if (hit.done) return true;
    if (hit.line) { const [m] = TURN('Uw', hit.line); step({ title: `Turn ${m}`, place: place(), acts: [S.line, { move: m, say: S.turnUw[m] }], part: n }); continue; }
    next();
    const c = hit.case, turns = TURN('y', hit.side), uw = TURN('Uw', hit.uw), moves = c.moves.split(' ');
    // the outlines in the hold that the cube has now: the case's own places, turned back
    const back = at => TURN('y', (4 - hit.side) % 4).reduce(moved, at), now = hit.pairs.map(p => p.map(back)), marks = list => [...out('orange', list.map(p => p[0])), ...out('cyan', list.map(p => p[1]))];
    // how much is left, all of it in orange
    const c0 = cube.colours, left = n === 3 ? sides.flatMap(f => ['2', '4'].filter(k => c0[`${f}1${k}`] !== c0[f + '33']).map(k => `${f}1${k} ${f}2${k}`)) : Object.keys(c0).filter(id => ['x', 't'].includes(kind(id)) && id[0] !== 'U' && c0[id] === c0.U33);
    step({ title: n === 3 ? `${left.length} tiles on the wrong face` : left.length === 1 ? '1 yellow piece not on top yet' : `${left.length} yellow pieces not on top yet`, place: place(), acts: [...(k ? [S.good] : []), n === 3 ? S.wrong(left.length) : S.below(left.length)], marks: out('orange', left), wait: false, part: n });
    const orange = out('orange', hit.pairs.map(p => p[0])), legend = { text: 'Orange: the piece. Cyan: where it goes.' };
    const y = why => turns.flatMap(m => [why, { move: m, say: { y: SAY_Y.y, y2: SAY_Y.y2, "y'": SAY_Y["y'"] }[m], along: n === 3 ? marks(now) : out('orange', now.map(p => p[0])) }]);
    const acts = n === 3
      ? [{ say: now.length > 1 ? S.two : S.tile(NAMES[c0[now[0][0].split(' ')[0]]]), marks: marks(now) }, ...y(S.bring)]
      : [{ say: S.piece, marks: out('orange', now.map(p => p[0])) }, ...y(S.front), { say: S.spot, marks: marks(hit.pairs) }, ...uw.flatMap(m => [S.yellow, { move: m, say: S.turnUw[m], along: orange }, { marks: marks(hit.pairs) }])];
    const title = c.title.replace(/\.?$/, '.'), split = n === 4 && apart(c, later[4]), lines = [split ? { text: c.title } : { ok: true, text: c.title }, legend];
    step({ title: [...turns, ...uw].length ? `Turn ${[...turns, ...uw].join(' ')}` : 'Hold it as it is', place: place({ name: c.title }), acts: [...acts, title], marks: marks(hit.pairs), lines, part: n });
    const at = moves.reduce((l, m) => [...l, l[l.length - 1].map(p => moved(p, m))], [hit.pairs.map(p => p[0])]);
    const one = { big: true, place: place({ name: c.title, id: c.id }), sequence: moves, lines: lines.slice(0, 1), part: n };
    const from = hit.pairs[0];
    if (split) { elsewhere(split, from, one, at.map(l => l[0])); continue; }
    const m4 = middle(moves), go = { say: 'Now do the moves.', ...(n === 4 ? { arrows: [['to', ...from]] } : {}) };
    if (slow() && !known.has(c.id)) moves.forEach((m, i) => step({ ...one, title: m, acts: [...(i ? [] : [...m4, go]), turn(m)], at: i, tiles: at[i], marks: out('orange', at[i + 1]) }));
    else step({ ...one, title: moves.join(' '), acts: [...m4, go, ...moves.map(turn)], together: true, tiles: at[0], marks: out('orange', at[moves.length]) });
    known.add(c.id);
  }
}
// the same sentences as in step 2 (guide.js), so that each has one clip
export const SAY_Y = { y: 'Turn the whole cube, y: like U, so the right face comes to the front.', y2: 'Turn the whole cube twice, y2: the back face comes to the front.', "y'": "Turn the whole cube the other way, y': the left face comes to the front." };
