// Turns the solution (engine.js) into pages for the reader. Each page: what is said, what to turn, what to see. It is data: the tests read it too.
// acts, in order: a sentence; {say, marks}: these outlines come while it is said; {move, say}: first the sentence, then the turn.
// A pink outline ('orange') goes with its piece, a cyan one is a place. "beginner": with the reasons; "advanced": what to do. The words are those of the guide's page.
import { CORNER, isWhole, inverse, moved, words } from './barrel.js';
import { NoAnswer, PARTS, solve } from './engine.js';
import { carried } from './draw.js';
import { count } from './signs.js';

/** The guide's steps as the reader counts them, the title of each part, its place in the guide's page, and its name in the line at the top, short enough for the smallest phone. */
export const STAGES = { '1a': [1, 'The corners of the first layer', 'first-corners', 'first layer, corners'], '1b': [1, 'The edges of the first layer', 'first-edges', 'first layer, edges'], '2a': [2, 'The corners of the last layer', 'last-corners', 'last corners'], '2b': [2, 'The middle edges', 'middle-edges', 'middle edges'], 3: [3, 'The last layer', 'last-layer', 'last layer'] };
const AT = { R: 'at the top right', L: 'at the top left', D: 'at the bottom right, below R', UF: 'at the top front', UL: 'at the top left', UR: 'at the top right', FR: 'at the front right', FL: 'at the front left' };
/** The corners at the bottom without a letter. */
const BOTTOM = { DFL: 'front left', DBR: 'back right', DBL: 'back left' }, bare = m => m.replace("'", '');
export const SAY = {
  cube: { photos: 'This is your barrel.', hand: 'This is your barrel.', bank: 'This is the barrel you chose.', scramble: 'This is the scrambled barrel.' },
  like: 'Hold it like the one on the screen, with a small hole in front.', plan: 'We solve it in three steps.', start: 'Press Next to start.', ready: 'This barrel is solved already.',
  step: { '1a': 'Step 1: the first layer, at the top. We begin with its four corners.', '1b': 'Now the four edges of the first layer.', '2a': 'Step 2: the middle layer. We begin with the corners of the last layer, now at the top.', '2b': 'Now the four middle edges. You know them by their shape: they look like an eye.', 3: 'Step 3: the last layer. Only its four edges can still be wrong.' },
  goal: { '1a': 'The goal: each corner at the top has its flat side on top.', '1b': 'The goal: each edge at the top has the colour of the corner on its right.', '2a': 'The goal: each corner at the top has its flat side on top.', '2b': 'The goal: each middle edge is between the two corners of its colour.', 3: 'The goal: the barrel is solved.' },
  locked: 'The pieces with the small lock are finished.', ticks: 'Small signs: a tick means that the piece is in its place, a cross that it isn\'t yet.',
  grey: 'Grey pieces don\'t matter yet.', flatSide: 'Each corner has one flat side. On the screen it is a little lighter.',
  already: { '1a': 'They are all done already.', '1b': 'They are all in their places already.', '2a': 'They are all done already.', '2b': 'They are all in their places already.' },
  over: { '1b': 'The first layer is done.', '2a': 'All eight corners are done.', '2b': 'All middle edges are in their places.' },
  turnTo: { y: 'Turn the whole barrel: the left side comes to the front.', "y'": 'Turn the whole barrel: the right side comes to the front.', y2: 'Turn the whole barrel halfway round: the back comes to the front.', flip: 'Turn the barrel over: the first layer goes down.' },
  move: m => (BOTTOM[bare(m)] ? `${m.endsWith("'") ? 'Anticlockwise' : 'Clockwise'}, as you look straight at that corner.` : `${m}.`), moves: 'Now do the moves.', same: 'You know these moves.',
  twisted: 'This corner, highlighted in pink, is twisted: its flat side isn\'t on top.', corner: n => `Corner ${n} is ${AT[n]}.`, clock: n => `${n} turns it clockwise, as you look straight at it. ${n}': anticlockwise.`, until: 'Turn the corner until its flat side is on top.', bothWays: "R' is one turn the other way. Two turns, R and R, do the same.",
  belongs: c => `Corner R is ${c}, so a ${c} edge belongs at the top front, highlighted in cyan.`, twins: 'There are two edges of this colour, and they are identical: take the easier one.',
  here: (c, at) => `The ${c} edge, highlighted in pink, is ${AT[at]}.`, goesUp: 'The moves take it up to the top front.',
  low: c => `The ${c} edge, highlighted in pink, must come to the middle layer, to the front right or the front left.`, touches: m => (BOTTOM[bare(m)] ? `Turn the bottom corner at the ${BOTTOM[bare(m)]}.` : `Turn corner ${bare(m)}, at the bottom.`), firstTo: 'From here it takes two corners, one after the other.', goOn: 'The same edge, highlighted in pink, goes on.', safe: 'Corners at the bottom never move the layer at the top.',
  wrongPlace: c => `Both ${c} edges are at the top. This one, highlighted in pink, is in a wrong place.`, takeOut: 'The moves take it down to the middle layer.', holdAgain: 'Now hold the place to fill, highlighted in cyan, at the top front again.',
  long: c => `The ${c} middle edge, highlighted in pink, belongs between the two ${c} corners, highlighted in cyan.`, holdLong: side => `Hold these two corners at the front ${side}.`, goesDown: { left: 'The moves bring it down to the front left.', right: 'The moves bring it down to the front right.' }, isAt: p => `The edge is ${AT[p]}.`,
  twice: 'This needs the same moves twice. The first time, they bring it to the top front.', again: { left: 'The same moves again bring it down to the front left.', right: 'The same moves again bring it down to the front right.' },
  noLong: 'No middle edge is at the top, and this one, highlighted in pink, is in a wrong place.', next: { left: 'Its place, highlighted in cyan, is the next one to the left.', right: 'Its place, highlighted in cyan, is the next one to the right.' }, outLong: 'Its place is on the opposite side. The moves bring it to the top first.',
  four: 'All four edges at the top have the wrong colour.', fourDo: 'Do these moves once, from any side, and count again.', still: 'Still all four are wrong. Do the same moves once more.',
  three: 'Three have the wrong colour. The correct one, highlighted in cyan, must be at the back.', only: 'Look only at the colours: an edge is correct when the corner on its right has the same one.',
  round: { right: 'The edge in front, highlighted in pink, has the colour of the corner at the back right: it goes to the right.', left: 'The edge in front, highlighted in pink, has the colour of the corner at the front left: it goes to the left.' }, circle: 'The moves take the three round: then all are in their places.',
  two: 'Two edges, highlighted in pink, are swapped.', neighbours: 'They are neighbours: hold them at the top front and the top left.', opposite: 'They are opposite each other: hold them at the top left and the top right.',
  twoDo: 'These six moves put both in their places.', whyTwo: 'They also exchange two identical edges, one below and one above. Nobody sees that.', oppositeDo: 'The moves make them neighbours.', nowTwo: 'Now the two, highlighted in pink, are neighbours, at the top front and the top left. Keep this hold.',
  solved: 'The barrel is solved. Well done!', none: 'The guide has no answer for this barrel.',
};
const O = at => ({ at, colour: 'orange' }), C = at => ({ at, colour: 'cyan' });
/** Which pieces have their colour in this part, on this barrel; the others are grey. The layer that is done stays coloured. */
export const matters = (part, barrel) => piece => {
  const at = barrel.where(piece), corner = piece.length === 3, long = !corner && !'UD'.includes(piece[0]), edge = !corner && !long;
  return { '1a': corner && at[0] === 'U', '1b': corner ? at[0] === 'U' : edge, '2a': corner || at[0] === 'D', '2b': corner || long || at[0] === 'D', 3: true }[part];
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
    barrel = barrel.copy().turn(turn.join(' ')); pages.push({ stage, round, count: stage === 'start' || p.done || turn.includes('flip') ? null : count(stage, cube), wait: true, ...p, before, marks, turn, cube, after: barrel.copy(), sides: sidesFor(all) });
  };
  const turns = (row, arrows = true) => words(row).map(m => ({ move: m, say: isWhole(m) ? SAY.turnTo[m] : SAY.move(m), ...(arrows ? { arrows: [['turn', m]] } : {}) })), before = (marks, hold) => marks.map(m => ({ ...m, at: words(inverse(hold)).reduce(moved, m.at) }));
  /** A recipe, and the arrows that say what it will do: this piece goes there; in Step 3 each of the three to the next place, or the two that are swapped. */
  const goes = (a, at) => { const to = p => words(a.moves).reduce(moved, p); return a.case.startsWith('two') ? ['swap', 'UL', at] : a.step === '3' ? ['round', 'UF', to('UF'), to(to('UF'))] : ['to', at, to(at)]; };
  const row = (title, at, acts, a) => { const arrows = [goes(a, at)], told = slow ? [{ say: known.has(a.moves) ? SAY.same : SAY.moves, arrows }] : [], [one, ...rest] = turns(a.moves, false); known.add(a.moves); page({ title: a.moves, sequence: words(a.moves), name: title, big: true, together: true, case: a.case, acts: [...acts, ...told, slow ? one : { ...one, arrows }, ...rest] }); };

  /** Before a corner turns or is named for the first time: where it is; with the very first one, which way it goes. */
  const where = list => why(...[...new Set([list].flat().map(bare))].filter(n => CORNER[n] && !known.has('corner ' + n)).flatMap(n => { const begins = !Object.keys(CORNER).some(k => known.has('corner ' + k)); known.add('corner ' + n); return [SAY.corner(n), ...(begins ? [SAY.clock(n)] : [])]; }));
  /** One turn of a corner; one without a letter has words in the heading. */
  const single = (a, name) => (CORNER[bare(a.moves)] ? { title: a.moves, sequence: words(a.moves), name, big: true, together: true, case: a.case } : { title: `Bottom corner, ${BOTTOM[bare(a.moves)]}`, name, case: a.case });

  const title = { bank: 'The barrel you chose', scramble: 'The scrambled barrel' }[from] || 'Your barrel', ready = barrel.solved();
  if (!open) page({ title, acts: ready ? [SAY.cube[from], SAY.ready] : [SAY.cube[from], ...(from === 'bank' ? [] : [SAY.like]), ...why(SAY.plan), SAY.start], end: ready });
  if (ready) return pages;
  let list; try { list = solve(barrel, recipes, first, !!open?.over); } catch (e) { if (!(e instanceof NoAnswer)) throw e; page({ title: 'No answer', acts: [SAY.none], end: true, none: true }); return pages; }
  let over = !list.some(a => a.hold.includes('flip'));                  // is the barrel turned over already, or is there nothing left after the first layer?
  for (const part of PARTS.slice(PARTS.indexOf(first))) {
    stage = part; const does = list.filter(a => a.step === part), name = STAGES[part][1];
    if (part === '2a' && !over) { round++;                                      // the whole turn that the engine noted before the next thing it does: first as far as the turning over, here
      const next = list.find(a => a.hold.includes('flip')), n = { '': 0, y: 1, y2: 2, "y'": 3 }, [there, rest] = next.hold.split('flip').map(m => n[m.trim()]);
      next.hold = ['', 'y', 'y2', "y'"][(rest - there + 4) % 4]; over = true;      // y and then over = over and then y': one turn of the whole barrel, not two
      page({ title: 'Turn it over', acts: [SAY.over['1b'], ...turns('flip')], over: true });
    }
    if (part === '3' && !does.length) break;
    round++; if (!open || open.stage !== part || open.intro) page({ title: name, intro: true, already: !does.length, acts: [SAY.step[part], ...why(SAY.goal[part]), ...(part === '1a' ? [...why(SAY.flatSide), ...once(SAY.grey)] : []), ...(part === '2a' ? [{ say: SAY.locked, signs: true }] : part === '3' ? [{ say: SAY.ticks, signs: true }] : []), ...(does.length ? [] : [SAY.already[part]])] });
    let colour = null;
    for (const a of does) {
      const { about, hold } = a, fresh = part === '1b' && colour !== about.colour; if (fresh || part !== '1b') round++; colour = about.colour; const held = marks => before(marks, hold);
      if (a.case === 'corner turned') { const m = [O('UFR')]; page({ ...single(a, name), acts: [{ say: SAY.twisted, marks: held(m) }, ...turns(hold), ...where(a.moves), ...why(SAY.until), ...(about.times === 2 ? once(SAY.bothWays) : []), ...turns(a.moves)] }); continue; }
      if (part === '1b') {
        const goal = C(about.goal), edge = O(about.edge), n = { '': 0, y: 1, y2: 2, "y'": 3 };
        if (fresh) {                                                     // the place to fill at the top front, as the page says it; then from there
          const g = words(inverse(hold)).reduce(moved, about.goal), to = { UF: '', UL: 'y', UB: 'y2', UR: "y'" }[g]; page({ title: 'The place to fill', acts: [...turns(to), ...where('R'), { say: SAY.belongs(about.colour), marks: [C('UF')] }, ...once(SAY.twins)] });
          a.hold = ['', 'y', 'y2', "y'"][(n[hold] - n[to] + 4) % 4];
        } else if (hold && about.goal === 'UF') { page({ title: 'The place to fill', acts: [{ say: SAY.holdAgain, marks: held([goal]) }, ...turns(hold)], wait: slow }); a.hold = ''; }
        if (a.case === 'lower down') page({ ...single(a, name), acts: [{ say: about.part ? SAY.goOn : SAY.low(about.colour), marks: [goal, edge] }, ...(about.of > 1 && !about.part ? why(SAY.firstTo) : []), ...where(a.moves), { say: SAY.touches(a.moves), arrows: [['to', about.edge, about.to]] }, ...once(SAY.safe), ...turns(a.moves, false)] });
        else if (a.case === 'wrong place') row(name, 'UF', [{ say: SAY.wrongPlace(about.colour), marks: before([goal, edge], a.hold) }, ...turns(a.hold), ...where(words(a.moves)), SAY.takeOut], a);
        else row(name, about.edge, [{ say: SAY.here(about.colour, about.edge), marks: [goal, edge] }, ...where(words(a.moves)), ...why(SAY.goesUp)], a);
      } else if (part === '2b') {
        const side = about.goal === 'FL' ? 'left' : 'right', place = [O(about.edge), C(about.goal)];
        if (a.case === 'opposite') row(name, 'FR', [{ say: SAY.noLong, marks: held([O('FR')]) }, ...turns(hold), ...where(words(a.moves)), SAY.outLong], a);
        else if (a.case.startsWith('front')) row(name, about.edge, [{ say: SAY.noLong, marks: held([O(about.edge)]) }, ...turns(hold), ...where(words(a.moves)), { say: SAY.next[side], marks: place }], a);
        else if (about.part) row(name, about.edge, [{ say: SAY.again[side], marks: place }], a);
        else {
          page({ title: 'Hold its corners in front', acts: [{ say: SAY.long(about.colour), marks: held([O(about.edge), C('U' + about.goal), C('D' + about.goal)]) }, ...(hold ? [SAY.holdLong(side), ...turns(hold)] : [])], wait: slow });
          row(name, about.edge, [{ say: SAY.isAt(about.edge), marks: place }, ...where(words(a.moves)), ...(about.of ? [SAY.twice] : why(SAY.goesDown[side]))], a);
        }
      } else if (a.case === 'four wrong') row(name, 'UF', [...turns(hold), SAY.four, ...once(SAY.only), ...where(words(a.moves)), SAY.fourDo], a);
      else if (a.case === 'still four wrong') row(name, 'UF', [SAY.still], a);
      else if (a.case.startsWith('two')) {
        const swapped = [O(a.case.endsWith('opposite') ? 'UR' : 'UF'), O('UL')];
        if (!about.after) page({ title: 'Two are swapped', acts: [{ say: SAY.two, marks: held(swapped) }, ...once(SAY.only), a.case.endsWith('opposite') ? SAY.opposite : SAY.neighbours, ...turns(hold)], wait: slow, case: a.case });
        if (a.case.endsWith('opposite')) row(name, 'UR', [{ say: SAY.oppositeDo, marks: swapped }, ...where(words(a.moves))], a);
        else row(name, 'UF', [...(about.after ? [{ say: SAY.nowTwo, marks: swapped }] : []), ...where(words(a.moves)), { say: SAY.twoDo, marks: swapped }, ...why(SAY.whyTwo)], a);
      } else { const to = a.case.endsWith('right') ? 'right' : 'left'; page({ title: 'Three are wrong', acts: [{ say: SAY.three, marks: held([C('UB')]) }, ...once(SAY.only), ...turns(hold)], wait: slow }); row(name, 'UF', [{ say: SAY.round[to], marks: [O('UF'), C(to === 'right' ? 'UR' : 'UL')] }, ...where(words(a.moves)), ...why(SAY.circle)], a); }
    }
    if (slow && does.length && part[0] === '2') page({ title: name, acts: [SAY.over[part]], over: true, wait: false });
  }
  stage = '3'; round++; page({ title: 'Solved!', acts: [SAY.solved], end: true, done: true, wait: false });
  return pages;
}

/** What a turn is called in a sentence: its letter, or the place of a corner that has none. */
export const turnName = m => (BOTTOM[bare(m)] ? `the bottom corner at the ${BOTTOM[bare(m)]}` : m);
/** The way back for "I'm lost": every look that the barrel had, the newest first: {step, done (turns of that page), cube}. */
export function history(steps, at) {
  const out = [];
  for (let i = at; i >= 0; i--) for (let done = steps[i].turn.length; done >= 0; done--) { const cube = steps[i].cube.copy().turn(steps[i].turn.slice(0, done).join(' ')); if (out.at(-1)?.cube.key !== cube.key) out.push({ step: i, done, cube }); }
  return out;
}
