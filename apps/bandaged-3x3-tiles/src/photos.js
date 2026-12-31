// A photo of one face -> where the face is, the colour of its 9 squares, and which squares are one long tile: the shared reader (apps/shared/net.js) with the numbers of this cube.
import { reader } from '../../shared/net.js';
import { onto } from '../../shared/shape.js';
export { onto };
const shared = reader({ n: 3, around: 7, spot: .23, edge: .016, worst: 5, between: false, points: [3, .07], joins: true });
export const { findFace } = shared;
/** As the shared one, and in each line also the colour of its darkest place: a black line under a lamp's shine is bright too, but grey. joins: [[square, square, how bright, [red, green, blue]], ...] */
export function readFace(img, q) {
  const face = shared.readFace(img, q), { data, w, h } = img;
  const px = (u, v) => { const [x, y] = onto(q, u, v).map(Math.round), a = (y * w + x) * 4; return x >= 0 && y >= 0 && x < w && y < h ? [data[a], data[a + 1], data[a + 2]] : null; };
  for (const j of face.joins) {
    const [a, b] = j, r = Math.floor(a / 3), c = a % 3, down = b - a === 3, walks = [];
    for (const side of [-.12, 0, .12]) {
      let dark = null;
      for (let t = -.2; t <= .2; t += .04) { const p = down ? px((c + .5 + side) / 3, (r + 1 + t) / 3) : px((c + 1 + t) / 3, (r + .5 + side) / 3); if (p && !(dark && Math.max(...p) >= Math.max(...dark))) dark = p; }
      if (dark) walks.push(dark);
    }
    j.push(walks.sort((p, q) => Math.max(...p) - Math.max(...q))[walks.length >> 1]);
  }
  return face;
}
