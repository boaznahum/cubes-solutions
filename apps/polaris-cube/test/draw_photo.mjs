// Photos of a Polaris's side for the tests: drawn ones, in any light and any way held; and a real photo seen in another light, with a lamp's shine, or tilted.
import { linear } from '../../shared/light.js';
import { maker } from '../../shared/shape.js';
import { inverse } from '../../skewb/test/draw_photo.mjs';
import { OUTLINE, SIDES } from '../src/hand.js';
import { PLACES } from '../src/photos.js';
export { KINDS, random } from '../../skewb/test/draw_photo.mjs';
const LUT = Array.from({ length: 256 }, (_, v) => linear([v])[0]), back = v => 255 * (v <= .0031308 ? v * 12.92 : 1.055 * Math.min(1, v) ** (1 / 2.4) - .055);
/** As the plastic of the real one looks. */
export const REAL = { Y: [238, 215, 60], W: [225, 222, 212], B: [35, 100, 165], G: [80, 175, 75], R: [175, 35, 38], O: [240, 108, 42] };
const inside = (p, x, y) => { let c = false; for (let i = 0, j = p.length - 1; i < p.length; j = i++) if ((p[i][1] > y) !== (p[j][1] > y) && x < (p[j][0] - p[i][0]) * (y - p[i][1]) / (p[j][1] - p[i][1]) + p[i][0]) c = !c; return c; };
/** Which field is at each point of a side, 240 x 240: its number in PLACES, or -1: a gap, dark, with a little colour of the star. A field ends a little inside its outline. */
const G = 240, MAP = (() => { const m = new Int8Array(G * G).fill(-1), fields = PLACES.map(([u, v]) => SIDES[0].cells.map(c => OUTLINE[c[0]]).find(p => inside(p, u, v))).map(p => { const c = [0, 1].map(k => p.reduce((s, q) => s + q[k], 0) / p.length); return p.map(q => q.map((v, k) => c[k] + (v - c[k]) * .97)); }); for (let y = 0; y < G; y++) for (let x = 0; x < G; x++) m[y * G + x] = fields.findIndex(p => inside(p, (x + .5) / G, (y + .5) / G)); return m; })();
/** face: 13 letters, the star first. o: as in the Skewb's test: {w, h, size, x, y, turn, tilt, lamp, slope, shine, noise, table, colours}. {img, q} */
export function draw(face, o, rnd) {
  const { w = 480, h = 640, size = .33, turn = 0, tilt = [0, 0], lamp = [1, 1, 1], slope = 0, shine = [], noise = 5, table = [168, 154, 134], colours = REAL } = o, data = new Uint8ClampedArray(w * h * 4);
  const q = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([x, y]) => { const a = x * Math.cos(turn) - y * Math.sin(turn), b = x * Math.sin(turn) + y * Math.cos(turn), z = 1 + .28 * (a * Math.sin(tilt[0]) + b * Math.sin(tilt[1])); return [w / 2 + (o.x || 0) * w + size * w * a * Math.cos(tilt[0]) / z, h / 2 + (o.y || 0) * h + size * w * b * Math.cos(tilt[1]) / z]; });
  const from = inverse(q), LIN = Object.fromEntries(Object.entries(colours).map(([k, v]) => [k, linear(v)])), board = linear(table);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    const rgb = [0, 0, 0];
    for (const [i, j] of [[.25, .25], [.75, .75]]) {
      const [u, v] = from(x + i, y + j), on = u >= 0 && v >= 0 && u < 1 && v < 1, k = on ? MAP[Math.floor(v * G) * G + Math.floor(u * G)] : -2, light = 1 + slope * (x / w - .5) + slope * .6 * (y / h - .5);
      const c = k === -2 ? board.map(a => a * (.85 + .15 * Math.sin(x / 23 + Math.sin(y / 60)))) : k < 0 ? LIN[face[0]].map(a => a * .35) : LIN[face[k]];
      let g = .015; if (k > -2) for (const [a, b, s, r] of shine) g += s * Math.exp(-(((u - a) ** 2 + (v - b) ** 2) / r / r));
      for (let n = 0; n < 3; n++) rgb[n] += (c[n] * light + (k === -1 ? g * .3 : k < -1 ? 0 : g)) * lamp[n] / 2;
    }
    const at = (y * w + x) * 4; for (let n = 0; n < 3; n++) data[at + n] = back(rgb[n]) + (rnd() - .5) * 2 * noise; data[at + 3] = 255;
  }
  return { img: { data, w, h }, q };
}
/** A real photo {data, w, h} with its side at q, in another light: lamp, slope and shine as above; tilted: tilt and turn. {img, q} */
export function again({ data, w, h }, q, { lamp = [1, 1, 1], slope = 0, shine = [], tilt = [0, 0], turn = 0, zoom = 1 }) {
  const out = new Uint8ClampedArray(w * h * 4), on = inverse(q), a = [w / 2, h / 2], corner = ([x, y]) => { const X = (x - a[0]) * zoom, Y = (y - a[1]) * zoom, u = X * Math.cos(turn) - Y * Math.sin(turn), v = X * Math.sin(turn) + Y * Math.cos(turn), z = 1 + .28 * (u * Math.sin(tilt[0]) + v * Math.sin(tilt[1])) / (w / 2); return [a[0] + u * Math.cos(tilt[0]) / z, a[1] + v * Math.cos(tilt[1]) / z]; };
  const photo = [[0, 0], [w, 0], [w, h], [0, h]].map(corner), from = inverse(photo);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    const [s, t] = from(x + .5, y + .5), X = Math.max(0, Math.min(w - 1, Math.floor(s * w))), Y = Math.max(0, Math.min(h - 1, Math.floor(t * h))), i = (Y * w + X) * 4, at = (y * w + x) * 4, light = Math.max(.15, 1 + slope * (x / w - .5) + slope * .6 * (y / h - .5)), [u, v] = shine.length ? on(X, Y) : [9, 9];
    let g = 0; if (u > 0 && v > 0 && u < 1 && v < 1) for (const [c, d, k, r] of shine) g += k * Math.exp(-(((u - c) ** 2 + (v - d) ** 2) / r / r));
    const l = [LUT[data[i]], LUT[data[i + 1]], LUT[data[i + 2]]]; for (let n = 0; n < 3; n++) out[at + n] = back((l[n] * light + g) * lamp[n]); out[at + 3] = 255;
  }
  const place = maker(photo); return { img: { data: out, w, h }, q: q.map(([x, y]) => place(x / w, y / h)) };
}
