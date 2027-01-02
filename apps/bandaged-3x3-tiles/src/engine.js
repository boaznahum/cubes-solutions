// The solution, as the guide's page tells it (guides/bandaged-3x3-tiles/index.html; the tables are those of model.py there). It asks only what a reader sees: where the centres point, which faces turn, where a corner lies.
// A letter is a place, not a colour: U is the top, whatever is there. Steps 2 and 3 are done with the whole cube turned: orange on top, white in front.
// test/same_solution.py plays all shapes and all exchanges on model.py's cube and compares the tables.
import { CELLS, kind, pieceOf } from './cube.js';

const inverse = s => s.split(' ').reverse().map(m => (m[1] === '2' ? m : m[1] ? m[0] : m + "'")).join(' ');
/** Step 1: the moves for each picture of the page, white on top. blue: blue can't be brought to turn; orange: neither orange nor green turns; last: the three centres are right. */
export const PARTS = {
  blue: ["U F R U' R'", "U2 F U2 B' R'", "U2 B U2 R B' R F'", "U2 F' U' R U' B' R'"],
  orange: ["F R' F'", "F R U F' U'", "U' B' R' B' R' U", "F' U F U2 B2 R' U", "F2 R' F' R2 B R2 F'", "F U' R B' R' U R' F'", "U' R B' R' B U B' R2", "F U2 B' U R B' R' U R' F'", "F2 R2 B R2 F' R U F' U'"],
  last: ["R2 B' R2", "R B R'", "U R U' B' R'", "F R2 B R2 F'", "U' R B' R' U", "R2 B U R' U' R'", "R F' U F U' R'", "F U' R U R' F'", "U R' F R F' U'"],
};
/** Steps 2 and 3, orange on top. */
export const LAYER = { loop: "F R U F R' F2 U'", back: "U2 L U' F' L' U' F", front: "U F R U F' U2 R'", straight: "F' U L F U L' U2", top: "R U R' F2 L F L' U' F", swap: "U L F2 R' F L' F2 R F' U'" };
/** The whole cube: to the hold of steps 2 and 3, and back */
export const TO_ORANGE = "y' x'", TO_WHITE = 'x y';
const [WGR, WGO, YGR, YGO, YBR, YBO, WBR] = ['white-green-red', 'white-green-orange', 'yellow-green-red', 'yellow-green-orange', 'yellow-blue-red', 'yellow-blue-orange', 'white-blue-red'];
export const PAIRS = [WGR, WGO, YGR, YGO, YBR, YBO, WBR];
/** A corner after the other: {sub, pair, by: what brings it on, goal: whose home is its launch position (the place from which one move takes it home), or its own home: it needs none, last: the way home from there} */
export const PLAN = [
  { stage: 'bottom', sub: '2.1', pair: YGR, by: 'loop', goal: WGO, last: 'back' }, { stage: 'bottom', sub: '2.2', pair: WBR, by: 'loop', goal: WGR, last: 'front' }, { stage: 'bottom', sub: '2.3', pair: YBR, by: 'loop', goal: YBR },
  { stage: 'bottom', sub: '2.4', pair: WGR, by: 'top', goal: YGO, last: 'swap' }, { stage: 'top', sub: '3', pair: WGO, by: 'top', goal: WGO }];
