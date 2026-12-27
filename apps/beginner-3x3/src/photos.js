// A photo of one face -> where the face is, and the colour of its 9 squares: the shared reader (apps/shared/net.js) with the numbers of a 3x3. A cube without stickers: tiles.js.
import { reader } from '../../shared/net.js';
import { onto } from '../../shared/shape.js';
import { SURE, findTiles } from './tiles.js';
export { onto };
export const { findFace, readFace } = reader({ n: 3, around: 7, spot: .26, edge: .018, worst: 8, between: true, points: [4, .06], noNet: (img, settle, near) => { const t = findTiles(img, settle, near); return t && t.fit > SURE ? t : null; } });
