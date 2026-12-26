// "Scramble a cube" (#76): moves for a solved cube, yellow on top and blue in front, that its long tiles let through. Only whole outer turns and turns of two layers (R, Rw): the middle squares stay where they are.
import { CELLS, Cube } from './cube.js';
import { COLOUR_OF } from './assemble.js';

export const TURNS = 40, SOLVED = () => new Cube(Object.fromEntries(CELLS.map(id => [id, COLOUR_OF[id[0]]])), [...'FRBL'].flatMap(f => [1, 2, 3, 4, 5].map(c => [`${f}1${c}`, `${f}2${c}`])));
const axis = m => 'UDFBRL'.indexOf(m[0]) >> 1, layer = m => m.replace(/['2]/, ''), ALL = [...'UDFBRL'].flatMap(f => [f, f + 'w']).flatMap(l => [l, l + "'", l + '2']);
/** {moves: [...], cube}. random: 0 up to 1, as Math.random */
export function scramble(random = Math.random, turns = TURNS) {
  const cube = SOLVED(), moves = [];
  while (moves.length < turns) {
    const [a, b] = moves.slice(-2), last = b || a;
    const can = ALL.filter(m => !cube.blocked(m) && !(last && layer(m) === layer(last)) && !(b && axis(a) === axis(b) && axis(b) === axis(m)));      // never the same layer twice, nor three turns round one axis
    if (!can.length) return scramble(random, turns);
    moves.push(can[Math.floor(random() * can.length)]); cube.turn(moves[moves.length - 1]);
  }
  return { moves, cube };
}
