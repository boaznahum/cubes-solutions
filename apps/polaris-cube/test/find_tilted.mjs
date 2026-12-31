// Does the finder see the side in Boaz's real photos when they are tilted, turned and nearer or farther (#236)? A corner more than 6 % of a side away is told.   node test/find_tilted.mjs [seed] [how many, 30]
import { findFace } from '../src/photos.js';
import { again, random } from './draw_photo.mjs';
import { COLOURS, load } from './load.mjs';
const seed = +process.argv[2] || 1, N = +process.argv[3] || 30, r = random(seed), names = COLOURS.flatMap(c => [`mixed1-${c}-star-straight`, `face-solved-${c}-straight`]), kept = {}; let ms = 0, wrong = 0, unsure = 0;
for (let i = 0; i < N; i++) {
  const n = names[Math.floor(r() * 12)], one = kept[n] ||= (() => { const img = load(n, 450, 600); return { img, q: findFace(img).q }; })(), o = { tilt: [(r() - .5) * .7, (r() - .5) * .7], turn: (r() - .5) * .8, zoom: .75 + r() * .3 }, { img, q } = again(one.img, one.q, o);
  const t = performance.now(), f = findFace(img); ms += performance.now() - t; const side = Math.hypot(q[0][0] - q[1][0], q[0][1] - q[1][1]), off = Math.min(...[0, 1, 2, 3].map(w => Math.max(...q.map((p, k) => Math.hypot(p[0] - f.q[(k + w) % 4][0], p[1] - f.q[(k + w) % 4][1]) / side))));
  if (off > .06) { f.sure ? wrong++ : unsure++; console.log(n, f.sure ? 'sure' : 'not sure', `${(100 * off).toFixed(0)} % beside`, JSON.stringify(o)); }
}
console.log(`seed ${seed}: beside it and sure ${wrong}, not sure ${unsure}, of ${N}; ${Math.round(ms / N)} ms each`); process.exit(wrong > N * .05 ? 1 : 0);
