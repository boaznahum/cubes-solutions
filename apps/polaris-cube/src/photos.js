// A photo of one side -> where the side is (find.js), and the colour of its 13 fields: the shared reader (apps/shared/net.js) with the places of a Polaris's side.
// The star first, then the fields row by row: corner, leaf, leaf, corner; upper leaves left, right; lower leaves left, right; corner, leaf, leaf, corner.
import { reader } from '../../shared/net.js';
import { onto } from '../../shared/shape.js';
export { findFace } from './find.js';
export { onto };
export const PLACES = [[.5, .5], [.16, .16], [.39, .11], [.61, .11], [.84, .16], [.11, .39], [.89, .39], [.11, .61], [.89, .61], [.16, .84], [.39, .89], [.61, .89], [.84, .84]];
/** Place i after a quarter turn of the photo, clockwise: what is there now was at this place before. */
export const SPUN = PLACES.map(([u, v]) => PLACES.findIndex(([a, b]) => Math.abs(a - v) + Math.abs(b - (1 - u)) < .01));
export const { readFace } = reader({ fields: PLACES, dark: [], spot: .02, points: [3, .012] });
