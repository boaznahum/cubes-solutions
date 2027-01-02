// THE solution: the guide's three steps, and nothing more. The app and its test both use this file.
// The Reader gives it only what one sees in a place: shape(place), colour(place), flat(place) = where the flat side of a corner looks. No names of pieces, no homes, and no difference between the two edges of a colour; and it can't try a turn.
// What comes out is a list: {step: '1b', case, moves: "R L' R' L", hold, about}. hold: how the whole barrel is turned before it ('' or y, y', y2, flip, flip y ...).
// The same turns as tools/redi-barrel/solve_by_page.py, in the same order: test/stress.py compares them.
import { CORNER, CORNERS, goesWith, isWhole, moved, words } from './barrel.js';

/** The parts of the guide, in their order. */
export const PARTS = ['1a', '1b', '2a', '2b', '3'];
const TOP = ['UF', 'UL', 'UB', 'UR'];                                 // y brings each to the place before it
const FRONT = { FR: 'right', FL: 'left' }, LOW = ['DF', 'DR', 'DL', 'BR', 'BL', 'DB'];       // the places of edges below the first layer, the nearest first
const COLUMNS = ['FR', 'FL', 'BL', 'BR'];
/** A place at the top, and the corner on its right, as one looks at it from outside. */
export const RIGHT = { UF: 'UFR', UL: 'UFL', UB: 'UBL', UR: 'UBR' };
/** The corners at the bottom, D first: it is the one with a letter. */
const BOTTOM = ['DFR', 'DBR', 'DFL', 'DBL'], called = c => Object.keys(CORNER).find(k => CORNER[k] === c) || c;
/** "Turn only corners at the bottom, one that the edge touches": the fewest turns from a place to the front right or the front left: [{move, corner, from, to}]. */
export function bring(from) {
  const todo = [[from, []]], seen = new Set([from]);
  for (const [p, way] of todo) {
    if (FRONT[p]) return way;
    for (const corner of BOTTOM.filter(c => goesWith(c, p))) for (const back of ['', "'"]) { const to = moved(p, corner + back); if (!seen.has(to)) { seen.add(to); todo.push([to, [...way, { move: called(corner) + back, corner, from: p, to }]]); } }
  }
}
const yes = (ok, why) => { if (!ok) throw new NoAnswer(why); };
/** The guide has no answer: a barrel that can't be, or a mistake on the way. */
export class NoAnswer extends Error {}

class Reader {
  constructor(barrel, recipes) { this.now = barrel.copy(); this.recipes = recipes; this.list = []; this.round = 0; this.over = false; }
  shape(place) { return this.now.shape(place); }
  colour(place) { return this.now.colour(place); }
  flat(place) { return this.now.flat(place); }
  /** The whole barrel, n sides on. It is only noted: the turns there and back again fall away, and the next action says what is left. */
  y(n = 1) { n = ((n % 4) + 4) % 4; if (n) this.now.turn(['', 'y', 'y2', "y'"][n]); this.round = (this.round + n) % 4; }
  flip() { this.now.turn('flip'); this.before = this.round; this.round = 0; this.over = true; }
  /** One thing that the reader does. */
  act(step, name, moves, about = {}) {
    const turned = n => ['', 'y', 'y2', "y'"][n] || null, hold = [...(this.over ? [turned(this.before), 'flip'] : []), turned(this.round)].filter(Boolean).join(' ');
    this.list.push({ step, case: name, hold, moves, about, from: this.now.copy() });
    this.now.turn(moves); this.round = 0; this.over = false;
  }
  recipe(step, name, key, about) { yes(this.recipes[key], 'the guide has no recipe ' + key); this.act(step, name, this.recipes[key], about); }
  is(place, shape, colour) { return this.shape(place) === shape && this.colour(place) === colour; }
}

/** 1a and 2a: "Is the flat side on top? Good. If not, turn this corner until it is, once or twice." */
function corners(r, step) {
  for (let k = 0; k < 4; k++) {
    if (r.flat('UFR') !== 'up') {                                      // seen before it is turned: where its flat side looks says how far
      const n = r.flat('UFR') === 'front' ? 1 : 2;
      r.act(step, 'corner turned', n === 1 ? 'R' : "R'", { corner: 'UFR', colour: r.colour('UFR'), times: n }); yes(r.flat('UFR') === 'up', 'a corner that can\'t be done');
    }
    r.y();
  }
}

