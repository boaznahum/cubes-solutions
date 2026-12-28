/* A lamp that shines on some stickers (#134): six faces with plain colours, on each cube some squares of up to three faces
   washed out with white. Is the true cube still among those that fit?
   Run, from the root of the repository:  node tools/2x2/qa/glare.mjs [N, 300 if left out] */
import { Cube, SOLVED } from '../../../apps/2x2/src/cube.js';
import { assemble, oneName } from '../../../apps/2x2/src/assemble.js';
import { scramble } from '../../../apps/2x2/test/solve.mjs';
const N = +(process.argv[2] || 300), RGB = { Y: [236, 222, 50], W: [226, 224, 222], B: [40, 100, 205], G: [50, 165, 80], R: [195, 40, 52], O: [244, 125, 38] };
let seed = 7;
const rnd = k => { seed = (seed * 48271) % 2147483647; return seed % k; }, spin = s => [s[2], s[0], s[3], s[1]];
for (const [name, low, high] of [['weak', .15, .25], ['middle', .3, .4], ['strong', .45, .55]]) {
  let right = 0, none = 0, wrong = 0, alone = 0;
  for (let k = 0; k < N; k++) {
    const c = new Cube(SOLVED).turn(scramble(k + 1, 20));
    const faces = [...'UDFBRL'].map(f => {
      let s = ['11', '12', '21', '22'].map(i => RGB[c.colours[f + i]].map(v => Math.max(0, Math.min(255, v + rnd(17) - 8))));
      for (let w = rnd(4); w; w--) s = spin(s);
      return s;
    });
    for (let j = 1 + rnd(3); j; j--) {                        // up to three faces with a lamp on one or two squares
      const f = rnd(6), at = rnd(4), mix = low + rnd(101) / 100 * (high - low);
      for (const i of rnd(2) ? [at] : [at, at ^ 1]) faces[f][i] = faces[f][i].map(v => Math.round(v + (255 - v) * mix));
    }
    faces.sort(() => rnd(2) - .5);
    const r = assemble(faces.map(squares => ({ squares })));
    if (r.error) none++;
    else if (r.cubes.some(x => oneName(x.colours) === oneName(c.colours))) { right++; if (r.cubes.length === 1) alone++; }
    else wrong++;
  }
  console.log(`${name} shine, ${N} cubes: true cube found ${right} (the only one ${alone}), asks for new photos ${none}, a wrong cube ${wrong}`);
}
