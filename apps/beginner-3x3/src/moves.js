// The moves of the method, for the list "Moves" (#257): each letter once; with ' it goes the other way, with 2 twice. Of the whole cube only what a step uses. test/moves.mjs compares it with the steps.
import { carry } from './cube.js';
import { ring, drawn } from './arrows.js';
import { Drawing } from './draw.js';
import { kept } from '../../shared/drawing.js';
export const MOVES = ['R', 'L', 'U', 'D', 'F', 'B', 'y', 'x2'];
export const whole = move => 'xyz'.includes(move[0]);
/** The small picture of one move: the cube as the reader holds it, what turns in its colours, the rest pale, and the arrow. */
export function small(canvas, cube, move) {
  const d = kept(canvas) || new Drawing(canvas, true), to = carry(move); d.room = 1.14;
  d.stays = whole(move) ? null : id => to[id] === id && id !== move[0] + '22'; d.arrows = (whole(move) ? ring(move) : drawn([['layer', move]])).map(a => ({ ...a, bold: whole(move) ? 1.25 : 1.5 })); d.show(cube);
}
