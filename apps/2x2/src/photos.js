// A photo of one side -> where the side is, and the colour of its 4 squares. Two kinds of cubes: with black edges, by the shared reader (apps/shared/net.js) with the numbers of a 2x2;
// and without them, all of coloured plastic, by plain.js (#174). The black lines are looked for first.
import { reader } from '../../shared/net.js';
import { onto } from '../../shared/shape.js';
import { findPlain } from './plain.js';
export { onto };
const lines = reader({ n: 2, around: 7, spot: .26, edge: .018, worst: 8, between: true, points: [4, .06], noNet: () => null });
export const { readFace } = lines;
/** near: corners that the reader has placed roughly. {q, sure}: the four corners, and is it certain? */
export function findFace(img, near) {
  const a = lines.findFace(img, near); if (a.sure) return a;
  const p = findPlain(img, near); return p && (p.sure || p.fit > 2.2) ? { ...p, plain: true } : a;
}
