// THE solution: the guide's three steps, and nothing more. The app and its test both use this file.
// The Reader gives it only what one sees in a place: shape(place), colour(place), flat(place) = where the flat end looks. No names of pieces, no homes, and it can't try a turn.
// What comes out is a list: {step: '1b', case, moves: '4i 2i 4 2', hold, about}. hold: how the whole barrel is turned before it ('' or y, yi, y2, flip, flip y ...).
// The same turns as tools/redi-barrel/solve_by_page.py, in the same order: test/stress.py compares them.
import { isWhole, moved, words } from './barrel.js';

/** The parts of the guide, in their order. */
export const PARTS = ['1a', '1b', '2a', '2b', '3'];
const TOP = ['UF', 'UL', 'UB', 'UR'];                                 // y brings each to the place before it
const BELOW = ['FL', 'DF', 'DL', 'FR', 'BL', 'DR', 'DB', 'BR'];       // the other places of edges, the nearest to the goal first
const COLUMNS = ['FL', 'FR', 'BR', 'BL'], BEFORE = { UL: 'UFL', UF: 'UFR', UR: 'UBR', UB: 'UBL' };      // a place at the top, and the corner that it belongs to
/** Which corners of the bottom turn, one after the other, until an edge is in the long place at the front left. */
const PATH = { FL: [], DF: ['DFL'], DL: ['DFL'], FR: ['DFR', 'DFL'], DR: ['DFR', 'DFL'], BL: ['DBL', 'DFL'], DB: ['DBL', 'DFL'], BR: ['DBR', 'DBL', 'DFL'] };
const ROUND = { DFL: ['FL', 'DF', 'DL'], DFR: ['FR', 'DR', 'DF'], DBR: ['BR', 'DB', 'DR'], DBL: ['BL', 'DL', 'DB'] };
/** How the barrel is held so that a corner of the bottom gets a number, and which. */
const HOLD = { DFL: [0, '4'], DFR: [0, '3'], DBR: [3, '3'], DBL: [1, '4'] };
const yes = (ok, why) => { if (!ok) throw new NoAnswer(why); };
/** The guide has no answer: a barrel that can't be, or a mistake on the way. */
export class NoAnswer extends Error {}

class Reader {
  constructor(barrel, recipes) { this.now = barrel.copy(); this.recipes = recipes; this.list = []; this.round = 0; this.over = false; }
  shape(place) { return this.now.shape(place); }
  colour(place) { return this.now.colour(place); }
  flat(place) { return this.now.flat(place); }
  /** The whole barrel, n sides on. It is only noted: the turns there and back again fall away, and the next action says what is left. */
  y(n = 1) { n = ((n % 4) + 4) % 4; if (n) this.now.turn(['', 'y', 'y2', 'yi'][n]); this.round = (this.round + n) % 4; }
  flip() { this.now.turn('flip'); this.before = this.round; this.round = 0; this.over = true; }
  /** One thing that the reader does. */
  act(step, name, moves, about = {}) {
    const turned = n => ['', 'y', 'y2', 'yi'][n] || null, hold = [...(this.over ? [turned(this.before), 'flip'] : []), turned(this.round)].filter(Boolean).join(' ');
    this.list.push({ step, case: name, hold, moves, about, from: this.now.copy() });
    this.now.turn(moves); this.round = 0; this.over = false;
  }
  recipe(step, name, key, about) { yes(this.recipes[key], 'the guide has no recipe ' + key); this.act(step, name, this.recipes[key], about); }
  is(place, shape, colour) { return this.shape(place) === shape && this.colour(place) === colour; }
}

/** 1a and 2a: "Look at each corner at the top. Does it lie flat? If not, turn it until it does." */
function flatCorners(r, step) {
  for (let k = 0; k < 4; k++) {
    let n = 0;                                                       // seen before it is turned: where its flat side looks says how far
    if (r.flat('UFR') !== 'up') n = r.flat('UFR') === 'front' ? 1 : 2;
    if (n) { r.act(step, 'corner turned', n === 1 ? '1' : '1i', { corner: 'UFR', colour: r.colour('UFR'), times: n }); yes(r.flat('UFR') === 'up', 'a corner that can\'t lie flat'); }
    r.y();
  }
}

/** 1b: the edge comes to the long place at the front left; only corners of the bottom turn. */
function toLaunch(r, where, about) {
  const colour = r.colour(where), path = PATH[where];
  path.forEach((corner, k) => {
    const goal = k === path.length - 1 ? ['FL'] : ROUND[path[k + 1]], way = ['', 'i'].find(i => goal.includes(moved(where, corner + i))), [turn, number] = HOLD[corner], to = moved(where, corner + way);
    const seen = p => { for (let n = 0; n < turn; n++) p = moved(p, 'y'); return p; };
    r.y(turn); r.act('1b', 'elsewhere', number + way, { ...about, edge: seen(where), to: seen(to), corner: seen(corner), goal: seen('UL'), part: k, of: path.length }); r.y(-turn);
    where = to; yes(r.is(where, 'end edge', colour), 'the edge is lost');
  });
}

