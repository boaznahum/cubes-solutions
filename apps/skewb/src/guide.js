// Turns the solution (engine.js) into steps for the reader. Every step: what is said, what to turn, what to see. It is data: tests read it too.
// acts, in order: a sentence; {say, marks, rest}: these outlines fade in while it is said, rest: then time to look; {move, say, arrows}: first the
// sentence, with an arrow, then the turn. A pink outline goes with its piece when the Skewb turns, a cyan one is a place and stays.
// {say, show}: turns that only show something and end where they began; the reader doesn't do them, and they are not in `turn`.
// Two ways. "beginner": with the reasons. "advanced": what to do.
import { whole } from './cube.js';
import { STEPS, next } from './engine.js';
import { carried } from './draw.js';
import { NAMES } from './legal.js';
import { Big, SAY, names } from './say.js';
export { SAY, names };

/** The guide's steps: their number, their name, their place in the guide's page. */
export const STAGES = { white: [1, 'White face', 'step1'], yellow: [2, 'Yellow corners', 'step2'], top: [3, 'Yellow centre', 'step3'], sides: [4, 'Last centres', 'step4'] };
/** Which squares have their colour in this step; the others are grey. A piece is named by its colours; a centre has one. */
const MATTERS = { white: p => p.includes('W'), yellow: p => p.length > 1 || p === 'W', top: p => p.length > 1 || 'WY'.includes(p) };
export const matters = s => MATTERS[s.stage] || null;
const seen = c => (a, f) => c.see(a, f), asks = (c, name) => next(name, [], seen(c));
/** How many white corners are done, or null in the other steps. */
const count = (cube, stage) => { if (stage !== 'white') return null; const h = asks(cube, 'white'); return h.do === 'done' ? 4 : h.done ?? 0; };
/** The first step that isn't done. */
const undone = cube => STEPS.find(s => asks(cube, s).do !== 'done') || null;
/** The turns of the whole Skewb that bring the white centre to the bottom, and in front what the first case wants there. */
export function holding(cube) {
  const down = ['', 'side side', 'side', "side'", "y side", "y' side"].find(m => cube.copy().turn(m).see('D', 'D') === 'W');
  const best = ['', 'y', "y'", 'y2'].map(y => `${down} ${y}`.trim()).find(m => { const c = cube.copy().turn(m), s = undone(c), h = s && asks(c, s); return !h || h.do !== 'hold' || s === 'sides' && h.moves[0] === 'side'; });
  return best ?? down;
}
export const held = cube => cube.copy().turn(holding(cube));

/** On the first page the Skewb moves by itself: the Left corner down and up again, then the Right one. */
const SHOW = ['L', "L'", "R'", 'R'];

/** All steps from this Skewb to the end. Each: {stage, round, count, cube (before the turn), after, turn: [moves], title, acts, before, marks (the outlines at its start and its end), wait, ...}
 *  open: {stage, intro}: begin in this stage, with or without its first words (the reader changed the way). */
