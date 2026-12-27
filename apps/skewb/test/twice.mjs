// One face photographed twice, in another light and turned round: does the app say so, about the right two? And six good photos: never.   node test/twice.mjs [N, 12] [plastic]
import { Cube, FACES, SOLVED } from '../src/cube.js';
import { assemble, nearness } from '../src/assemble.js';
import { readFace } from '../src/photos.js';
import { KINDS, draw, random } from './draw_photo.mjs';
const S = { U: ['UULB', 'UURB', 'UURF', 'UULF'], F: ['FULF', 'FURF', 'FDRF', 'FDLF'], R: ['RURF', 'RURB', 'RDRB', 'RDRF'], B: ['BURB', 'BULB', 'BDLB', 'BDRB'], L: ['LULB', 'LULF', 'LDLF', 'LDLB'], D: ['DDLF', 'DDRF', 'DDRB', 'DDLB'] };
const N = +process.argv[2] || 12, plastic = process.argv[3] === 'plastic', r = random(23), n = k => Math.floor(r() * k); let bad = 0;
for (const kind of ['straight', 'a warm lamp', 'uneven light', 'dark']) {
  let right = 0, other = 0, silent = 0, good = 0; const near = [], far = [], says = {};
  for (let i = 0; i < N; i++) {
    const c = new Cube(SOLVED).turn(Array.from({ length: 40 }, () => ['R', "R'", 'L', "L'", 'y', 'side'][n(6)]).join(' ')), six = [...FACES].map(f => [c.colours[f], ...S[f].map(id => c.colours[id])]), of = KINDS[kind](r), read = l => l.map(f => { const { img, q } = draw(f, { ...of(), plastic }, r); return readFace(img, q); });
    const ok = read(six); if (assemble(ok).error !== 'twice') good++;
    const a = n(6), b = (a + 1 + n(5)) % 6, w = n(4), l = six.slice(); l[b] = [six[a][0], ...[0, 1, 2, 3].map(k => six[a][(k + w) % 4 + 1])]; const f = read(l), x = assemble(f); near.push(nearness(f[a], f[b])); for (let p = 0; p < 6; p++) for (let q = 0; q < p; q++) far.push(nearness(ok[p], ok[q]));
    if (x.error === 'twice' && x.photos.join() === [a, b].sort().join()) right++; else if (x.error) { other++; const t = x.error; says[t] = (says[t] || 0) + 1; } else silent += x.unsures[0].length ? 0 : 1, says[`offers ${x.cubes.length}`] = (says[`offers ${x.cubes.length}`] || 0) + 1;
  }
  console.log(`${kind}: said so about the right two ${right} of ${N}, another message ${other}, a Skewb without a word ${silent}; good photos taken as good ${good} of ${N}; two photos of one face are at most ${Math.max(...near).toFixed(1)} apart, two faces at least ${Math.min(...far).toFixed(1)}`, says); if (silent || good < N) bad++;
}
process.exit(bad ? 1 : 0);
