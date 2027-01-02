// The moves of the method, for the list "Moves" (#257): each letter once; with ' it goes the other way, with 2 twice. The sides turn only by half. test/moves.mjs compares it with the steps.
import { carry } from './cube.js';
import { ring, drawn } from './arrows.js';
import { Drawing } from './draw.js';
import { kept } from '../../shared/drawing.js';
export const MOVES = ['U', 'D', 'E', 'R2', 'F2', 'y', 'z2'];
const whole = move => 'yz'.includes(move[0]);
export const arrowsOf = move => (whole(move) ? ring(move) : drawn([move[1] === '2' ? ['half', move] : ['layer', move]]));
/** The small picture of one move: the cube as the reader holds it, what turns in its colours, the rest grey, and the arrow. */
export function small(canvas, cube, move) {
  const d = kept(canvas) || new Drawing(canvas, true), to = carry(move); d.room = 1.14;
  d.stays = whole(move) ? null : id => to[id] === id; d.arrows = arrowsOf(move).map(a => ({ ...a, bold: 1.25 })); d.show(cube);
}
