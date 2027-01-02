// Turns the solution (engine.js) into pages for the reader. Each page: what is said, what to turn, what to see. It is data: the tests read it too.
// acts, in order: a sentence; {say, marks}: these outlines come while it is said; {move, say}: first the sentence, then the turn.
// A pink outline ('orange') goes with its piece, a cyan one is a place. "beginner": with the reasons; "advanced": what to do. The words are those of the guide's page.
import { isWhole, inverse, moved, words } from './barrel.js';
import { NoAnswer, PARTS, solve } from './engine.js';
import { carried } from './draw.js';
import { count } from './signs.js';

/** The guide's steps as the reader counts them, the title of each part, its place in the guide's page, and its name in the line at the top, short enough for the smallest phone. */
export const STAGES = { '1a': [1, 'The corners of the first end', 'first-corners', 'first end, corners'], '1b': [1, 'End edges of the first end', 'first-edges', 'first end, edges'], '2a': [2, 'The corners of the last end', 'other-corners', 'last end, corners'], '2b': [2, 'The long edges', 'between', 'long edges'], 3: [3, 'The last end', 'last-end', 'last end'] };
const DIR = { UL: 'at the top left', UR: 'at the top right', UF: 'at the top in front' };
const AT = { 1: 'at the top right', 2: 'at the top left', 3: 'at the bottom right', 4: 'at the bottom left' };
export const SAY = {
  cube: { photos: 'This is your barrel.', hand: 'This is your barrel.', bank: 'This is the barrel you chose.', scramble: 'This is the scrambled barrel.' },
  like: 'Hold it like the one on the screen, with a small hole in front.', plan: 'We solve it in three steps.', start: 'Press Next to start.', ready: 'This barrel is solved already.',
  step: { '1a': 'Step 1: the first end. We begin with its four corners.', '1b': 'Now the four end edges of this end.', '2a': 'Step 2: the long edges. We begin with the corners of the last end.', '2b': 'Now the four long edges.', 3: 'Step 3: the last end.' },
  goal: { '1a': 'The goal: the four corners at the top lie flat.', '1b': 'The goal: next to each corner, clockwise, the end edge of its colour.', '2a': 'The goal: the four corners at the top lie flat.', '2b': 'The goal: each long edge is between the two corners of its colour.', 3: 'The goal: the barrel is solved.' },
  locked: 'The pieces with the small lock are finished.', ticks: 'Small signs: a tick means that the piece is in its place, a cross that it isn\'t yet.',
  grey: 'Grey pieces don\'t matter yet.', flatSide: 'Each corner and each end edge has one flat side. On the screen it is lighter.',
  already: { '1a': 'They all lie flat already.', '1b': 'They are all in their places already.', '2a': 'They all lie flat already.', '2b': 'They are all in their places already.' },
  over: { '1b': 'The first end is done.', '2a': 'All eight corners are done.', '2b': 'All long edges are in place.' },
  turnTo: { y: 'Turn the whole barrel: the left side comes to the front.', yi: 'Turn the whole barrel: the right side comes to the front.', y2: 'Turn the whole barrel halfway round: the back comes to the front.', flip: 'Turn the barrel over: the first end goes down.' },
  move: m => `${m}.`, moves: 'Now do the moves.', same: 'You know these moves.',
  twisted: 'This corner, highlighted in pink, doesn\'t lie flat.', corner: n => `Corner ${n} is ${AT[n]}.`, clock: n => `${n} turns it clockwise, as you look at it. ${n}i: anticlockwise.`, until: 'Turn the corner until its flat side is on top.', bothWays: '1i is one turn the other way. Two turns, 1 and 1, do the same.',
  belongs: c => `Corner 2 is ${c}, so a ${c} end edge belongs at the top left, highlighted in cyan.`,
  launch: 'The edge, highlighted in pink, is in the launch position, and its flat side looks to the left: this one fits.', lift: 'Corner 4 takes the edge away, corner 2 opens the place, 4 brings the edge back, and 2 takes it up.',
  wrongOne: 'There are two of this colour. The one at the front left has its flat side to the front: the wrong one.',
  below: (c, other) => `The ${other ? 'other ' : ''}${c} end edge, highlighted in pink, must come to the launch position, below its place.`, touches: n => `Turn corner ${n}, at the bottom.`, firstTo: 'First bring it to the next corner.', goOn: 'The same edge, highlighted in pink, goes on.', safe: 'Corners at the bottom never move the end at the top.',
  wrongPlace: (c, other) => `${other ? 'The other' : 'A'} ${c} end edge, highlighted in pink, is in a wrong place of this end.`, flatNot: 'The edge here has the correct colour, but it doesn\'t lie flat: it is the wrong one of the two.', takeOut: 'The same four turns take it out.',
  long: c => `The ${c} long edge, highlighted in pink, belongs between the two ${c} corners, highlighted in cyan.`, holdLong: side => `Hold these two corners at the front ${side}.`, goesDown: { left: 'The moves bring it down to the front left.', right: 'The moves bring it down to the front right.' }, isAt: p => `The edge is ${DIR[p]}.`,
  noLong: 'No long edge is at the top, but this one, highlighted in pink, is between the wrong corners.', outLong: 'These moves bring it to the top.',
  four: 'All four end edges at the top have the wrong colour.', fourDo: 'Do these moves once, from any side. Then three are wrong.', three: 'Three have the wrong colour. The correct one, highlighted in cyan, must be at the back.', only: 'The correct colour is that of the corner before it, clockwise. Only the colour counts here.',
  round: { right: 'The edge in front, highlighted in pink, has the colour of the corner at the back right: it goes to the right.', left: 'The edge in front, highlighted in pink, has the colour of the corner at the front left: it goes to the left.' }, circle: 'The moves take the three round: then all are in place.',
  solved: 'The barrel is solved. Well done!', none: 'The guide has no answer for this barrel.',
};
const O = at => ({ at, colour: 'orange' }), C = at => ({ at, colour: 'cyan' });
/** Which pieces have their colour in this part, on this barrel; the others are grey. The end that is done stays coloured. */
export const matters = (part, barrel) => piece => {
  const at = barrel.where(piece), corner = piece.length === 3, long = !corner && !'UD'.includes(piece[0]), end = !corner && !long;
  return { '1a': corner && at[0] === 'U', '1b': corner ? at[0] === 'U' : end, '2a': corner || end && at[0] === 'D' && barrel.flat(at) === 'down', '2b': corner || long || at[0] === 'D', 3: true }[part];
};
/** The hidden sides that a page must show for its outlines: 'B' the back, 'D' the bottom. */
export const sidesFor = marks => ['B', 'D'].filter(s => marks.some(({ at }) => (s === 'D' ? /^D(?!F$|FL|FR)/.test(at) : /^B/.test(at)))).join('');

