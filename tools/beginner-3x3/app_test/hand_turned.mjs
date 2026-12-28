// A cube that "By hand" refuses (#203): was a side entered turned? Tries all quarter turns of the six sides and says which give a cube that can be.
//   node tools/beginner-3x3/app_test/hand_turned.mjs [SIDES]     SIDES: six words of nine letters, as entered, row by row; without it: the cube of #203
import { SIDES, possible } from '../../../apps/beginner-3x3/src/hand.js';
import { legal } from '../../../apps/beginner-3x3/src/legal.js';
const sides = process.argv[2]?.split(',') || ['WBYBBYOGG', 'YOROOOGGB', 'RGORGBOWW', 'BRRRRORRO', 'BWYWWWWYY', 'GYGGYYWBB'];
const turn = s => [6, 3, 0, 7, 4, 1, 8, 5, 2].map(i => s[i]).join(''), put = l => Object.fromEntries(SIDES.flatMap((s, n) => s.cells.map(([id], i) => [id, l[n][i]])));
const now = possible(put(sides)); console.log('as entered:', now.why || 'all right', `(${now.wrong.length} squares marked)`); let found = 0;
const all = sides.map(s => { const l = [s]; for (let k = 0; k < 3; k++) l.push(turn(l[k])); return l; });
for (let n = 0; n < 4 ** 6; n++) { const by = [0, 1, 2, 3, 4, 5].map(i => Math.floor(n / 4 ** i) % 4), c = put(by.map((k, i) => all[i][k])); if (legal(c).ok) { found++; console.log('fits when the sides are turned clockwise by', by.map((k, i) => `side ${i + 1}: ${k * 90}`).join(', ')); } }
console.log(found, 'ways fit');
