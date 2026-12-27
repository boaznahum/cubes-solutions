// A photo of one face -> where the face is, and the colour of its 4 squares: the shared reader (apps/shared/net.js) with the numbers of a 2x2.
// They were tried on made-up photos (test/photos.py), not yet on photos of a real cube.
import { reader } from '../../shared/net.js';
import { onto } from '../../shared/shape.js';
export { onto };
export const { findFace, readFace } = reader({ n: 2, around: 7, spot: .26, edge: .018, worst: 8, between: true, points: [4, .06], noNet: () => null });
