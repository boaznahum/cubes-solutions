// THE solution: the guides' steps, and nothing more. The app and the stress test both use this file.
// It gets the cases (page.js, simple.js), the step the reader is in, and what a reader sees (eyes): square(id) = the colour of one square, edge(place) = the
// colours of its two pieces, on an upright edge first the lower one, see(place, face) = what a 3x3 shows there: a joined pair is one edge, a whole centre one centre, and null where it is not whole.
// It gets no cube: it can't try a sequence or look ahead. It says ONE thing to do; after that it is asked again.
//   {do: 'hold', moves}   turn the whole cube
//   {do: 'set', moves}    turn a layer until something is where it must be
//   {do: 'case', rule, moves, before, after}   a case of a guide. before: what brings the pieces to their places for it (z, x, F, D); after: the whole cube back
//   {do: 'again', step}   back to an earlier step: the pairs after the short sequence for A, the cross's side colours after B
//   {do: 'done'}          the step is over
//   {do: 'none'}          the guides have no answer
// The 3x3 steps are engine3.js; here only what the 4x4 guide says about them.
import { next as next3, STEPS as STEPS3 } from './engine3.js';
import { carry } from './cube.js';

export const STEPS = ['centres', 'pairs', ...STEPS3];
const FACES = 'FRBLUD', OPPOSITE = { W: 'Y', Y: 'W', B: 'G', G: 'B', R: 'O', O: 'R' };
const ROUND = { F: 'B', B: 'F', R: 'L', L: 'R', U: 'D', D: 'U' };
const MIDDLE = Object.fromEntries([...FACES].map(f => [f, ['22', '23', '32', '33'].map(x => f + x)]));
const SIDES = ['F', 'R', 'B', 'L'], TURNS = ['', "'", '2'];

// What the eye follows: which square comes to this one when these turns are done. Only for turns that bring something into place, never for a sequence.
const BACK = {};
const back = m => (BACK[m] = BACK[m] || Object.fromEntries(Object.entries(carry(m)).map(([a, b]) => [b, a])));
const comes = (id, moves) => [...moves].reverse().reduce((x, m) => back(m)[x], id);
const least = (list, cost) => list.reduce((best, x) => { if (!best) return x; const a = cost(x), b = cost(best), n = a.findIndex((v, k) => v !== b[k]); return n >= 0 && a[n] < b[n] ? x : best; }, null);

/** Every way to hold the cube, the one with the fewest turns first. */
const HOLDS = [];
for (const moves of [[], ...['y', 'x', 'z'].flatMap(a => TURNS.map(t => [a + t])), ...['x', 'z'].flatMap(a => TURNS.flatMap(t => TURNS.map(u => [a + t, 'y' + u])))]) {
  const at = Object.fromEntries([...FACES].map(f => [f, comes(f + '22', moves)[0]]));
  if (!HOLDS.some(h => FACES.split('').every(f => h.at[f] === at[f]))) HOLDS.push({ moves, at });      // at: this side comes from that one
}
const hold = (ok, more) => ({ do: 'hold', moves: HOLDS.find(h => ok(h.at)).moves, ...more });

// --- Step 1: the centres ------------------------------------------------------------------------------------------------
// "White first, then yellow on the opposite side, then blue, red and green. Orange is then done too."
function centres(cases, square) {
  const rule = name => cases.find(c => c.case === name), count = (f, colour) => MIDDLE[f].filter(id => square(id) === colour).length;
  const whole = colour => [...FACES].find(f => count(f, colour) === 4);
  const white = whole('W'), yellow = white && whole('Y') === ROUND[white] && ROUND[white];
  // "With yellow on top and blue in front, red is on the right": the side on the right of this one
  const right = f => HOLDS.find(h => h.at.U === yellow && h.at.F === f).at.R;
  const blue = yellow && whole('B'), red = blue && whole('R') === right(blue) && right(blue), green = red && whole('G') === ROUND[blue];
  if (green) return whole('O') ? { do: 'done' } : { do: 'none' };
  const colour = !white ? 'W' : !yellow ? 'Y' : !blue ? 'B' : !red ? 'R' : 'G', closed = [white, yellow, blue, red].filter(Boolean);
  // White on any side, blue on any side round yellow: where there is the most of it; equal: the one in front
  const most = list => least(['F', ...list.filter(f => f !== 'F')].filter(f => list.includes(f)), f => [-count(f, colour)]);
  const home = { W: () => most([...FACES]), Y: () => ROUND[white], B: () => most([...FACES].filter(f => !closed.includes(f))), R: () => right(blue), G: () => ROUND[blue] }[colour]();
  const about = { colour, have: count(home, colour) };
  if (home !== 'F') return hold(at => at.F === home && (!yellow || at.U === yellow), { ...about, side: true });

  const downs = TURNS.map(t => 'z' + t).map(z => [z]), set = [[], ...TURNS.map(t => ['F' + t])].flatMap(f => [[], ...TURNS.map(t => ['D' + t])].map(d => [...f, ...d]));
  const open = z => !closed.includes(comes('D22', z)[0]), sees = (id, moves) => square(comes(id, moves));
  // "A whole row, as long as it brings you two pieces or more." The bottom row in the layer l, the upright row in front in the layer r. Never from a finished side
  const rows = [[], ...downs].filter(open).flatMap(z => set.map(s => [...z, ...s])).map(before => {
    const n = ids => ids.filter(id => sees(id, before) === colour).length; return { before, brings: n(['D22', 'D32']) - n(['F23', 'F33']) };
  }).filter(r => r.brings >= 2);
  const row = least(rows, r => [-r.brings, r.before.filter(m => m[0] === 'z').length, r.before.length]);
  if (row) return play(rule('centre-row'), { ...about, before: row.before, brings: row.brings });
  // "One piece." The hole at the upper left of the front, the piece at the front left of the bottom. First the bottom as it is, then another side to the bottom
  const one = start => least(set.map(s => [...start, ...s]).filter(b => sees('F22', b) !== colour && sees('D22', b) === colour), b => [b.length]);
  for (const z of [[], ...downs]) {
    const before = one(z);
    if (before) return play(rule('centre-one'), { ...about, before, brings: 1 });
  }
  // "At the back: turn z until a side that isn't finished is at the bottom, x, the piece to the front into any hole there, x'"
  const z = [[], ...downs].find(open), before = z && one([...z, 'x']);
  return before ? play(rule('centre-one'), { ...about, before, after: ["x'"], behind: true }) : { do: 'none', ...about };
}
const play = (rule, more = {}) => (rule ? { do: 'case', rule, moves: rule.moves, before: [], after: [], ...more } : { do: 'none', ...more });

