// A photo of one side -> where the side is, and the colour of its 4 squares. Two kinds of cubes: with black edges, by the shared reader (apps/shared/net.js) with the numbers of a 2x2;
// and without them, all of coloured plastic, by plain.js (#174). The black lines are looked for first,
// until a photo of this cube was surely found without them: then the other photos are tried that way first, in a fraction of the time.
import { reader } from '../../shared/net.js';
import { onto } from '../../shared/shape.js';
export { onto };
export const lines = reader({ n: 2, around: 7, spot: .26, edge: .018, worst: 8, between: true, points: [4, .06], noNet: () => null });
export const { readFace } = lines;
export const findFace = lines.findFace;
