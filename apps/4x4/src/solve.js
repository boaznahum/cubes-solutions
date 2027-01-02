// A whole solution: asks engine.js again and again and turns a cube. For the tests, the ready cubes and Scramble.
import { next, STEPS } from './engine.js';
import { AT } from './cube.js';

/** What a reader sees on this cube. */
export const eyes = cube => ({ square: id => cube.colours[id], edge: at => AT[at].map(p => [...at].map(f => cube.colours[p[f]])), see: (at, f) => cube.see(at, f) });

/** -> [{step, name, before, moves, after, hit}]: everything to do, in order. name: the case of the guide, or 'hold', 'set', 'again'. The cube is solved afterwards; a gap in the guide throws. */
export function solve(cube, rules, limit = 400) {
  const out = []; let n = 0, mine = null;
  while (n < STEPS.length) {
    const step = STEPS[n], hit = next(step, rules, eyes(cube), mine);
    if (hit.do === 'none') throw new Error(`${step}: the guide has no answer`);
    if (out.length > limit) throw new Error(`${step}: in a circle`);
    if (hit.do === 'done') { n++; mine = null; continue; }
    if (hit.do === 'again') { n = STEPS.indexOf(hit.step); mine = null; out.push({ step, name: 'again', before: [], moves: [], after: [], to: hit.step }); continue; }
    const { before = [], moves, after = [] } = hit;
    if (![...before, ...moves, ...after].length) throw new Error(`${step}: nothing to turn`);
    mine = hit.piece || null;
    cube.turn([...before, ...moves, ...after].join(' '));
    out.push({ step, name: hit.do === 'case' ? hit.rule.case : hit.do, before, moves, after, hit });
  }
  return out;
}
/** Which special cases came up: {A, up, B} */
export const met = steps => ({ A: steps.filter(s => s.name === 'flipped').length, up: (steps.find(s => s.name === 'flipped') || { hit: {} }).hit.up || 0, B: steps.filter(s => s.name === 'corner-swap').length });
/** The number of turns, without those of the whole cube; two turns of one layer after each other are one, or none. */
export function turns(moves) {
  const row = [];
  for (const m of moves) {
    const [, layer, t] = /^(\w+?)(['2]?)$/.exec(m); let n = { '': 1, 2: 2, "'": 3 }[t];
    if (row.length && row[row.length - 1][0] === layer) n = (n + row.pop()[1]) % 4;
    if (n) row.push([layer, n]);
  }
  return row.filter(([l]) => !'xyz'.includes(l)).length;
}