export function script(start, rules, way, { from = 'photos', open = null } = {}) {
  const steps = [], cube = open ? start.copy() : held(start), slow = way === 'beginner', known = new Set(), told = new Set(), see = seen(cube);
  let stage = open ? open.stage : 'start', round = 0, played = null, counted = [null, null];
  const step = s => {
    const before = cube.copy(), turn = s.acts.filter(a => a.move).map(a => a.move);
    if (s.over || counted[0] !== round) counted = [round, count(before, stage)];
    turn.forEach(m => cube.turn(m));
    steps.push({ stage, round, count: counted[1], before: [], marks: [], wait: true, ...s, turn, cube: before, after: cube.copy() });
  };
  const after = (marks, moves) => moves.reduce(carried, marks), orange = ats => ats.map(at => ({ at, colour: 'orange' })), road = (at, to) => [{ at: to, colour: 'cyan' }, ...orange([at])];
  const turns = moves => moves.map(m => ({ move: m, say: SAY.move[m], arrows: [['turn', m]] })), hands = (moves, say) => moves.map(m => ({ move: m, say: say || SAY.turnTo[m], arrows: [['hands', m]] }));
  /** Only the beginner hears these; only the first time. */
  const why = (...l) => (slow ? l.flat().filter(Boolean) : []), once = t => { if (known.has(t)) return []; known.add(t); return why(t); };

  /** A case: words[k] before its part number k. arrows: {part number: what it does}, a piece on its way to its place (#265), with the last words before that part, or with its first turn if there are none. A row of moves is one page (#259): first the words and the arrows, what the moves will do; then all of them, one after the other. */
  function play(name, parts, words, marks, { tail = null, arrows = {} } = {}) {
    parts.forEach((moves, k) => {
      const row = moves.join(' '), last = k === parts.length - 1, sum = parts.length > 1 ? `${k + 1} of ${parts.length}` : '', say = (words[k] || []).filter(Boolean), done = why(last && tail), base = { name, sum, rule: played };
      const lead = say.map((t, i) => ({ ...(typeof t === 'string' ? { say: t, ...(!k && !i ? { marks } : {}) } : t), ...(arrows[k] && i === say.length - 1 ? { arrows: arrows[k] } : {}) }));
      const row1 = turns(moves); if (arrows[k] && !lead.length) row1[0].arrows = arrows[k];
      if (whole(moves[0])) { step({ ...base, title: 'Turn half round', acts: [...lead, ...hands(moves)], before: marks, marks: after(marks, moves), wait: slow }); marks = after(marks, moves); return; }
      const fresh = slow && moves.length > 1 && !known.has('row ' + row), again = slow && moves.length > 1 && !fresh && !k && !told.has(row);
      known.add('row ' + row); if (again) told.add(row);
      Object.assign(base, { big: true, sequence: moves });
      step({ ...base, title: row, acts: [...lead, ...(again ? [SAY.same] : fresh ? [SAY.moves, { rest: true }] : []), ...row1, ...done], together: true, before: marks, marks: after(marks, moves), wait: slow || last }); marks = after(marks, moves);
    });
  }

  if (!open) {
    const over = cube.solved(), todo = undone(cube), done = way === 'advanced' && !over ? STEPS[STEPS.indexOf(todo) - 1] : null;
    step({ title: { bank: 'The Skewb you chose', scramble: 'The scrambled Skewb' }[from] || 'Your Skewb', acts: over ? [SAY.cube[from], SAY.ready] : [SAY.cube[from], { say: SAY.two, show: SHOW }, SAY.facing(NAMES[see('D', 'D')], NAMES[see('F', 'F')]), ...(done ? [SAY.from[done]] : []), ...why(SAY.plan), SAY.start], end: over });
    if (over) return steps;
  }
  const ready = open || slow ? 0 : STEPS.indexOf(undone(cube));      // the steps that the first words have spoken of already
  for (const name of STEPS.slice(open ? STEPS.indexOf(open.stage) : ready)) {
    if (cube.solved()) break;
    stage = name; round++;
    const title = STAGES[name][1], now = { mine: null, piece: null, last: null };
    let hit = next(name, rules, see, null);
    if (!(open && open.stage === name && !open.intro)) {
      if (hit.do === 'done') { step({ title, acts: [SAY.step[name], SAY.already[name]], intro: true, wait: false }); continue; }
      const n = count(cube, name);
      step({ title, acts: [SAY.step[name], ...why(SAY.goal[name]), ...(MATTERS[name] ? once(SAY.grey) : []), ...why(n && SAY.some(n), name === 'yellow' && SAY.inPlace), ...('yellow sides'.includes(name) ? once(SAY.signs).map(t => ({ say: t, signs: true })) : [])], intro: true });      // what the signs mean, where they come first
    }
    for (let n = 0; hit.do !== 'done'; n++) {
      if (hit.do === 'none') { round++; step({ title: 'No answer', acts: [SAY.no], end: true, none: true }); return steps; }
      if (n > 40) throw new Error('no end');
      played = hit.rule || null;
      ({ white, yellow, top, sides })[name](hit, now);
      now.last = hit.do === 'case' ? hit.rule.case : hit.do; now.mine = hit.mine ?? null;
      hit = next(name, rules, see, now.mine);
    }
    if (slow && SAY.over[name]) round++, step({ title, acts: [SAY.over[name]], over: true, wait: false });
  }
  stage = 'sides'; round++;                                             // the closing words are a sub-step of their own (issue 83)
  step({ title: 'Solved!', acts: [SAY.solved], end: true, done: true, wait: false });
  return steps;

  // ---- One answer of the engine -> steps for the reader

  /** Step 1: one white corner after the other. */
  function white(hit, now) {
    if (hit.turned) {                                                    // the corner that is done goes to the left: the next one begins
      const [m] = hit.moves, marks = orange([['DRF', 'DLF', 'DLB', 'DRB'][{ y: 0, y2: 3, "y'": 2 }[m]]]), too = now.done !== undefined && hit.done > now.done + 1; round++; now.piece = null; now.turned = true;      // too: the next corner was right already
      step({ title: 'The next corner', acts: slow ? [...(too ? [{ say: SAY.too, marks }, SAY.turnTo[m]] : [{ say: SAY.turnTo[m], marks }]), ...hands(hit.moves, SAY.left)] : hands(hit.moves), before: slow ? [] : marks, marks: after(marks, hit.moves), wait: slow }); return;
    }
    now.done = hit.done;
    const what = Big(names(hit.piece).join('-')) + ' corner', marks = road(hit.at, hit.to), first = hit.piece !== now.piece, side = NAMES[see('DLF', 'F')];
    if (first) {
      if (!now.turned) round++; now.turned = false; now.piece = hit.piece; now.last = null;
      const hold = hit.do === 'hold' ? hit.moves : [];
      step({ title: what, acts: [...why(hit.done && SAY.finds(side)), { say: hit.first && slow ? SAY.any(names(hit.piece)) : SAY.now(names(hit.piece)), marks: slow ? orange([hit.at]) : marks, rest: true }, ...(hold.length ? [...hands(hold)] : []),
        ...(slow || !known.has(SAY.place) ? [{ say: SAY.place, marks: [{ at: 'DRF', colour: 'cyan' }, ...after(orange([hit.at]), hold)] }] : [])], marks: [{ at: 'DRF', colour: 'cyan' }, ...after(orange([hit.at]), hold)], wait: slow });
      known.add(SAY.place); if (hold.length) return;
    }
    const c = hit.rule.case;
    if (c === 'back') return play(what, hit.rule.parts, [why(SAY.back)], marks, { arrows: { 1: [['corner', 'DRF', 'ULF']] } });
    if (c === 'bring') return play(what, hit.rule.parts, [why(SAY.bring[hit.at])], marks, { arrows: { 0: [['corner', hit.at, 'DRF']] }, tail: cube.copy().turn(hit.moves.join(' ')).see('DRF', 'D') === 'W' ? SAY.good : null });
    return play(what, hit.rule.parts, [why(!now.last && SAY.there, SAY.white[hit.rule.shows.split(' ')[1]], SAY.twist)], marks, { tail: SAY.good });
  }

  /** The words before a sledgehammer: its name, the first time with "is called". */
  function hammer() { const t = known.has('sledge') || !slow ? SAY.sledge.again : SAY.sledge.first; known.add('sledge'); return t; }

  /** Step 2: none, two or all four show yellow. */
  function yellow(hit, now) {
    const n = hit.up.length, name = n ? 'Two with yellow on top' : 'No yellow on top', marks = orange(hit.pair);
    if (now.last !== 'hold') {
      round++; const hold = hit.do === 'hold' ? hit.moves : [];
      step({ title: name, acts: [...once(SAY.many).flatMap(t => [t, { rest: true }]), SAY.up[n], { say: n ? SAY.twisted : SAY.pair, marks, rest: true }, ...hands(hold)], marks: after(marks, hold), wait: slow });
      if (hold.length) return;
    }
    play(name, hit.rule.parts, [[hammer()]], marks, { tail: n ? SAY.none : SAY.all });
  }

  /** The star algorithm: the sledgehammer, half round, the sledgehammer again. The three centres that change places are orange, from its first sentence to its last turn. `own`: outlines that stay as they are (step 3: the yellow centre, and cyan its place); the others are only `along` then. */
  function star(name, hit, before, own, tail) {
    const first = !known.has('star'), marks = [...own, ...orange(['B', 'U', 'F'].filter(at => !own.some(m => m.colour === 'orange' && m.at === at))).map(m => (own.length ? { ...m, along: true } : m))], says = t => ({ say: t, marks });
    known.add('star'); known.add('sledge'); play(name, hit.rule.parts, [[...before, ...(first ? [says(SAY.star), ...why(SAY.three)] : [says(SAY.starAgain)])], why(SAY.half), why(SAY.second)], marks, { tail, arrows: { 0: [['centre', 'B', 'U'], ['centre', 'U', 'F'], ['centre', 'F', 'B']] } });
  }

  /** Step 3: the yellow centre to the back, then the star algorithm. */
  function top(hit, now) {
    const marks = road(hit.at, 'U'), name = 'The yellow centre';
    if (now.last !== 'hold') {
      round++; const hold = hit.do === 'hold' ? hit.moves : [];
      step({ title: name, acts: [{ say: SAY.here, marks: orange([hit.at]), rest: true }, ...why(hold.length && SAY.toBack), ...hands(hold)], marks: after(orange([hit.at]), hold), wait: slow });
      if (hold.length) return;
    }
    star(name, hit, [], marks, SAY.onTop);
  }

  /** Step 4: none matches, or one. On its side for the star algorithm. */
  function sides(hit, now) {
    if (hit.stand) return step({ title: 'Stand it up', name: 'None matches', acts: hands(hit.moves, SAY.stand), wait: slow });
    const n = hit.mine === 'one' ? 1 : 0, name = n ? 'One matches' : 'None matches', lay = hit.moves[0] === 'side';
    if (hit.right && now.last !== 'hold' || hit.right && now.mine !== hit.mine) {
      round++; const marks = orange(hit.right), hold = !lay ? hit.moves : [];
      step({ title: name, acts: [...once(SAY.match).flatMap(t => [t, { rest: true }]), marks.length ? { say: SAY.fits[1], marks, rest: true } : SAY.fits[0], ...why(!n && SAY.once), ...(n ? why(hold.length && SAY.right) : []), ...hands(hold)], marks: after(marks, hold), wait: slow });
      if (hold.length) return;
    }
    if (lay) { const marks = orange(hit.right); step({ title: 'Lay it on its side', name, acts: [...hands(hit.moves), ...why(n ? SAY.down : SAY.rest)], before: marks, marks: after(marks, hit.moves), wait: slow }); return; }
    const marks = orange([hit.at || 'U']);
    if (hit.half) { step({ title: 'Turn half round', name, acts: [{ say: SAY.look, marks, rest: true }, ...why(SAY.behind), ...hands(hit.moves)], before: [], marks: after(marks, hit.moves), wait: slow }); now.looked = true; return; }
    star(name, hit, n ? [...(now.looked ? [] : [{ say: SAY.look, marks, rest: true }, ...why(SAY.front)]), ...why(SAY.last)] : [], [], null);
  }
}

/** The way back for "I'm lost": every look that the Skewb had, the newest first: {step, done (turns of that step), cube}. */
export function history(steps, at) {
  const out = [], look = c => JSON.stringify(c.colours);
  for (let i = at; i >= 0; i--) for (let done = steps[i].turn.length; done >= 0; done--) {
    const cube = steps[i].cube.copy().turn(steps[i].turn.slice(0, done).join(' '));
    if (!out.length || look(out[out.length - 1].cube) !== look(cube)) out.push({ step: i, done, cube });
  }
  return out;
}
