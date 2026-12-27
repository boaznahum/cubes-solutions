// A cube as one short text, for "My cubes" and the page's address: its moves from the solved cube in the letters of the first hold, how it is held now, and if its corners are twisted half a click. No picture here.
import { AXIS, solved, step } from './cube.js';
import { read } from './live.js';
const face = v => Object.keys(AXIS).find(f => AXIS[f].every((x, i) => x === v[i])), OPEN = { kind: 'all', what: 60 }, CLOSE = { kind: 'all', what: -60 };
/** 'RF': this side of the first hold is on top now, and this one in front. */
export const holdOf = cube => face(cube.whole.slice(3, 6).map(v => v + 0)) + face(cube.whole.slice(6, 9).map(v => v + 0));
export const packed = cube => `${cube.moves.join('_')}~${holdOf(cube)}~${+cube.open}`;
/** The cube of such a text; an error if it is none. */
export function unpacked(text) {
  const [moves, hold, open, more] = String(text).split('~'); if (more !== undefined || !/^[01]$/.test(open)) throw new Error('no cube');
  let cube = step(solved(), OPEN).next; for (const m of moves ? moves.split('_') : []) cube = step(cube, read(m)).next;
  cube = step(cube, { kind: 'hold', what: hold }).next; return +open ? cube : step(cube, CLOSE).next;
}
/** Is it the same cube, held the same way? However it came there. */
export const alike = (a, b) => a.open === b.open && Object.keys(a.pose).every(q => a.pose[q].every((v, i) => Math.abs(v - b.pose[q][i]) < 1e-3));
