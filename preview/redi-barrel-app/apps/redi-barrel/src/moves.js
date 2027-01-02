// The moves of the method, for the list "Moves" (#257): the corners that turn, each way, and the turns of the whole barrel. test/moves.mjs compares it with the pages.
import { goesWith, isWhole, spec } from './barrel.js';
import { drawn } from './arrows.js';
import { Drawing } from './draw.js';
import { kept } from '../../shared/drawing.js';
export const MOVES = ['R', "R'", 'L', "L'", 'D', "D'", 'y', 'y2', 'flip'];
/** What stands at the picture of a turn of the whole barrel: it has no letter. */
export const NAMES = { y: 'left to front', y2: 'halfway round', flip: 'turn it over' };
export const NOTE = ["A letter is a corner in front: R top right, L top left, D bottom right. Alone: clockwise, as you look at that corner. With the small line: the other way.", "אות היא פינה מלפנים: R למעלה מימין, L למעלה משמאל, D למטה מימין. לבד: עם כיוון השעון, כשמסתכלים על הפינה הזאת. עם הקו הקטן: בכיוון ההפוך."];
/** The small picture of one move: the barrel as the reader holds it, what turns in its colours, the rest grey, and the arrow. */
export function small(canvas, barrel, move) {
  const d = kept(canvas) || new Drawing(canvas, true), { corner } = spec(move);
  d.room = move === 'flip' ? 1.18 : isWhole(move) ? 1.3 : 1; d.matters = isWhole(move) ? null : p => goesWith(corner, barrel.where(p)); d.arrows = drawn([['turn', move]]).map(a => ({ ...a, bold: isWhole(move) ? 1.5 : 1.3 })); d.show(barrel);
}
