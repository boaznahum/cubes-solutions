// A cube of a few turns whose six photos fit more than one cube, for "Which one is your cube?" (#236): draws them.   node test/few_turns.mjs OUT_DIR [turns, 3]      writes 1.png to 6.png and says how many cubes fit
import { execFileSync } from 'node:child_process';
import { assemble, together } from '../src/assemble.js';
import { solved, step } from '../src/cube.js';
import { SIDES, read } from '../src/hand.js';
import { mix } from '../src/live.js';
import { PLACES, findFace, readFace } from '../src/photos.js';
import { CLOSE, OPEN } from '../src/way.js';
import { draw, random } from './draw_photo.mjs';
const [out, turns = 3] = process.argv.slice(2), r = random(5);
for (let n = 0; n < 400; n++) {
  const c = read([OPEN, ...mix(+turns, r), CLOSE].reduce((a, m) => step(a, m).next, solved())), six = SIDES.map(s => PLACES.map(([u, v], i) => c[s.cells.filter(x => x[0].startsWith('star') === !i).map(([id, x, y, w, h]) => [Math.hypot(x + w / 2 - u, y + h / 2 - v), id]).sort((a, b) => a[0] - b[0])[0][1]]));
  if (new Set(six.map(s => s[0])).size < 6) continue;
  const exact = together(six.map(s => s.map(k => Object.fromEntries([...'YWBGRO'].map(c => [c, c === k ? 0 : 30])))), six.map(s => s[0])); if (exact.cubes.length < 2) continue;      // quick: as if every field was read right
  const photos = six.map(f => draw(f, { size: .36 }, r).img), x = assemble(photos.map(i => readFace(i, findFace(i).q)));
  if (x.cubes?.length > 1) { photos.forEach((p, i) => execFileSync('python3', ['-c', 'import sys; from PIL import Image; Image.frombytes("RGBA", (int(sys.argv[1]), int(sys.argv[2])), sys.stdin.buffer.read()).convert("RGB").save(sys.argv[3])', p.w, p.h, `${out}/${i + 1}.png`], { input: Buffer.from(p.data.buffer) })); console.log(`${x.cubes.length} cubes fit (try ${n + 1})`); process.exit(0); }
}
console.log('WRONG no such cube found'); process.exit(1);