/** 1b: the place to fill is at the top front; it gets the colour of corner R, the one on its right. */
function firstEdges(r) {
  for (let k = 0; k < 4; k++) {
    const colour = r.colour('UFR'), at = p => r.is(p, 'edge', colour);
    for (let tries = 0; !at('UF'); tries++) {
      yes(tries < 5, 'goes round in circles');
      const here = Object.keys(FRONT).find(at), low = LOW.find(at);
      if (here) { r.recipe('1b', 'front ' + FRONT[here], 'up ' + FRONT[here], { colour, edge: here, goal: 'UF' }); continue; }
      if (low) { bring(low).forEach((t, part, way) => r.act('1b', 'lower down', t.move, { colour, edge: t.from, to: t.to, corner: t.corner, goal: 'UF', part, of: way.length })); continue; }
      const n = TOP.findIndex(at); yes(n > 0, 'an edge is missing');   // "Turn the whole barrel until one that is in a wrong place is at the top front."
      r.y(n); r.recipe('1b', 'wrong place', 'out', { colour, edge: 'UF', goal: TOP[4 - n] }); r.y(-n);
    }
    r.y();
  }
}

/** 2b: "First look for a middle edge at the top. Turn the whole barrel until the two corners of its colour are in front." */
function middleEdges(r) {
  const done = c => r.is(c, 'middle edge', r.colour('U' + c)), until = f => { for (let k = 0; !f(); k++) { yes(k < 4, 'not on this barrel'); r.y(); } };
  for (let tries = 0; tries < 12; tries++) {
    if (COLUMNS.every(done)) return;
    const top = TOP.find(p => r.shape(p) === 'middle edge');
    if (top) {
      const colour = r.colour(top), at = p => r.is(p, 'middle edge', colour); let side = 'right', from;
      until(() => r.colour('UFR') === colour); from = ['UF', 'UL'].find(at);
      if (!from) { side = 'left'; until(() => r.colour('UFL') === colour); from = ['UF', 'UR'].find(at); }
      yes(from, 'a middle edge has no place'); const goal = side === 'right' ? 'FR' : 'FL';
      if (from === 'UF') r.recipe('2b', 'top front to front ' + side, 'middle front ' + side, { colour, edge: 'UF', goal });
      else for (const part of [0, 1]) { const far = from === 'UL' ? 'left' : 'right'; r.recipe('2b', `top ${far} to front ${side}, twice`, `middle ${far} ${side}`, { colour, edge: part ? 'UF' : from, goal, part, of: 2 }); }
      yes(done(goal), 'a middle edge came to another place');
    } else {
      until(() => !done('FR')); const colour = r.colour('FR');
      if (r.colour('UFL') === colour) r.recipe('2b', 'front right to front left', 'middle along left', { colour, edge: 'FR', goal: 'FL' });
      else if (r.colour('UBR') === colour) { r.y(-1); r.recipe('2b', 'front left to front right', 'middle along right', { colour, edge: 'FL', goal: 'FR' }); }
      else r.recipe('2b', 'opposite', 'middle out', { colour, edge: 'FR', goal: 'BL' });
    }
  }
  yes(false, 'step 2 has no end');
}

function lastLayer(r) {
  const good = p => r.colour(p) === r.colour(RIGHT[p]), wrong = () => TOP.filter(p => !good(p)), are = l => wrong().join() === l, until = f => { for (let k = 0; !f(); k++) { yes(k < 4, 'not on this barrel'); r.y(); } };
  yes(TOP.every(p => r.shape(p) === 'edge'), 'a middle edge is at the top');
  for (let part = 0; part < 2 && wrong().length === 4; part++) r.recipe('3', part ? 'still four wrong' : 'four wrong', 'last four', { part });
  const n = wrong().length; if (!n) return; yes(n === 2 || n === 3, n + ' wrong');
  if (n === 3) { until(() => good('UB')); const way = r.colour('UF') === r.colour(RIGHT.UR) ? 'right' : 'left'; r.recipe('3', 'three wrong, to the ' + way, 'last ' + way, { colour: r.colour('UF') }); }
  else {
    const opposite = are('UF,UB') || are('UL,UR');
    if (opposite) { until(() => are('UL,UR')); r.recipe('3', 'two swapped, opposite', 'last opposite', {}); yes(are('UF,UL'), 'they are no neighbours'); } else until(() => are('UF,UL'));
    r.recipe('3', 'two swapped, neighbours', 'last two', { after: opposite });
  }
  yes(!wrong().length, 'the last layer isn\'t done');
}

const DO = { '1a': r => corners(r, '1a'), '1b': firstEdges, '2a': r => corners(r, '2a'), '2b': middleEdges, 3: lastLayer };
/** What the reader does from here to the end. first: the part that begins now; 2a begins with the first layer still at the top (the barrel is turned over first; over: it is already), 2b and 3 with it at the bottom.
 *  Each: {step, case, hold, moves, about, from: the barrel after `hold`, before `moves`}. */
export function solve(barrel, recipes, first = '1a', over = false) {
  const r = new Reader(barrel, recipes);
  for (const part of PARTS.slice(PARTS.indexOf(first))) { if (part === '2a' && !over) r.flip(); DO[part](r); }
  yes(r.now.solved(), 'not solved');
  return r.list;
}
/** How many corners are turned; the whole barrel doesn't count. */
export const count = list => list.reduce((n, a) => n + words(a.moves).filter(m => !isWhole(m)).length, 0);
