// Six photos -> the cube, without pictures: what the photo reader gives for made-up cubes, in any order and any way round, in even, warm, dark and uneven light, with a lamp's shine, and with long tiles seen wrong.
//   node test/read_squares.mjs [N] [SEED]     N cubes for each kind (60)     Exit 1: a wrong cube in silence, or fewer than 95 of 100 right
import { reader } from '../src/assemble.js';
import { FACES } from '../src/cube.js';
import { LINES, WAY, cell } from '../src/real.js';
import { SOLVED, anyCube, random } from './_solved.mjs';
const N = +(process.argv[2] || 60), rnd = random(+(process.argv[3] || 1)), { assemble, fits } = reader(SOLVED()), pick = n => Math.floor(rnd() * n), some = (a, b) => a + rnd() * (b - a);
const RGB = { W: [208, 208, 190], B: [31, 90, 165], O: [226, 100, 35], Y: [205, 206, 40], G: [57, 168, 52], R: [190, 52, 51] };
const lin = v => { v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }, back = v => Math.round(255 * (v <= .0031308 ? v * 12.92 : 1.055 * Math.min(1, v) ** (1 / 2.4) - .055));
const KINDS = {
  'even light': () => [1, 1, 1], 'a warm lamp': (_, all) => all.warm, 'dark': (_, all) => all.dim, 'each photo its own light': () => [some(.6, 1.3), 1, some(.5, 1.2)].map(v => v * some(.5, 1.2)), 'shine on some tiles': () => [1, 1, 1], 'own light and shine': () => [some(.7, 1.2), 1, some(.6, 1.1)].map(v => v * some(.6, 1.1)), 'one line seen wrong': () => [1, 1, 1],
};
let bad = 0, many = 0;
for (const [kind, light] of Object.entries(KINDS)) {
  const n = { right: 0, noticed: 0, SILENT: 0 };
  for (let i = 0; i < N; i++) {
    const cube = anyCube(rnd), long = cube.long(), all = { warm: [some(1, 1.25), 1, some(.45, .8)], dim: Array(3).fill(some(.2, .4)) }, shiny = kind.includes('shine') ? pick(6) : -1, wrong = kind.startsWith('one line') ? pick(6) : -1, line = pick(12);
    const photos = [...FACES].sort(() => rnd() - .5).map((f, p) => {
      const way = WAY[pick(4)], id = k => cell(f, way[k]), lamp = light(p, all), shone = new Set(p === shiny ? [0, 1, 2].map(() => pick(9)).filter(k => k !== 4) : []), white = some(.1, .4);
      const squares = way.map((_, k) => { const b = some(.85, 1.05); return RGB[cube.colours[id(k)]].map((v, j) => Math.max(0, Math.min(255, back(Math.min(1, lin(v) * b * lamp[j] + (shone.has(k) ? white : 0))) + pick(9) - 4))); });
      return { squares, joins: LINES.map(([a, b], l) => { const j = long[id(a)] === id(b); return [a, b, (p === wrong && l === line ? !j : j) ? some(.65, 1.05) : some(0, .15)]; }) };
    });
    const r = assemble(photos), same = fits(cube); if (same.length > 1) many++;
    n[r.cube && r.all.some(c => c.look() === cube.look()) ? 'right' : r.error || !r.sure ? 'noticed' : 'SILENT']++;
    if (r.cube && r.all.length !== same.length && r.all.some(c => c.look() === cube.look())) n.other = (n.other || 0) + 1;
  }
  if (n.SILENT || n.right < .95 * N) bad++; console.log(kind.padEnd(28), JSON.stringify(n));
}
console.log(`cubes that look like another one on six photos: ${many} of ${N * Object.keys(KINDS).length}`); process.exit(bad ? 1 : 0);