function firstEnd(r) {
  for (let k = 0; k < 4; k++) {                                      // the place to fill is at the top left; its colour is that of the corner before it, clockwise
    const want = r.colour('UFL'), about = { colour: want }, done = () => r.is('UL', 'end edge', want) && r.flat('UL') === 'up';
    for (let tries = 0; !done(); tries++) {
      yes(tries < 9, 'goes round in circles');
      let below = BELOW.filter(p => r.is(p, 'end edge', want)), other = false; const top = TOP.filter(p => r.is(p, 'end edge', want));
      if (below[0] === 'FL') {                                       // "Flat side to the left: this is the right one."
        if (r.flat('FL') === 'left') { r.recipe('1b', 'launch', 'lift', { ...about, goal: 'UL', edge: 'FL', to: 'UL' }); continue; }
        below = below.slice(1); other = true;                        // "Flat side to the front: the other one of this colour belongs here."
      }
      if (below.length) { toLaunch(r, below[0], { ...about, other }); continue; }
      yes(top.length, 'an end edge is missing');
      const n = TOP.indexOf(top[0]) - TOP.indexOf('UL');             // "The same four turns take it out."
      r.y(n); r.recipe('1b', 'wrong place', 'lift out', { ...about, other, goal: TOP[((TOP.indexOf('UL') - n) % 4 + 4) % 4], edge: 'UL' }); r.y(-n);
    }
    r.y();
  }
}

/** 2b: "Hold the two corners of its colour at the front left, or at the front right." */
function longEdges(r) {
  const column = colour => COLUMNS.find(c => r.colour('U' + c) === colour);
  for (let tries = 0; tries < 12; tries++) {
    const edge = TOP.find(p => r.shape(p) === 'long edge');
    if (edge) {
      const colour = r.colour(edge); let side, at;
      for (let k = 0; k < 4 && !at; k++) {
        side = { FL: 'left', FR: 'right' }[column(colour)]; at = side && [side === 'left' ? 'UR' : 'UL', 'UF'].find(p => r.is(p, 'long edge', colour));
        if (!at) r.y();
      }
      yes(at, 'a long edge has no place'); const goal = side === 'left' ? 'FL' : 'FR';
      r.recipe('2b', `goal ${side}, edge ${at}`, `${side}/${at}`, { colour, edge: at, goal }); yes(r.is(goal, 'long edge', colour), 'a long edge came to another place');
    } else {
      let k = 0; while (k < 4 && r.colour('FL') === r.colour('UFL')) { r.y(); k++; }
      if (k === 4) return;
      r.recipe('2b', 'none at the top', 'long out', { colour: r.colour('FL'), edge: 'FL' });
    }
  }
  yes(false, 'step 2 has no end');
}

function lastEnd(r) {
  const right = p => r.colour(p) === r.colour(BEFORE[p]), wrong = () => TOP.filter(p => !right(p)).length;
  yes(TOP.every(p => r.shape(p) === 'end edge' && (!right(p) || r.flat(p) === 'up')), 'a right colour that doesn\'t lie flat');
  let n = wrong(); if (!n) return;
  if (n === 4) { r.recipe('3', 'four wrong', 'last four', {}); n = wrong(); }
  yes(n === 3, n + ' wrong');
  while (!right('UB')) r.y();
  const way = r.colour('UF') === r.colour(BEFORE.UR) ? 'right' : 'left';
  r.recipe('3', 'three wrong, to the ' + way, 'last ' + way, { colour: r.colour('UF') }); yes(!wrong(), 'the last end isn\'t done');
}

const DO = { '1a': r => flatCorners(r, '1a'), '1b': firstEnd, '2a': r => flatCorners(r, '2a'), '2b': longEdges, 3: lastEnd };
/** What the reader does from here to the end. first: the part that begins now; 2a begins with the first end still at the top (the barrel is turned over first; over: it is already), 2b and 3 with it at the bottom.
 *  Each: {step, case, hold, moves, about, from: the barrel after `hold`, before `moves`}. */
export function solve(barrel, recipes, first = '1a', over = false) {
  const r = new Reader(barrel, recipes);
  for (const part of PARTS.slice(PARTS.indexOf(first))) { if (part === '2a' && !over) r.flip(); DO[part](r); }
  yes(r.now.solved(), 'not solved');
  return r.list;
}
/** How many corners are turned; the whole barrel doesn't count. */
export const count = list => list.reduce((n, a) => n + words(a.moves).filter(m => !isWhole(m)).length, 0);