/** The advanced way, by Jaap Scherphuis, orange on top: the corner that goes home, where it lies, the sequence. */
export const JAAP = {
  [YGR]: { [WGO]: "U2 L U' F' L' U' F", [YGO]: "U L F2 R' F' R U F' L' U2", [YBO]: "F' U L F R U2 L' U R'", [WBR]: "F' U L F U L' U2", [WGR]: "R U F' L F2 U F' L' U2 R'", [YBR]: "R U F' U L F U L' U R'" },
  [YBR]: { [WGO]: "F R U F R' F2 U'", [YGO]: "R U2 F U' R' F' U'", [YBO]: "U F2 R F' U' R' F'", [WBR]: "U F R U F' U2 R'", [WGR]: "R U F R U' R2 F'" },
  [WGR]: { [WGO]: "F' U L F2 R U' R' U F' L' U'", [YGO]: "U L F2 R' F L' F2 R F' U'", [YBO]: "U2 L F' L2 U' L F U'", [WBR]: "U F' L' U L2 F L' U2" },
  [WBR]: { [WGO]: "R U F R U' R' U F' L' U L U2 R'", [YGO]: "R U2 L' U' L F U' R U R' F' U' R'", [YBO]: "R U R' F2 L F L' U' F" },      // from yellow-blue-orange: first to yellow-green-orange
  [YGO]: { [WGO]: "F' U L F' L' F2 R U' R'", [YBO]: "R U R' F2 L F L' U' F" },
};
const TURNING = 'UFRB', LONG = { W: 'white', Y: 'yellow', B: 'blue', G: 'green', R: 'red', O: 'orange' };
/** The three centres of step 1, in their order: the face, where its centre must point, and the faces that may turn to free it */
export const CENTRES = [{ sub: '1.1', side: 'U', to: 'L', by: 'FRB' }, { sub: '1.2', side: 'F', to: 'D', by: 'RB', pictures: 'blue' }, { sub: '1.3', side: 'R', to: 'B', by: 'B', pictures: 'orange' }];
export const free = cube => [...TURNING].filter(f => !cube.blocked(f));
/** The squares of the centre of face f and of the edge that is stuck to it */
export const armOf = (cube, f) => { const edge = cube.long()[f + '22']; return [f + '22', ...pieceOf(edge)]; };
/** The face that the centre of face f points at */
export const pointsAt = (cube, f) => armOf(cube, f).find(id => id[0] !== f)[0];
const named = colours => ['WY', 'BG', 'RO'].map(two => LONG[colours.find(c => two.includes(c))]).join('-');
const CORNERS = [...new Set(CELLS.filter(id => kind(id) === 'corner').map(id => pieceOf(id).join()))].map(t => t.split(','));
/** A place of the cube as it is held: 'UFL' = top front left */
const placeOf = ids => ['UD', 'FB', 'LR'].map(two => ids.map(id => id[0]).find(f => two.includes(f))).join(''), CORNER_AT = Object.fromEntries(CORNERS.map(ids => [placeOf(ids), ids]));
/** The single corner: no long tile is on it */
export const singleOf = cube => { const l = cube.long(); return CORNERS.find(ids => !ids.some(id => l[id])); };
/** How all tiles lie, whatever their colours, and how the single corner is turned */
const shapeOf = cube => cube.tiles.map(t => [...t].sort().join('-')).sort().join() + ' ' + singleOf(cube).map(id => id + cube.colours[id]).sort().join();