/** All pages from this barrel to the end. open: it begins in the middle, where the reader changed the way: {stage, intro: with the opening of that part, over: the barrel is turned over already}. Each: {stage, round, title, acts, cube (before its turns), after, turn: [turns], before and marks (the outlines at its start and its end), sides, wait, ...} */
export function script(start, recipes, way = 'beginner', { from = 'hand', open = null } = {}) {
  const pages = [], slow = way === 'beginner', known = new Set(), why = (...l) => (slow ? l : []), once = (...l) => (known.has(l[0]) ? [] : (known.add(l[0]), why(...l)));
  let barrel = start.copy(), stage = 'start', round = 0; const first = open?.stage || '1a';
  /** acts with outlines: as the barrel is held when they are said. */
  const page = p => {
    const turn = p.acts.filter(a => a.move).map(a => a.move), cube = barrel.copy(); let marks = p.acts[0]?.marks || p.before || []; const before = marks, all = [...marks];
    for (const a of p.acts) { if (a.marks) { marks = a.marks; all.push(...marks); } if (a.move) { marks = carried(marks, a.move); all.push(...marks); } }
    barrel = barrel.copy().turn(turn.join(' ')); pages.push({ stage, round, count: stage === 'start' || p.done ? null : count(stage, cube), wait: true, ...p, before, marks, turn, cube, after: barrel.copy(), sides: sidesFor(all) });
  };
  const turns = (row, arrows = true) => words(row).map(m => ({ move: m, say: isWhole(m) ? SAY.turnTo[m] : SAY.move(m), ...(arrows ? { arrows: [['turn', m]] } : {}) })), before = (marks, hold) => marks.map(m => ({ ...m, at: words(inverse(hold)).reduce(moved, m.at) }));
  /** A recipe, and the arrows that say what it will do: this piece goes there; in Step 3 each of the three to the next place. */
  const goes = (a, at) => { const to = p => words(a.moves).reduce(moved, p); return a.step === '3' ? ['round', 'UF', to('UF'), to(to('UF'))] : ['to', at, to(at)]; };
  const row = (title, at, acts, a) => { const arrows = [goes(a, at)], told = slow ? [{ say: known.has(a.moves) ? SAY.same : SAY.moves, arrows }] : [], [one, ...rest] = turns(a.moves, false); known.add(a.moves); page({ title: a.moves, sequence: words(a.moves), name: title, big: true, together: true, case: a.case, acts: [...acts, ...told, slow ? one : { ...one, arrows }, ...rest] }); };

  /** Before a corner turns or is named for the first time: where it is; with the very first one, which way it goes. */
  const where = list => why(...[...new Set([list].flat().map(m => m[0]))].filter(n => !known.has('corner ' + n)).flatMap(n => { const begins = ![1, 2, 3, 4].some(k => known.has('corner ' + k)); known.add('corner ' + n); return [SAY.corner(n), ...(begins ? [SAY.clock(n)] : [])]; }));

  const title = { bank: 'The barrel you chose', scramble: 'The scrambled barrel' }[from] || 'Your barrel', ready = barrel.solved();
  if (!open) page({ title, acts: ready ? [SAY.cube[from], SAY.ready] : [SAY.cube[from], ...(from === 'bank' ? [] : [SAY.like]), ...why(SAY.plan), SAY.start], end: ready });
  if (ready) return pages;
  let list; try { list = solve(barrel, recipes, first, !!open?.over); } catch (e) { if (!(e instanceof NoAnswer)) throw e; page({ title: 'No answer', acts: [SAY.none], end: true, none: true }); return pages; }
  let over = !list.some(a => a.hold.includes('flip'));                  // is the barrel turned over already, or is there nothing left after the first end?
  for (const part of PARTS.slice(PARTS.indexOf(first))) {
    stage = part; const does = list.filter(a => a.step === part), name = STAGES[part][1];
    if (part === '2a' && !over) { round++;                                      // the whole turn that the engine noted before the next thing it does: first as far as the turning over, here
      const next = list.find(a => a.hold.includes('flip')), n = { '': 0, y: 1, y2: 2, yi: 3 }, [there, rest] = next.hold.split('flip').map(m => n[m.trim()]);
      next.hold = ['', 'y', 'y2', 'yi'][(rest - there + 4) % 4]; page({ title: 'Turn it over', acts: [SAY.over['1b'], ...turns('flip')], over: true });      // y and then over = over and then yi: one turn of the whole barrel, not two over = true;
    }
    if (part === '3' && !does.length) break;
    round++; if (!open || open.stage !== part || open.intro) page({ title: name, intro: true, already: !does.length, acts: [SAY.step[part], ...why(SAY.goal[part]), ...(part === '1a' ? [...why(SAY.flatSide), ...once(SAY.grey)] : []), ...(part === '2a' ? [{ say: SAY.locked, signs: true }] : part === '3' ? [{ say: SAY.ticks, signs: true }] : []), ...(does.length ? [] : [SAY.already[part]])] });
    let colour = null;
    for (const a of does) {
      const { about, hold } = a, fresh = part === '1b' && colour !== about.colour; if (fresh || part !== '1b') round++; colour = about.colour; const held = marks => before(marks, hold);
      if (a.case === 'corner turned') { const m = [O('UFR')]; page({ title: a.moves, sequence: words(a.moves), name, big: true, together: true, case: a.case, acts: [{ say: SAY.twisted, marks: held(m) }, ...turns(hold), ...where(a.moves), ...why(SAY.until), ...(about.times === 2 ? once(SAY.bothWays) : []), ...turns(a.moves)] }); continue; }
      if (part === '1b') {
        const goal = C(about.goal), edge = O(about.edge);
        if (fresh) {                                                     // the place to fill at the top left, as the page says it; then from there
          const g = words(inverse(hold)).reduce(moved, about.goal), to = { UL: '', UB: 'y', UF: 'yi', UR: 'y2' }[g]; page({ title: 'The place to fill', acts: [...turns(to), ...where('2'), { say: SAY.belongs(about.colour), marks: [C('UL')] }] });
          const n = { '': 0, y: 1, y2: 2, yi: 3 }, rest = (n[hold] - n[to] + 4) % 4; a.hold = ['', 'y', 'y2', 'yi'][rest];
        }
        const now = before([goal, edge], a.hold), wrong = about.other && !about.part && about.edge !== 'FL' ? once(SAY.wrongOne) : [];
        if (a.case === 'launch') row(name, 'FL', [{ say: SAY.launch, marks: [goal, edge] }, ...where(words(a.moves)), ...once(SAY.lift)], a);
        else if (a.case === 'elsewhere') page({ title: a.moves, sequence: words(a.moves), name, big: true, together: true, case: a.case, acts: [...wrong, { say: about.part ? SAY.goOn : SAY.below(about.colour, wrong.length), marks: now }, ...turns(a.hold), ...(about.part < about.of - 1 && !about.part ? why(SAY.firstTo) : []), ...where(a.moves), SAY.touches(a.moves[0]), ...once(SAY.safe), ...turns(a.moves)] });
        else row(name, 'UL', [...wrong, { say: about.goal === 'UL' ? SAY.flatNot : SAY.wrongPlace(about.colour, wrong.length), marks: now }, ...turns(a.hold), ...where(words(a.moves)), SAY.takeOut], a);
      } else if (part === '2b') {
        if (a.case === 'none at the top') { row(name, 'FL', [{ say: SAY.noLong, marks: held([O('FL')]) }, ...turns(hold), ...where(words(a.moves)), SAY.outLong], a); continue; }
        const side = about.goal === 'FL' ? 'left' : 'right', m = [O(about.edge), C('U' + about.goal), C('D' + about.goal)];
        page({ title: 'Hold its corners in front', acts: [{ say: SAY.long(about.colour), marks: held(m) }, ...(hold ? [SAY.holdLong(side), ...turns(hold)] : [])], wait: slow }); row(name, about.edge, [{ say: SAY.isAt(about.edge), marks: [O(about.edge), C(about.goal)] }, ...where(words(a.moves)), ...why(SAY.goesDown[side])], a);
      } else if (a.case === 'four wrong') row(name, 'UF', [...turns(hold), SAY.four, ...once(SAY.only), ...where(words(a.moves)), SAY.fourDo], a);
      else { const to = a.case.endsWith('right') ? 'right' : 'left'; page({ title: 'Three are wrong', acts: [{ say: SAY.three, marks: held([C('UB')]) }, ...once(SAY.only), ...turns(hold)], wait: slow }); row(name, 'UF', [{ say: SAY.round[to], marks: [O('UF'), C(to === 'right' ? 'UR' : 'UL')] }, ...where(words(a.moves)), ...why(SAY.circle)], a); }
    }
    if (slow && does.length && part[0] === '2') page({ title: name, acts: [SAY.over[part]], over: true, wait: false });
  }
  stage = '3'; round++; page({ title: 'Solved!', acts: [SAY.solved], end: true, done: true, wait: false });
  return pages;
}

/** The way back for "I'm lost": every look that the barrel had, the newest first: {step, done (turns of that page), cube}. */
export function history(steps, at) {
  const out = [];
  for (let i = at; i >= 0; i--) for (let done = steps[i].turn.length; done >= 0; done--) { const cube = steps[i].cube.copy().turn(steps[i].turn.slice(0, done).join(' ')); if (out.at(-1)?.cube.key !== cube.key) out.push({ step: i, done, cube }); }
  return out;
}
