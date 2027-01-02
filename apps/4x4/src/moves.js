// The moves of the method, for the list "Moves" (#257): each letter once; with ' it goes the other way, with 2 twice. A small letter is the inner layer alone, with w both. Of the whole cube only what a step uses. test/guide.mjs compares it with the steps.
import { carry } from './cube.js';
import { ring, drawn } from './arrows.js';
import { Drawing } from './draw.js';
import { kept } from '../../shared/drawing.js';
export const MOVES = ['R', 'L', 'U', 'D', 'F', 'B', 'r', 'l', 'd', 'Uw', 'x', 'y', 'z'];
export const NOTE = ["R: the outer layer alone. r, a small letter: only the inner layer next to it. Uw: both layers together. With ' the other way, with 2 twice.", "\u2066R\u2069: רק השכבה החיצונית. \u2066r\u2069, אות קטנה: רק השכבה הפנימית שלידה. \u2066Uw\u2069: שתי השכבות יחד. עם ' בכיוון ההפוך, עם 2 פעמיים."];
export const whole = move => 'xyz'.includes(move[0]);
/** The small picture of one move: the cube as the reader holds it, what turns in its colours, the rest pale, and the arrow. */
export function small(canvas, cube, move) {
  const d = kept(canvas) || new Drawing(canvas, true), to = carry(move); d.room = 1.14;
  d.stays = whole(move) ? null : id => to[id] === id; d.arrows = (whole(move) ? ring(move) : drawn([['layer', move]])).map(a => ({ ...a, bold: whole(move) ? 1.25 : 1.5 })); d.show(cube);
}
