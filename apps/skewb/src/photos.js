// A photo of one face -> where the face is, and the colour of its five squares: the shared reader (apps/shared/net.js) with the places of a Skewb's face.
// Their order is that of assemble.js: the centre, then the triangles from the top left, clockwise. All places from 0 to 1 across and down the face.
import { reader } from '../../shared/net.js';
import { onto } from '../../shared/shape.js';
import { plastic } from './plastic.js';
export { onto };
const FIELDS = [[.5, .5], [.16, .16], [.84, .16], [.84, .84], [.16, .84]], RIM = .018, DARK = [];
/** The black lines, for drawing them over a photo: the rim and the diamond. */
export const LINES = [[[0, 0], [1, 0]], [[1, 0], [1, 1]], [[1, 1], [0, 1]], [[0, 1], [0, 0]], [[.5, 0], [1, .5]], [[1, .5], [.5, 1]], [[.5, 1], [0, .5]], [[0, .5], [.5, 0]]];
for (const [k, x, y] of [[1, 0, 0], [2, 1, 0], [3, 1, 1], [4, 0, 1]]) {
  const to = (u, v) => [x ? 1 - u : u, y ? 1 - v : v];
  for (const t of [.125, .25, .375]) DARK.push([...to(t, .5 - t), [0, k]]);
  DARK.push([...to(RIM, .16), [k]], [...to(.16, RIM), [k]]);
}
DARK.push([.5, RIM, [0]], [1 - RIM, .5, [0]], [.5, 1 - RIM, [0]], [RIM, .5, [0]]);
export const { findFace, readFace } = reader({ fields: FIELDS, dark: DARK, around: 7, spot: .07, worst: 8, points: [4, .015], noNet: plastic });
