// The solution, as the guide's page tells it (guides/bandaged-3x3-tiles/README.md, "The story"; the tables are those of model.py there). It asks only what a reader sees: where the arms point, which sides are free, where a pair lies.
// test/same_solution.py plays both and compares every turn.
import { CELLS, kind, pieceOf } from './cube.js';

export const SIX = "R B U R' F' U'", SIX_BACK = "U F R U' B' R'";
const inverse = s => s.split(' ').reverse().map(m => (m[1] === '2' ? m : m[1] ? m[0] : m + "'")).join(' ');
export const CIRCLES = { 'white-green': "U' R B U R' F' U F R U' B' R'", yellow: "R U F R U' B' R' B U R' F' U'", last: SIX + " F R2 B' R2" };
for (const [k, s] of Object.entries({ ...CIRCLES })) CIRCLES[k + ' back'] = inverse(s);
export const ARM_LIST = { U: 'BRLF', R: 'BUDF', F: 'LDRU', B: 'LDRU' }, SIDE_ORDER = 'FRBU';
const [WGR, WGO, YGR, YGO, YBR, YBO, WBR] = ['white-green-red', 'white-green-orange', 'yellow-green-red', 'yellow-green-orange', 'yellow-blue-red', 'yellow-blue-orange', 'white-blue-red'];
/** Steps 2 and 3: the first pair waits at the place of the second, the second goes to the gate, then the circle. */
export const TOGETHER = { 'white-green': { first: WGR, second: WGO, gate: YGR }, yellow: { first: YGO, second: YBR, gate: YBO } };
export const TO_WAIT = {
  'white-green': { [YGR]: ['white-green'], [WGR]: ['white-green back'], [YBO]: ['last back', 'white-green'], [WBR]: ['last', 'white-green'], [YBR]: ['yellow back', 'last back', 'white-green'], [YGO]: ['yellow', 'last back', 'white-green'] },
  yellow: { [YBO]: ['yellow'], [YGO]: ['yellow back'], [YGR]: ['last', 'yellow'], [WBR]: ['last back', 'yellow'] },
};
export const TO_GATE = {
  'white-green': { [YBO]: ['last back'], [WBR]: ['last'], [YBR]: ['yellow back', 'last back'], [YGO]: ['yellow', 'last back'], [WGR]: ['white-green', 'last', 'white-green back', 'last back'] },
  yellow: { [YGR]: ['last'], [WBR]: ['last back'], [YGO]: ['yellow', 'last back', 'yellow back', 'last'] },
};
const TURNING = 'UFRB', LONG = { W: 'white', Y: 'yellow', B: 'blue', G: 'green', R: 'red', O: 'orange' };
export const free = cube => [...TURNING].filter(f => !cube.blocked(f));
/** The two squares of the arm of side f on it, and the edge's other square */
export const armOf = (cube, f) => { const edge = cube.long()[f + '22']; return [f + '22', ...pieceOf(edge)]; };
/** The side that the arm of side f points at */
export const pointsAt = (cube, f) => armOf(cube, f).find(id => id[0] !== f)[0];
/** The name of a corner by its colours: white or yellow first, then blue or green, then red or orange */
const named = (cube, ids) => ['WY', 'BG', 'RO'].map(two => LONG[ids.map(id => cube.colours[id]).find(c => two.includes(c))]).join('-');
const CORNERS = [...new Set(CELLS.filter(id => kind(id) === 'corner').map(id => pieceOf(id).join()))].map(t => t.split(','));

/** solved: the guide's solved cube. {solve, squaresAt, whereIs, homeShape} */
export function engine(solved) {
  const placeAt = Object.fromEntries(CORNERS.map(ids => [named(solved, ids), ids])), arms = Object.fromEntries([...TURNING].map(f => [f, pointsAt(solved, f)]));
  /** All squares of the pair's place, or of where a pair is now */
  const withEdge = (cube, ids) => { const l = cube.long(); return [...ids, ...pieceOf(l[ids.find(id => l[id])])]; };
  const squaresAt = place => withEdge(solved, placeAt[place]);
  /** The place where a pair lies, when the shape is that of the solved cube */
  const whereIs = (cube, pair) => named(solved, CORNERS.find(ids => named(cube, ids) === pair));
  const homeShape = cube => { const f = free(cube); return 'UFR'.split('').every(x => f.includes(x)) && [...TURNING].every(x => pointsAt(cube, x) === arms[x]); };
  /** What to do, in parts, each step with a 'begin' (if there is anything to do) and a 'done': {stage, kind, before: the cube, moves, ... what the sentence needs} */
  function solve(start) {
    const parts = []; let cube = start.copy();
    const part = (stage, kind, seq, more = {}) => { if (kind !== 'done' && !parts.some(p => p.stage === stage)) parts.push({ stage, kind: 'begin', before: cube.copy(), moves: [] }); const before = cube.copy(), moves = seq ? seq.split(' ') : []; if (seq) cube.turn(seq); parts.push({ stage, kind, before, moves, ...more }); };
    // step 1
    for (let came = null, n = 0; !homeShape(cube); n++) {
      if (n > 60) throw new Error('the shape never comes');
      const all = [...SIDE_ORDER].filter(f => free(cube).includes(f)), can = all.filter(f => f !== came), side = can[0] || came, stops = [];
      for (const m of [side, side + '2', side + "'"]) { const c = cube.copy().turn(m); if (free(c).length > 1) stops.push({ m, at: pointsAt(c, side), home: homeShape(c) }); }
      const home = stops.find(s => s.home), stop = home || [...stops].sort((a, b) => ARM_LIST[side].indexOf(a.at) - ARM_LIST[side].indexOf(b.at))[0];
      part('shape', stop ? 'turn' : 'leave', stop?.m, { side, came, can: can.length ? can : [came], stops: stops.length, at: stop?.at, home: !!home }); came = side;
    }
    part('shape', 'done');
    // steps 2 and 3
    for (const [stage, { first, second, gate }] of Object.entries(TOGETHER)) {
      const at = p => whereIs(cube, p), go = (kind, pair, to, names) => names.forEach((circle, i) => part(stage, kind, CIRCLES[circle], { pair, from: at(pair), to, circle, nr: i + 1, of: names.length }));
      if (at(first) !== first || at(second) !== second) {
        if (at(first) !== second) go('wait', first, second, TO_WAIT[stage][at(first)]);
        if (at(second) !== gate) go('gate', second, gate, TO_GATE[stage][at(second)]);
        part(stage, 'home', CIRCLES[stage], { first, second, gate, circle: stage });
      }
      part(stage, 'done');
    }
    // step 4
    const at = whereIs(cube, YGR); if (at !== YGR) { const circle = at === YBO ? 'last back' : 'last'; part('last', 'last', CIRCLES[circle], { pair: YGR, from: at, to: YGR, circle }); }
    part('last', 'done');
    return parts.filter(p => p.kind !== 'done' || p.stage === 'last' || parts.some(q => q.stage === p.stage && q.moves.length));      // a step with nothing to do has no page; the last page always comes
  }
  return { solve, squaresAt, whereIs, homeShape, pairAt: (cube, pair) => withEdge(cube, CORNERS.find(ids => named(cube, ids) === pair)) };
}
