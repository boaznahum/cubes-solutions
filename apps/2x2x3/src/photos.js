// A photo of one side -> where the side is, and the colour of its 4 squares. Two kinds of cubes: with black edges, by the shared reader (apps/shared/net.js) with the numbers of a 2x2;
// and without them, all of coloured plastic, by plain.js (#174). The black lines are looked for first,
// until a photo of this cube was surely found without them: then the other photos are tried that way first, in a fraction of the time.
import { reader } from '../../shared/net.js';
import { onto } from '../../shared/shape.js';
import { findPlain } from './plain.js';
export { onto };
export const lines = reader({ n: 2, around: 7, spot: .26, edge: .018, worst: 8, between: true, points: [4, .06], noNet: () => null });
export const { readFace } = lines;
/** near: corners that the reader has placed roughly. known: the photos of this cube that were read already. {q, sure}: the four corners, and is it certain? */
export function findFace(img, near, known = []) {
  let p = known.some(k => k.plain && k.sure) ? findPlain(img, near) : undefined; if (p?.sure) return { ...p, plain: true };
  const a = lines.findFace(img, near); if (a.sure) return a;
  p = p === undefined ? findPlain(img, near) : p; return p && (p.sure || p.fit > 2.2) ? { ...p, plain: true } : a;
}
