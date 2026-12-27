// Photos of a Skewb's face, drawn: tilted, turned, in any light, with a lamp's shine, on a table with things on it. For the tests only; a real Skewb looks a little different (#130).
import { linear } from '../../shared/light.js';
import { maker } from '../../shared/shape.js';
const back = v => 255 * (v <= .0031308 ? v * 12.92 : 1.055 * Math.min(1, v) ** (1 / 2.4) - .055);
export const random = seed => () => { seed = (seed * 48271) % 2147483647; return seed / 2147483647; };
/** Another look of the six colours than the one the app is told: each Skewb has its own plastic. */
export const COLOURS = { Y: [240, 215, 40], W: [232, 232, 226], B: [30, 85, 185], G: [40, 150, 75], R: [185, 32, 50], O: [246, 115, 35] };
/** The plastic of the real stickerless one (tools/skewb/real3d.py). */
export const REAL = { Y: [241, 232, 6], W: [240, 238, 231], B: [79, 163, 210], G: [116, 204, 28], R: [203, 28, 52], O: [245, 108, 8] };
/** face: five letters, the centre first. o: {w, h, size, turn, tilt: [x, y], lamp: [r, g, b], dark, slope, shine: [[u, v, how strong, how wide]], line, noise, table} */
export function draw(face, o, rnd) {
  const { w = 480, h = 640, size = .33, turn = 0, tilt = [0, 0], lamp = [1, 1, 1], slope = 0, shine = [], line = .045, noise = 5, table = [168, 154, 134], plastic = false, holes = 'YWBG', colours = plastic ? REAL : COLOURS } = o, data = new Uint8ClampedArray(w * h * 4);
  // the corners, seen from above through a phone's camera
  const q = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([x, y]) => { const a = x * Math.cos(turn) - y * Math.sin(turn), b = x * Math.sin(turn) + y * Math.cos(turn), z = 1 + .28 * (a * Math.sin(tilt[0]) + b * Math.sin(tilt[1])); return [w / 2 + (o.x || 0) * w + size * w * a * Math.cos(tilt[0]) / z, h / 2 + (o.y || 0) * h + size * w * b * Math.cos(tilt[1]) / z]; });
  const from = inverse(q), LIN = Object.fromEntries(Object.entries(colours).map(([k, v]) => [k, linear(v)])), board = linear(table), body = linear([20, 20, 22]);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    const rgb = [0, 0, 0];
    for (const [i, j] of [[.25, .25], [.75, .75]]) {      // two points in each pixel: soft edges
      const [u, v] = from(x + i, y + j), on = u >= 0 && v >= 0 && u <= 1 && v <= 1, d = (Math.abs(u - .5) + Math.abs(v - .5) - .5) / Math.SQRT2, rim = Math.min(u, v, 1 - u, 1 - v), light = 1 + slope * (x / w - .5) + slope * .6 * (y / h - .5);
      // stickerless: the fields touch, with a thin seam of their own colour, and in the middle of each edge is a small hole, dark or with a neighbour's colour
      const hole = plastic && on && Math.min(...[[u, v, 0], [1 - u, v, 1], [v, u, 2], [1 - v, u, 3]].map(([a, b, n]) => (a + Math.abs(b - .5) * .9 < .042 ? n : 9)));
      const k = plastic && on ? (hole < 9 ? -1 : d < 0 ? 0 : v < .5 ? (u < .5 ? 1 : 2) : u < .5 ? 4 : 3) : !on ? -2 : d < -line / 2 && rim > line * .4 ? 0 : d > line / 2 && rim > line * .6 ? (v < .5 ? (u < .5 ? 1 : 2) : u < .5 ? 4 : 3) : -1, c = k === -2 ? board.map(v => v * (.85 + .15 * Math.sin(x / 23 + Math.sin(y / 60)))) : k < 0 ? (plastic && hole % 2 ? LIN[holes[hole]].map(v => v * .5) : body) : plastic && Math.abs(d) < .004 ? LIN[face[k]].map(v => v * .5) : LIN[face[k]];
      let g = .015; if (k > -2) for (const [a, b, s, r] of shine) g += s * Math.exp(-(((u - a) ** 2 + (v - b) ** 2) / r / r));
      for (let n = 0; n < 3; n++) rgb[n] += (c[n] * light + (k === -1 ? g * .3 : k < -1 ? 0 : g)) * lamp[n] / 2;
    }
    const at = (y * w + x) * 4; for (let n = 0; n < 3; n++) data[at + n] = back(rgb[n]) + (rnd() - .5) * 2 * noise; data[at + 3] = 255;
  }
  return { img: { data, w, h }, q };
}
/** Of maker(q): where on the face a place of the photo is. */
export function inverse(q) {
  const m = maker(q), P = [[0, 0], [1, 0], [0, 1]].map(([u, v]) => m(u, v)), [a, b, c] = q, x1 = b[0] - c[0], x2 = q[3][0] - c[0], x3 = a[0] - b[0] + c[0] - q[3][0], y1 = b[1] - c[1], y2 = q[3][1] - c[1], y3 = a[1] - b[1] + c[1] - q[3][1], k = x1 * y2 - x2 * y1, g = (x3 * y2 - x2 * y3) / k, h = (x1 * y3 - x3 * y1) / k;
  const M = [b[0] - a[0] + g * b[0], q[3][0] - a[0] + h * q[3][0], a[0], b[1] - a[1] + g * b[1], q[3][1] - a[1] + h * q[3][1], a[1], g, h, 1], [A, B, C, D, E, F, G, H, I] = M;
  const N = [E * I - F * H, C * H - B * I, B * F - C * E, F * G - D * I, A * I - C * G, C * D - A * F, D * H - E * G, B * G - A * H, A * E - B * D]; void P;
  return (x, y) => { const w = N[6] * x + N[7] * y + N[8]; return [(N[0] * x + N[1] * y + N[2]) / w, (N[3] * x + N[4] * y + N[5]) / w]; };
}
/** The kinds of light and of holding the phone. Each gives the o of one photo; `all` is the same for the six photos of a Skewb. */
export const KINDS = {
  straight: () => () => ({}),
  'turned and tilted': r => () => ({ turn: (r() - .5) * .7, tilt: [(r() - .5) * .7, (r() - .5) * .7], size: .27 + r() * .1, x: (r() - .5) * .1, y: (r() - .5) * .1 }),
  dark: r => () => ({ turn: (r() - .5) * .3, lamp: [.16, .16, .16].map(v => v * (.8 + r() * .5)), noise: 3 }),
  'a warm lamp': r => { const b = .4 + r() * .25; return () => ({ turn: (r() - .5) * .3, lamp: [1, .8, b].map(v => v * (.7 + r() * .3)) }); },
  'uneven light': r => () => ({ turn: (r() - .5) * .3, slope: (r() - .5) * 1.1, lamp: [.7 + r() * .3, .75, .5 + r() * .4] }),
  shine: r => () => ({ turn: (r() - .5) * .3, tilt: [(r() - .5) * .4, (r() - .5) * .4], lamp: [.8, .78, .7], shine: r() < .6 ? [[r(), r(), .15 + r() * .35, .12 + r() * .2]] : [] }),
  'shine on one centre': r => { const at = Math.floor(r() * 6); let n = 0; return () => ({ turn: (r() - .5) * .3, lamp: [.85, .8, .7], shine: n++ === at ? [[.4 + r() * .2, .4 + r() * .2, .15 + r() * .75, .15 + r() * .2]] : [] }); },
  'shine on two centres': r => { const a = Math.floor(r() * 6), b = (a + 1 + Math.floor(r() * 5)) % 6; let n = 0; return () => { const k = n++; return { turn: (r() - .5) * .3, lamp: [.85, .8, .7], shine: k === a || k === b ? [[.4 + r() * .2, .4 + r() * .2, .15 + r() * .75, .15 + r() * .2]] : [] }; }; },
  'thin lines': r => () => ({ turn: (r() - .5) * .3, line: .028 }), 'thick lines': r => () => ({ turn: (r() - .5) * .3, line: .07 }),
};
