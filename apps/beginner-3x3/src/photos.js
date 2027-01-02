// A photo of one face -> where the face is, and the colour of its 9 squares: the shared reader (apps/shared/net.js) with the numbers of a 3x3. A cube without stickers: tiles.js.
import { reader } from '../../shared/net.js';
import { onto } from '../../shared/shape.js';
import { SURE, findTiles } from './tiles.js';
export { onto };
const net = reader({ n: 3, around: 7, spot: .26, edge: .018, worst: 8, between: true, points: [4, .06], noNet: (img, settle, near) => { const t = findTiles(img, settle, near); return t && t.fit > SURE ? t : null; } });
export const { findFace } = net;
const HALF = 4, APART = .06, SHOWS = .1;
/** Each square by its least shiny part: a lamp often covers more than half of a sticker, and then the middle one of its points is the lamp and not the sticker. White light lifts the weakest of red, green and blue most: the points are put in that order, and the colour is taken at a tenth of the way (not the very first ones: dirt, a scratch, the rim). */
function deep({ data, w, h }, q) {
  return Array.from({ length: 9 }, (_, k) => {
    const l = [];
    for (let i = -HALF; i <= HALF; i++) for (let j = -HALF; j <= HALF; j++) { const [x, y] = onto(q, (k % 3 + .5 + i * APART) / 3, (Math.floor(k / 3) + .5 + j * APART) / 3).map(Math.round); if (x >= 0 && y >= 0 && x < w && y < h) { const a = (y * w + x) * 4; l.push([data[a], data[a + 1], data[a + 2]]); } }
    if (!l.length) return [0, 0, 0];
    l.sort((a, b) => Math.min(...a) - Math.min(...b)); const at = Math.round(SHOWS * (l.length - 1)), some = l.slice(Math.max(0, at - 4), at + 5);
    return [0, 1, 2].map(c => some.map(p => p[c]).sort((a, b) => a - b)[some.length >> 1]);
  });
}
/** {squares: the colours, deep: the same squares where they shine least} */
export const readFace = (img, q) => ({ ...net.readFace(img, q), deep: deep(img, q) });
