/**
 * For a cube entered "By hand" that the 3x3 app refuses (#203): are the squares right, and only some sides turned?
 * Takes the six sides as the screen shows them, in the app's order, nine letters each (W Y B G R O, top row first),
 * says what the app says, and lists every way of turning the side pictures (quarter turns clockwise, sides 1..6)
 * that gives a cube that can be.
 *
 *   node tools/beginner-3x3/hand_turned.mjs WBYBBYOGG YOROOOGGB RGORGBOWW BRRRRORRO BWYWWWWYY GYGGYYWBB
 */
import { CENTRES, SIDES, possible } from '../../apps/beginner-3x3/src/hand.js';
import { NAMES } from '../../apps/beginner-3x3/src/legal.js';

const sides = process.argv.slice(2).map(s => s.toUpperCase());
if (sides.length !== 6 || sides.some(s => !/^[WYBGRO]{9}$/.test(s))) throw new Error('Give six sides of nine letters (W Y B G R O).');
const code = Object.fromEntries(Object.entries(NAMES).map(([k, v]) => [v[0].toUpperCase(), k]));
const turned = (s, k) => (k ? turned([6, 3, 0, 7, 4, 1, 8, 5, 2].map(i => s[i]).join(''), k - 1) : s);
const cube = ks => {
  const colours = { ...CENTRES };
  sides.forEach((s, n) => [...turned(s, ks[n])].forEach((ch, i) => { const id = SIDES[n].cells[i][0]; if (!CENTRES[id]) colours[id] = code[ch]; }));
  return colours;
};
console.log('As entered:', possible(cube([0, 0, 0, 0, 0, 0])).why || 'a cube that can be');
const found = [];
for (let m = 0; m < 4096; m++) { const ks = [0, 1, 2, 3, 4, 5].map(n => (m >> (2 * n)) & 3); if (!possible(cube(ks)).why) found.push(ks.join('')); }
console.log('Quarter turns of sides 1..6 that give a cube that can be:', found.length ? found.join(' ') : 'none');
