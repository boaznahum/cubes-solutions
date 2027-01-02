// What the photo reader gives for a made-up cube: six photos, any way round, a little uneven. o.own: each photo in its own light; o.shine: a lamp shines on one of them.
import { FACES } from '../src/cube.js';
import { LINES, WAY, cell } from '../src/real.js';
const RGB = { W: [208, 208, 190], B: [31, 90, 165], O: [226, 100, 35], Y: [205, 206, 40], G: [57, 168, 52], R: [190, 52, 51] };
const lin = v => { v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }, back = v => Math.round(255 * (v <= .0031308 ? v * 12.92 : 1.055 * Math.min(1, v) ** (1 / 2.4) - .055));
export function shoot(cube, rnd, o = {}) {
  const long = cube.long(), some = (a, b) => a + rnd() * (b - a);
  return [...FACES].map((f, p) => {
    const way = WAY[Math.floor(rnd() * 4)], id = k => cell(f, way[k]), lamp = o.own ? [some(.7, 1.2), 1, some(.6, 1.1)].map(v => v * some(.6, 1.1)) : [1, 1, 1];
    return { squares: way.map((_, k) => { const b = some(.85, 1.05), g = o.shine && p === 2 && k % 3 === 0 ? some(.1, .4) : 0; return RGB[cube.colours[id(k)]].map((v, j) => back(Math.min(1, lin(v) * b * lamp[j] + g))); }), joins: LINES.map(([a, b]) => [a, b, long[id(a)] === id(b) ? some(.65, 1.05) : some(0, .15)]) };
  });
}
