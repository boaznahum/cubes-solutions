// "Is a square wrong? Tap it.": up to four squares were read as another colour. The nearest real cube is still the reader's, also after they put right one of these squares; and any tap, sensible or not, is answered fast. node test/mend.mjs [N]
import { anyCube, random, SOLVED } from './_solved.mjs';
import { NAMES, reader } from '../src/assemble.js';
import { byColours } from '../src/hand.js';
import { CELLS } from '../src/cube.js';
const R = reader(SOLVED()), { seenAs } = byColours(SOLVED(), R), rnd = random(8), many = +process.argv[2] || 60, C = Object.keys(NAMES), any = l => l[Math.floor(rnd() * l.length)], ids = CELLS.filter(id => id.slice(1) !== '22'); let bad = 0, slow = 0;
const timed = (...a) => { const t = performance.now(), r = R.mend(...a); slow = Math.max(slow, performance.now() - t); return r; };
for (const wrong of [1, 2, 3, 4]) {
  let right = 0;
  for (let i = 0; i < many; i++) {
    const mine = anyCube(rnd), read = { ...mine.colours }, off = [...ids].sort(() => rnd() - .5).slice(0, wrong); for (const id of off) read[id] = any(C.filter(c => c !== mine.colours[id]));
    const seen = seenAs(read), at = { face: off[0][0], k: (off[0][1] - 1) * 3 + +off[0][2] - 1, colour: mine.colours[off[0]] };      // (each face is held upright here)
    if ([timed(seen, []), timed(seen, [at])].every(r => r?.cube.look() === mine.look())) right++; else bad++;
  }
  console.log(`${right === many ? 'ok ' : 'BAD'} ${wrong} squares read wrong: ${right} of ${many} right, before and after one is put right`);
}
for (let i = 0; i < many; i++) timed(seenAs(anyCube(rnd).colours), [...ids].sort(() => rnd() - .5).slice(0, 1 + i % 3).map(id => ({ face: id[0], k: (id[1] - 1) * 3 + +id[2] - 1, colour: any(C) })));
console.log(`${slow < 2000 ? 'ok ' : 'BAD'} the slowest answer: ${Math.round(slow)} ms`); process.exit(bad || slow >= 2000 ? 1 : 0);
