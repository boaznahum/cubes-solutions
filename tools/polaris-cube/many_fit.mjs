// How many cubes fit the six photos of a cube a few turns from solved, for 200 seconds: the app keeps at most 4
// for "Which one is yours?" (#57). Prints the counts.   node tools/polaris-cube/many_fit.mjs
import { execFileSync } from 'node:child_process';
import { assemble, together } from '../../apps/polaris-cube/src/assemble.js';
import { solved, step } from '../../apps/polaris-cube/src/cube.js';
import { SIDES, read } from '../../apps/polaris-cube/src/hand.js';
import { mix } from '../../apps/polaris-cube/src/live.js';
import { PLACES, findFace, readFace } from '../../apps/polaris-cube/src/photos.js';
import { CLOSE, OPEN } from '../../apps/polaris-cube/src/way.js';
import { draw, random } from '../../apps/polaris-cube/test/draw_photo.mjs';
const r = random(9), hist = {}; const t0 = Date.now(); let worst = null;
for (let n = 0; Date.now() - t0 < 200000; n++) {
  const turns = n % 5, c = read([OPEN, ...mix(turns, r), CLOSE].reduce((a, m) => step(a, m).next, solved())), six = SIDES.map(s => PLACES.map(([u, v], i) => c[s.cells.filter(x => x[0].startsWith('star') === !i).map(([id, x, y, w, h]) => [Math.hypot(x + w / 2 - u, y + h / 2 - v), id]).sort((a, b) => a[0] - b[0])[0][1]]));
  if (new Set(six.map(s => s[0])).size < 6) continue;
  const e = together(six.map(s => s.map(k => Object.fromEntries([...'YWBGRO'].map(c => [c, c === k ? 0 : 30])))), six.map(s => s[0])); hist[e.cubes.length] = (hist[e.cubes.length] || 0) + 1; if (e.cubes.length > 4) worst = turns;
}
console.log(hist, worst);
