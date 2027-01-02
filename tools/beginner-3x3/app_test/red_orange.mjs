// How much lighter are the orange stickers than the red ones where they shine least, in every reading? The measure behind `lighter` in apps/beginner-3x3/src/assemble.js (#255). And how long the assembling takes, with and without `deep`.
//   node tools/beginner-3x3/app_test/red_orange.mjs SEEN.json      SEEN.json: from apps/beginner-3x3/test/colours_seen.cjs, of sets whose truth.json has "seen"
import fs from 'node:fs';
import { assemble } from '../../../apps/beginner-3x3/src/assemble.js';
import { linear } from '../../../apps/shared/light.js';
const mid = a => a.slice().sort((x, y) => x - y)[a.length >> 1], timed = f => { const t = performance.now(); assemble(f); return Math.round(performance.now() - t); };
for (const x of JSON.parse(fs.readFileSync(process.argv[2])).filter(x => x.truth.seen && x.deep)) {
  const light = c => mid(x.truth.seen.flatMap((s, i) => [...s].flatMap((l, k) => { const [r, , b] = linear(x.deep[i][k]); return l === c ? [r - b] : []; })));
  const faces = x.faces.map((squares, i) => ({ squares, deep: x.deep[i] }));
  console.log(`${x.name}, ${x.light}: red ${light('R').toFixed(3)}, orange ${light('O').toFixed(3)}, ${(light('O') / light('R')).toFixed(1)} times; ${timed(faces)} ms, without deep ${timed(faces.map(({ squares }) => ({ squares })))} ms`);
}
