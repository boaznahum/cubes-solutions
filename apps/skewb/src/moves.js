// The moves of the method, for the list "Moves" (#257): each letter once; with ' it goes the other way. test/moves.mjs compares it with the steps.
import { inTurn, placeOf, spec, whole } from './cube.js';
import { ring, drawn } from './arrows.js';
import { Drawing } from './draw.js';
import { kept } from '../../shared/drawing.js';
export const MOVES = ['R', 'L', 'y', 'side'];
export const arrowsOf = move => (whole(move) ? ring(move) : drawn([['turn', move]]));
/** The small picture of one move: the Skewb as the reader holds it, what turns in its colours, the rest grey, and the arrow. */
export function small(canvas, cube, move) {
  const d = kept(canvas) || new Drawing(canvas, true), t = spec(move); d.room = 1.14;
  d.stays = whole(move) ? null : id => !inTurn(t, placeOf(id)); d.arrows = arrowsOf(move).map(a => ({ ...a, bold: 1.25 })); d.show(cube);
}