// --- Step 2: the pairs --------------------------------------------------------------------------------------------------
/** "Turn the whole cube, or outer layers, until an open edge is at the front left": the shortest way from each place; equal: without the whole cube. */
const TO_LEFT = { FL: [], FR: ['y'], BR: ['y2'], BL: ["y'"], UF: ["F'"], DF: ['F'], UL: ['L'], DL: ["L'"], UB: ["U'", 'L'], DB: ['D', "L'"], UR: ['U2', 'L'], DR: ['D2', "L'"] };
function pairs(cases, { edge }) {
  const rule = (name, at) => cases.find(c => c.case === name && c.at === at), key = p => [...p].sort().join('');
  const EDGES = Object.keys(TO_LEFT), open = EDGES.filter(e => edge(e)[0].join() !== edge(e)[1].join());
  if (!open.length) return { do: 'done' };
  const left = least(open, e => [TO_LEFT[e].length, TO_LEFT[e].filter(m => m[0] === 'y').length]), about = { open: open.length };
  if (left !== 'FL') { const moves = TO_LEFT[left]; return { do: moves.every(m => m[0] === 'y') ? 'hold' : 'set', moves, at: left, to: 'FL', ...about }; }
  // "Its upper piece says the two colours. Find the other piece with these two colours"
  const [front, side] = edge('FL')[1], piece = key([front, side]), at = EDGES.find(e => e !== 'FL' && edge(e).some(p => key(p) === piece));
  Object.assign(about, { piece, at, to: 'FL' });
  if (!at) return { do: 'none', ...about };
  // "Bring it to the front right with outer turns. The front left stays"
  if (at !== 'FR') { const r = rule('edge-right', at); return r ? { do: 'set', rule: r, moves: r.moves, ...about } : { do: 'none', ...about }; }
  // "Is the colour of that piece there the same as on the upper piece at the left? If not", the flip alone first
  const mate = edge('FR').find(p => key(p) === piece);
  return play(rule(mate[0] === front ? 'edge-pair' : 'edge-flip'), about);
}

// --- Step 3: like a 3x3, and its two special cases ----------------------------------------------------------------------
export function next(step, { cases, cases3 }, eyes, mine = null) {
  if (step === 'centres') return centres(cases, eyes.square);
  if (step === 'pairs') return pairs(cases, eyes);
  const { see } = eyes, rule = name => cases.find(c => c.case === name), top = ['UF', 'UR', 'UB', 'UL'];
  if ([...FACES].some(f => !see(f, f))) return { do: 'again', step: 'centres' };
  if (Object.keys(TO_LEFT).some(e => !see(e, e[0]))) return { do: 'again', step: 'pairs' };
  // The white layer is done and below already (a ready cube, or the long sequence for A): nothing to turn over for steps 1 and 2 of the 3x3 guide
  const below = ['DF', 'DR', 'DB', 'DL', 'DFR', 'DBR', 'DBL', 'DFL'];
  if ((step === 'cross' || step === 'corners') && see('U', 'U') === 'Y' && below.every(at => [...at].every(f => see(at, f) === see(f, f)))) return { do: 'done' };
  if (step === 'cross' && see('U', 'U') !== 'W') return hold(at => see(at.U, at.U) === 'W', { over: true });
  if (step === 'up') {
    // "Count the yellow pairs that face up. One or three: this is special case A." "Turn U until a pair that doesn't face up is at the top front"
    const n = top.map(at => see(at, 'U') === 'Y'), up = n.filter(Boolean).length, k = [0, 1, 3, 2].find(i => !n[i]);
    if (up % 2) return k ? { do: 'set', moves: [['', 'U', 'U2', "U'"][k]], flipped: true, up } : play(rule('flipped'), { up, flipped: true });
  }
  if (step === 'places') {
    if (top.some(at => see(at, at[1]) !== see(at[1], at[1]))) return { do: 'again', step: 'sides' };
    // "Count the yellow corners that are in their places. Just two: this is special case B." "Any side can be in front"
    const home = ['UFR', 'UBR', 'UBL', 'UFL'].filter(at => [...at].map(f => see(at, f)).sort().join() === [...at].map(f => see(f, f)).sort().join());
    if (home.length === 2) return play(rule('corner-swap'), { right: home });
  }
  return next3(step, cases3, see, mine);
}
