// The names of the moves (#217): a letter is a corner, as the reader holds the puzzle. A capital turns half the puzzle round it, a small one twists only the corner; with ' anticlockwise.
// And for Step 1 the simple 2x2 cube as a map: which corner comes next.
import { solved, step as move } from './cube.js';
import { Drawing } from './draw.js';
import { arrows } from './arrows.js';
import { camera } from './render.js';
import { look } from './see.js';
import { OPEN } from './way.js';
import { kept } from '../../shared/drawing.js';
const LETTER = { URF: 'R', ULF: 'L', URB: 'B', ulf: 'l', drf: 'd' };
/** The letter of a movement: "R'"; null: it has none (the whole puzzle, or a corner that the method doesn't use). */
export const short = m => { const c = String(m.what).replace("'", ''); return LETTER[c] ? LETTER[c] + (String(m.what).endsWith("'") ? "'" : '') : null; };
export const NAMED = ['URF', "URF'", 'ULF', "ULF'", 'URB', "URB'", 'ulf', "ulf'", 'drf', "drf'"].map(what => ({ kind: what[0] === what[0].toUpperCase() ? 'turn' : 'twist', what }));

/** Moves as small cubes: what goes round has its colours, the rest is pale, and an arrow shows the way. cube: with its corners twisted half a click. which: these moves; none: each letter once. */
export function chart(box, cube, words, eye, which = null) {
  const all = which ? which.map(what => NAMED.find(m => m.what === what)) : NAMED.filter(m => !m.what.endsWith("'")), two = !!which; box.classList.toggle('two', two);      // with ' only the ring goes the other way
  box.replaceChildren(...all.map(m => { const e = document.createElement('figure'), c = document.createElement('canvas'), t = document.createElement('figcaption'); t.textContent = short(m); t.dir = 'ltr'; e.append(t, c); return e; }), ...(words ? [Object.assign(document.createElement('p'), { textContent: words })] : []));
  box.querySelectorAll('canvas').forEach((c, i) => { const d = new Drawing(c, true), goes = new Set(move(cube, all[i]).moving), from = two && all[i].what.startsWith('URF') ? [45, 35.26] : { URB: [36, 40], URF: [8, 13] }[all[i].what];      // the ring at the back would be only a line, and the axis of R points at us; alone R is looked at straight
    if (from) d.view = { yaw: from[0], pitch: from[1] }; d.stays = q => !goes.has(q); d.arrows = arrows(all[i], from ? camera(...from).slice(6) : eye).map(pts => ({ pts, axis: pts.axis, far: pts.far })); d.show(cube); });
}

const ORDER = 'BRGO';
const nextTo = c => ORDER[(ORDER.indexOf(c) + 1) % 4];
/** The two side colours of a white corner, in the order of the ring: the second comes after the first. */
export const pairOf = colours => { const l = colours.filter(c => c !== 'W'); return nextTo(l[0]) === l[1] ? l : [l[1], l[0]]; };
/** The simple cube of Step 1, small: white below, this side colour in front; numbers: {place: number}, null: all in colour. */
export function map(canvas, front, numbers) {
  let cube = move(move(solved(), OPEN).next, { kind: 'hold', what: 'FD' }).next; for (let i = 0; i < 4 && look(cube)['DRF.F'] !== front; i++) cube = move(cube, { kind: 'hold', what: 'UR' }).next;
  const d = kept(canvas) || new Drawing(canvas, true); d.simple = { cube, numbers }; d.show(cube);
}
