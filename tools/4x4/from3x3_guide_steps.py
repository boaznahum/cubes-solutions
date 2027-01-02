"""How the rest of apps/4x4/src/guide.js came about: centres, pairs, the special cases, the way back. It changes the guide.js that from3x3_guide_head.py has put in FOLDER.
A record of 2 January 2027 (#351), and a help when the 3x3 app changes: it says what is other here. It stops if a place in the 3x3 app's file isn't found.
The app's own file was changed by hand afterwards, so this never writes into the app, only into FOLDER.
    python3 tools/4x4/from3x3_guide_steps.py FOLDER"""
import os, sys  # noqa: E401
if len(sys.argv) < 2 or "apps" in os.path.abspath(sys.argv[1]).split(os.sep):
    sys.exit("give a folder outside of apps/")
APPS, OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "apps"), sys.argv[1]
t=open(os.path.join(OUT, 'guide.js')).read()
def sub(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:110]); t=t.replace(a,b)
def span(a,b,new):
    global t
    assert t.count(a)==1,(t.count(a),a[:100]); i=t.index(a); j=t.index(b,i); t=t[:i]+new+t[j:]
sub("import { say, tell } from './words.js';","import { say as ours, tell } from './words.js';")
sub("import { SPOT, movedTo } from './spot.js';","import { PLACE_OF, SPOT, movedTo, squares } from './spot.js';")
span("export function script(","  const step = s => {","""export function script(start, rules, way, { from = 'photos', open = null } = {}) {
  const steps = [], cube = start.copy(), slow = way === 'beginner', known = new Set(), told = new Set(), been = new Set(), see = (a, f) => cube.see(a, f), { cases3 } = rules, us = (id, more) => ours(id, more).en;
  let stage = open ? open.stage : 'start', round = 0, played = null, counted = [null, null];       // how many pieces are right, counted when a round begins
""")
sub("steps.push({ stage, round, base, count: counted[1], before: [], marks: [], wait: true, ...s, title: back(s.title, base), name: back(s.name, base), acts: s.acts.map(inReal), turn, cube: real(before, base), after: real(cube, base) });","steps.push({ stage, round, count: counted[1], before: [], marks: [], wait: true, ...s, turn, cube: before, after: cube.copy() });")
sub("orange = ats => ats.map(at => ({ at, colour: 'orange' }));","orange = ats => ats.map(at => ({ at, colour: 'orange' })), pink = (...l) => l.map(ids => ({ ids, colour: 'orange' }));")
sub("whole = moves => moves.map(m => ({ move: m, say: SAY.turnTo[m], arrows: [['layer', m]] }));","""whole = (moves, top) => moves.map(m => ({ move: m, say: m !== 'x2' ? SAY.turnTo[m] || us('hold' + m) : top ? SAY.turnTo[top === 'W' ? 'white' : 'x2'] : us('holdx2'), arrows: [['layer', m]] }));      // top: what the 3x3 steps bring to the top with it""")
span("  const way1 = (marks, moves) =>","  /** A turn that brings something","  const way1 = (marks, moves) => { const spot = m => m.at || PLACE_OF[m.ids[0]], l = marks.filter(m => m.colour === 'orange'), m = l.find(m => spot(after([m], moves)[0]) === 'UL') || l[0]; return m && [['layer', moves[0], spot(m), ...(moves.length > 1 && moves[1][0] === moves[0][0] ? [moves.length] : [])]]; };\n")
span("  if (!open) {\n","  stage = 'twist'; round++;","""  if (!open) {
    const over = cube.solved(), held = see('U', 'U') && see('F', 'F');      // (before the centres are done no side has a colour)
    step({ title: { bank: 'The cube you chose', scramble: 'The scrambled cube' }[from] || 'Your cube', acts: over ? [SAY.cube[from], SAY.ready] : [SAY.cube[from], { rest: true }, ...(held ? [SAY.facing(NAMES[see('U', 'U')], NAMES[see('F', 'F')])] : []), ...why(us('plan')), SAY.start], end: over });
    if (over) return steps;
  }
  let signed = !!open, quiet = open && !open.intro;                   // signed: the signs on the last layer (signs.js) are explained once, where they first come; quiet: this step begins without its words
  for (let n = open ? STEPS.indexOf(open.stage) : 0; n < STEPS.length && !cube.solved();) {
    stage = STEPS[n]; round++; const to = one(stage, quiet); quiet = false;
    if (to === 'none') return steps;
    if (!to) { n++; continue; }
    // after the short sequence for A, and after B: an earlier step once more, and the bar of steps goes back with it
    stage = to; round++; quiet = true; n = STEPS.indexOf(to);
    step({ title: us(to === 'sides' ? 'againSidesName' : 'againPairsName'), acts: tell(stage, { do: 'again', step: to }).map(s => s.en), intro: true, again: true, wait: slow });
  }
""")
i=t.index("  // ---- One answer of the engine"); 
t=t[:i]+'''  /** One step to its end. Gives the step to go back to, 'none' when the guide has no answer, or nothing. */
  function one(name, quiet) {
    const title = STAGES[name][2], own = ['centres', 'pairs'].includes(name), ask = (piece, c = cube) => next(name, rules, eyes(c), piece), now = { piece: null, last: null, side: null, colour: null };
    let hit = ask(null);
    if (!quiet) {
      // the white layer was done from the start: the cube is held with yellow on top
      const c = cube.copy(); if (hit.over) c.turn(hit.moves.join(' '));
      const over = hit.over ? whole(hit.moves, c.see('U', 'U')) : [], k = count(c, name), done = ask(null, c).do === 'done', facing = over.length ? [SAY.facing(NAMES[c.see('U', 'U')], NAMES[c.see('F', 'F')])] : [], again = been.has(name);
      const head = own ? [us(name === 'centres' ? 'step1' : 'step2')] : [...(name === 'cross' && !been.has('cross') ? [us('step3'), ...why(us('goal3'))] : []), SAY.step[name]]; been.add(name);
      if (done) { step({ title, acts: [...head, ...over, own ? us(name === 'centres' ? 'already1' : 'already2') : SAY.already[name]], intro: true, wait: false }); return null; }
      const last = ['up', 'sides', 'places', 'twist'].includes(name), goal = own ? us(name === 'centres' ? 'goal1' : 'goal2') : SAY.goal[name], some = k && (own ? us(name === 'centres' ? 'some1' : 'some2', { n: k }) : SAY.some(k, { cross: 'white edge', corners: 'white corner', middle: 'middle edge' }[name]));
      step({ title, acts: [...head, ...over, ...facing, ...(again ? [] : why(goal)), ...(MATTERS[name] ? once(SAY.grey) : []), ...why(some), ...(name === 'twist' ? [SAY.noTurn(NAMES[see('F', 'F')]), SAY.broken] : []), ...(signed || !last ? [] : [{ say: SAY.signs, signs: true }])], intro: true }); if (last) signed = true;
      hit = ask(null);
    }
    for (let n = 0; hit.do !== 'done'; n++) {
      if (hit.do === 'again') return hit.step;
      if (hit.do === 'none') { round++; step({ title: 'No answer', acts: [SAY.none6], end: true, none: true }); return 'none'; }
      if (n > 99) throw new Error('no end');
      played = hit.rule || null;
      (hit.flipped ? flipped : hit.rule?.case === 'corner-swap' ? swapped : GOAL[name] ? pieces : { centres, pairs, up, sides, places, twist }[name])(hit, now, name);
      now.last = hit.do === 'case' ? hit.rule.case : hit.do;
      hit = ask(now.piece);
    }
    if (slow && (own || SAY.over[name])) round++, step({ title, acts: own ? tell(name, hit).map(s => s.en) : [SAY.over[name]], over: true, wait: false });
    return null;
  }

'''+t[i:]
sub("  /** Steps 1 to 3: one piece after the other. */",'''  /** Centres: first whose turn it is, then a whole row or one piece. The pieces are pink, the places they go to cyan. */
  function centres(hit, now) {
    const { colour } = hit, name = us('centreName', { colour });
    if (now.colour !== colour) {
      const moves = hit.do === 'hold' ? hit.moves : [], home = [...FACES].find(f => goes(f + '22', moves)[0] === 'F'), ids = MIDDLE[home].filter(id => cube.colours[id] === colour), marks = ids.length ? pink(ids) : []; now.colour = colour; round++;
      step({ title: name, acts: [...tell('centres', { ...hit, do: 'hold' }).map(s => ({ say: s.en, marks, rest: true })), ...whole(moves)], marks: after(marks, moves), wait: slow });
      if (moves.length) return;
    }
    if (hit.do === 'hold') return step({ title: name, acts: whole(hit.moves), wait: slow });
    const row = hit.rule.case === 'centre-row', { before, moves, after: home } = hit, title = us(row ? 'rowName' : 'oneName'), words = tell('centres', hit).map(s => s.en), does = hit.behind ? us('one', { colour }) : words.pop(), from = id => Object.keys(carry(moves[0])).find(x => goes(x, before) === id);
    const holes = row ? ['F23', 'F33'] : ['F22'], marks = [{ ids: holes.map(from), colour: 'cyan', sets: true }, ...pink(...(row ? ['D22', 'D32'] : ['D22']).map(id => [from(id)]))];
    round++;
    if (before.length) step({ title: before.join(' '), name: title, big: true, sequence: before, together: true, acts: [...[...words, ...why(us(row ? 'setRow' : 'setOne'))].map((t, i) => (i ? t : { say: t, marks })), ...before.map(m => ('xyz'.includes(m[0]) ? { move: m, say: words.length ? SAY.move(m) : us('hold' + m), arrows: [['layer', m]] } : turns([m])[0]))], before: marks, marks: after(marks, before), wait: slow });
    play(title, [[...moves, ...home]], [[does]], after(marks, before).map(({ sets, ...m }) => m), null, [[['up', SPOT[holes[0]]]]]);
  }
  /** Where a square goes with these turns. */
  function goes(id, moves) { return moves.reduce((x, m) => carry(m)[x], id); }

  /** Pairs: an open edge to the front left, its partner to the front right, perhaps turned round, then joined. */
  function pairs(hit, now) {
    const words = tell('pairs', hit).map(s => s.en), key = p => Object.values(p).map(id => cube.colours[id]).sort().join('');
    if (hit.do !== 'case' && !hit.rule) {
      round++; const marks = pink(squares(hit.at)), name = us('openName');
      if (hit.do === 'set') return set(name, words, hit.moves, marks);
      return step({ title: name, acts: [{ say: words[0], marks, rest: slow }, ...whole(hit.moves)], marks: after(marks, hit.moves), wait: slow });
    }
    if (!now.last || now.last === 'edge-pair') round++;
    const marks = pink(Object.values(AT[hit.at].find(p => key(p) === hit.piece && p !== AT.FL[1])), Object.values(AT.FL[1]));
    if (hit.do === 'set') return set(us('partnerName'), words, hit.moves, marks);
    const join = hit.rule.case === 'edge-pair';
    play(us(join ? 'joinName' : 'flipName'), hit.rule.parts, [words], marks, null, join ? [[['layer', 'd', 'FL']]] : []);
  }

  /** Special case A: count, the pair to the top front, the long sequence or the short one. */
  function flipped(hit, now) {
    const [count, does] = tell('up', hit).map(s => s.en), name = us('caseA'), TOP = ['UF', 'UR', 'UB', 'UL'];
    if (now.last !== 'set') { round++; step({ title: name, acts: [...once(us('noMistake')), { say: count, marks: orange(TOP.filter(at => see(at, 'U') === 'Y')), rest: true }], marks: orange(TOP.filter(at => see(at, 'U') === 'Y')), special: 'A', wait: slow }); }
    if (hit.do === 'set') return set(name, [does], hit.moves, orange([TOP.find(at => goes(AT[at][0].U, hit.moves) === AT.UF.find(p => p.U === goes(AT[at][0].U, hit.moves))?.U)]));
    play(name, hit.rule.parts, [[does]], pink(squares('UF')), null, [[['roll', 'UF', 'F']]]);
  }
  /** Special case B: count, then the front and the back pair change places. */
  function swapped(hit) {
    const [count, does] = tell('places', hit).map(s => s.en), name = us('caseB'); round++;
    step({ title: name, acts: [...once(us('noMistake')), { say: count, marks: orange(hit.right), rest: true }], marks: orange(hit.right), special: 'B', wait: slow });
    play(name, hit.rule.parts, [[does]], pink(squares('UF'), squares('UB')), null, [[['swap', 'UF', 'UB']]]);
  }

  /** The white cross, the white corners, the second layer: one piece after the other. */''')
t=t.replace("names(hit.piece, base)","names(hit.piece)").replace("cube.find(cube.piece(hit.at))","cube.find(cube.piece(hit.at))")
sub("cube.copy().turn(hit.rule.parts.flat().join(' ')).find(cube.piece(hit.at))","find(cube.copy().turn(hit.rule.parts.flat().join(' ')), pieceAt(cube, hit.at))")
sub("c.piece(at), yellow(at)","pieceAt(c, at), yellow(at)")
sub("c.piece(at) !== piece","pieceAt(c, at) !== piece"); sub("c.piece(x) === piece","pieceAt(c, x) === piece")
sub("rules.filter(c => c.case === 'cross-up'","cases3.filter(c => c.case === 'cross-up'")
sub("/** Step 1: the white" ,"/** Step 1: the white") if False else None
open(os.path.join(OUT, 'guide.js'), 'w').write(t)
