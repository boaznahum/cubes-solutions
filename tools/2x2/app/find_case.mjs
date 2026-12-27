// Which random cube shows a rare sentence of the 2x2 app? Prints the first number for each, to look at with: node apps/2x2/test/show.mjs beginner NUMBER
//   node tools/2x2/app/find_case.mjs [PART OF A SENTENCE ...]      nothing: four rare ones
import { Cube, SOLVED } from '../../../apps/2x2/src/cube.js';
import { script } from '../../../apps/2x2/src/guide.js';
import { CASES, scramble } from '../../../apps/2x2/test/solve.mjs';
const want = process.argv.length > 2 ? process.argv.slice(2) : ['these three', 'these two, because', 'never exactly', 'on top, but'], got = {};
for (let k = 1; k < 3000 && Object.keys(got).length < want.length; k++) for (const s of script(new Cube(SOLVED).turn(scramble(k)), CASES, 'beginner')) for (const w of want) if (!got[w] && s.acts.some(a => (a.say || String(a)).includes(w))) got[w] = k;
for (const w of want) console.log(`${w}: ${got[w] || 'in none of 3000'}`);
