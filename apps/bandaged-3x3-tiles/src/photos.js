// A photo of one face -> where the face is, the colour of its 9 squares, and which squares are one long tile: the shared reader (apps/shared/net.js) with the numbers of this cube.
import { reader } from '../../shared/net.js';
import { onto } from '../../shared/shape.js';
export { onto };
export const { findFace, readFace } = reader({ n: 3, around: 7, spot: .23, edge: .016, worst: 5, between: false, points: [3, .07], joins: true });
