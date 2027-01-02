// Where things are in the picture. The cube is 3 wide there, as in the 3x3 app, so that the view, the hidden faces and the arrows are the same; a piece is SIZE wide.
// A place has two pieces on an edge: here a pair counts as one.
import { AT, CELLS, PLACE, PLACES, SPIN, carry } from './cube.js';
export const SIZE = .75, STEP = SIZE / 2;                            // STEP: one unit of the places in cube.js (-3, -1, 1, 3)
export const SPOT = Object.fromEntries(CELLS.map(id => [id, PLACE[id].map(v => v * STEP)]));      // the middle of each square's piece
/** All squares of a place: two on a corner's or an edge piece's each side; an edge has four. */
export const squares = at => AT[at].flatMap(p => Object.values(p));
export const PLACE_OF = Object.fromEntries(PLACES.flatMap(p => squares(p).map(id => [id, p])));
/** The middle of what a place shows on this face, on the piece (not on its surface). */
export const middle = (at, face) => { const l = AT[at].map(p => SPOT[p[face]]); return l[0].map((_, i) => l.reduce((s, p) => s + p[i], 0) / l.length); };
/** The direction of this face. */
export const looks = face => SPIN[face + '22'];
/** Where a place goes with this move: an outer layer or the whole cube. */
export const movedTo = (at, move) => PLACE_OF[carry(move)[AT[at][0][at[0]]]];
/** The layer (-3, -1, 1, 3) in which a point of space is. */
export const layerOf = v => Math.max(-3, Math.min(3, 2 * Math.floor(v / SIZE) + 1));
