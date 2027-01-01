// The moves of the method, for the list "Moves" (#257): each letter once; with ' it goes the other way, with 2 twice. test/moves.mjs compares it with the sequences.
import { CELLS, carry } from './cube.js';
import { way } from './arrows.js';
import { Drawing } from './draw.js';
import { kept } from '../../shared/drawing.js';
export const MOVES = ['U', 'F', 'R', 'B', 'L', 'x', 'y'];
/** The small picture of one move: the cube as the reader holds it, what turns in its colours, the rest grey, and the arrow. */
export function small(canvas, cube, move) {
  const d = kept(canvas) || new Drawing(canvas, true), c = cube.copy(), to = carry(move);
  if (!'xyz'.includes(move)) for (const id of CELLS) if (to[id] === id && id !== move + '22') c.colours[id] = 'grey';
  d.arrows = [{ pts: way(move) }]; d.show(c);
}