/** solved: the guide's solved cube. */
export function engine(solved) {
  const HOME = Object.fromEntries(['', TO_ORANGE].map(m => { const c = solved.copy().turn(m); return [c.colours.U22, shapeOf(c)]; }));
  const PICTURES = Object.fromEntries(Object.entries(PARTS).map(([k, l]) => [k, new Map(l.map(s => [shapeOf(solved.copy().turn(inverse(s))), s]))]));
  /** All squares of the corner at a place, with the edge that is stuck to it */
  const squaresAt = (cube, place) => { const l = cube.long(), ids = CORNER_AT[place], on = ids.find(id => l[id]); return on ? [...ids, ...pieceOf(l[on])] : ids; };
  /** Where a corner lies now, and where its three centres meet */
  const whereIs = (cube, pair) => placeOf(CORNERS.find(ids => named(ids.map(id => cube.colours[id])) === pair)), homeOf = (cube, pair) => placeOf(CORNERS.find(ids => named(ids.map(id => cube.colours[id[0] + '22'])) === pair));
  const homeShape = cube => HOME[cube.colours.U22] === shapeOf(cube), atHome = (cube, pair) => whereIs(cube, pair) === homeOf(cube, pair);
  /** The fewest turns of these faces until good(cube): a list of moves, or null */
  function reach(cube, faces, good) {
    const seen = new Set([shapeOf(cube)]), line = [{ c: cube, moves: [] }];
    for (const { c, moves } of line) { if (good(c)) return moves; for (const f of faces) if (!c.blocked(f)) for (const m of [f, f + "'", f + '2']) { const d = c.copy().turn(m), s = shapeOf(d); if (!seen.has(s)) { seen.add(s); line.push({ c: d, moves: [...moves, m] }); } } }
    return null;
  }
  /** What to do from here, in parts: {stage, sub, kind, before: the cube, moves, ... what the sentence needs}. Each step begins with a 'begin' and ends with a 'done', if there is anything to do in it. way: 'beginner' or 'advanced' */
  function solve(start, way = 'beginner') {
    const parts = []; let cube = start.copy();
    const part = (stage, kind, moves = [], more = {}) => { const before = cube.copy(); if (moves.length) cube.turn(moves.join(' ')); parts.push({ stage, kind, before, moves, ...more }); };
    const begin = (stage, more = {}) => { if (!parts.some(p => p.stage === stage && p.sub === more.sub && p.kind === 'begin')) part(stage, 'begin', [], more); };
    // step 1: the white, the blue, the orange centre; then the single corner
    if (!homeShape(cube)) {
      begin('shape');
      for (const { sub, side, to, by, pictures } of CENTRES) {
        const at = pointsAt(cube, side); if (at === to) continue;
        const loose = reach(cube, by, c => !c.blocked(side)), more = { sub, side, at, to };
        if (!loose) {                                                  // no turn of these faces frees it: one of the page's pictures
          const seek = reach(cube, by, c => PICTURES[pictures].has(shapeOf(c))); if (!seek) throw new Error(`no picture for ${sub}`);
          if (seek.length) part('shape', 'seek', seek, more);
          part('shape', 'picture', PICTURES[pictures].get(shapeOf(cube)).split(' '), more); break;
        }
        if (loose.length) part('shape', 'free', loose, more);
        const m = [side, side + "'", side + '2'].find(x => pointsAt(cube.copy().turn(x), side) === to); part('shape', 'point', [m], more);
      }
      if (!homeShape(cube)) parts[parts.length - 1].later = true;      // the three centres are right and the single corner isn't in its place yet: that is right
      if (!homeShape(cube)) { const s = PICTURES.last.get(shapeOf(cube)); if (!s) throw new Error('no picture for 1.4'); part('shape', 'picture', s.split(' '), { sub: '1.4' }); }
      if (!homeShape(cube)) throw new Error('step 1 does not end');
      part('shape', 'done');
    }
    const left = () => PAIRS.some(p => !atHome(cube, p));
    if (left() && cube.colours.U22 === 'W') part('hold', 'hold', TO_ORANGE.split(' '), { top: 'orange', then: way === 'advanced' || PLAN.some(p => p.stage === 'bottom' && !atHome(cube, p.pair)) ? 2 : 3 });
    /** One sequence, for the corner that is looked at */
    const go = (stage, sub, kind, name, seq, pair, goal) => { const from = whereIs(cube, pair), home = homeOf(cube, pair), n = parts.length; part(stage, kind, seq.split(' '), { sub, name, pair, from, goal, home }); parts[n].to = whereIs(cube, pair); };
    if (way === 'advanced') {
      Object.entries(JAAP).forEach(([pair, rows], i) => { for (let n = 0; !atHome(cube, pair); n++) { if (n > 2) throw new Error('it never comes home'); begin('advanced'); const from = PAIRS.find(p => homeOf(cube, p) === whereIs(cube, pair)); go('advanced', `${i + 1}`, 'home', 'jaap', rows[from], pair, homeOf(cube, pair)); } });
    } else {
      for (const { stage, sub, pair, by, goal, last } of PLAN) {
        if (atHome(cube, pair)) continue;
        if (stage === 'top' && parts.some(p => p.stage === 'bottom')) part('bottom', 'done');
        begin(stage); const target = homeOf(cube, goal), first = sub === '2.1' ? 2 : 1, name = k => (last ? `${sub}.${k}` : sub), out = sub === '2.1' && whereIs(cube, pair) === homeOf(cube, WBR);      // out: the one place, beside its home, that is not in the loop: one move straight home
        if (stage === 'bottom') begin(stage, { sub, pair, from: whereIs(cube, pair), to: homeOf(cube, pair), goal: target, out });
        if (out) { go(stage, '2.1.1', 'home', 'straight', LAYER.straight, pair, homeOf(cube, pair)); continue; }
        const loops = parts.length; while (whereIs(cube, pair) !== target) { if (parts.length - loops > 5) throw new Error('it is not in the loop'); go(stage, name(first), 'loop', by, LAYER[by], pair, target); }
        for (let i = loops; i < parts.length; i++) parts[i].times = parts.length - i;      // how many times to do the loop from here
        if (last) go(stage, name(first + 1), 'home', last, LAYER[last], pair, homeOf(cube, pair));
      }
    }
    if (left()) throw new Error('not solved');
    part('end', 'done');
    return parts;
  }
  return { solve, squaresAt, whereIs, homeOf, homeShape, atHome, pairAt: (cube, pair) => squaresAt(cube, whereIs(cube, pair)) };
}
