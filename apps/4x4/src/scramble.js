// "Scramble a cube": turns for the reader's own solved cube, white on top and blue in front. Outer layers and two layers together: an inner layer alone is hard to turn by hand.
// kind: 'any', or what must come up on the way to the solution: 'none' (no special case), 'A', 'B', 'both'. The engine is never told: it solves each cube by counting
// what it sees, and a cube where something else came up is thrown away.
import { Cube, SOLVED } from './cube.js';
import { met, solve } from './solve.js';
export const KINDS = { any: null, none: [0, 0], A: [1, 0], B: [0, 1], both: [1, 1] };
const AXIS = { U: 0, D: 0, F: 1, B: 1, R: 2, L: 2 };
/** n turns, never one side twice after each other, nor three times the same axis. random: () => 0 ... 1 */
export function mixed(n = 40, random = Math.random) {
  const row = [], any = list => list[Math.floor(random() * list.length)];
  while (row.length < n) {
    const side = any([...'UDLRFB']), [a, b] = [row[row.length - 1], row[row.length - 2]];
    if (a && (a[0] === side || b && AXIS[a[0]] === AXIS[side] && AXIS[b[0]] === AXIS[side])) continue;
    row.push(side + any(['', 'w']) + any(['', "'", '2']));
  }
  return row;
}
/** The cube that the reader has in the hand after these turns. */
export const after = moves => new Cube(SOLVED).turn('z2').turn(moves.join(' '));
/** -> {moves, cube}. rules: those of the way the reader has chosen (simple.js), because after the short sequence for A another end can come than after the long one. */
export function scramble(kind, rules, random = Math.random, n = 40) {
  for (let i = 0; i < 400; i++) {
    const moves = mixed(n, random), want = KINDS[kind];
    if (want === undefined) throw new Error('no such scramble: ' + kind);
    if (!want) return { moves, cube: after(moves) };
    const { A, B } = met(solve(after(moves), rules));
    if (A === want[0] && B === want[1]) return { moves, cube: after(moves) };
  }
  throw new Error('no cube found: ' + kind);
}
