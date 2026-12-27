// A photo of one face -> where the face is, the colour of its 25 squares, and which squares are one long tile: the shared reader (apps/shared/net.js) with the numbers of a 5x5.
import { reader } from '../../shared/net.js';
import { onto } from '../../shared/shape.js';
export { onto };
export const { findFace, readFace } = reader({ n: 5, around: 11, spot: .2, edge: .014, worst: 7, between: false, points: [2, .09], joins: true });
