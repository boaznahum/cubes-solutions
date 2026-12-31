// The names of the moves (#217): a letter is a corner, as the reader holds the puzzle. A capital turns half the puzzle round it, a small one twists only the corner; with ' anticlockwise.
// And for Step 1 the simple 2x2 cube as a map: which corner comes next.
import { solved, step as move } from './cube.js';
import { Drawing } from './draw.js';
import { arrows } from './arrows.js';
import { look } from './see.js';
import { OPEN } from './way.js';
import { kept, quiet } from '../../shared/drawing.js';
import { T } from './words.js';
const LETTER = { URF: 'R', ULF: 'L', ULB: 'B', DLF: 'F', dlf: 'f', urf: 'r' };
/** The letter of a movement: "R'"; null: it has none (the whole puzzle, or a corner that the method doesn't use). */
export const short = m => { const c = String(m.what).replace("'", ''); return LETTER[c] ? LETTER[c] + (String(m.what).endsWith("'") ? "'" : '') : null; };
export const NAMED = ['URF', "URF'", 'ULF', "ULF'", 'ULB', "ULB'", 'DLF', "DLF'", 'dlf', "dlf'", 'urf', "urf'"].map(what => ({ kind: what[0] === what[0].toUpperCase() ? 'turn' : 'twist', what }));

/** Moves as small cubes: what goes round has its colours, the rest is pale, and an arrow shows the way. cube: with its corners twisted half a click. which: these moves; none: each letter once. */
export function chart(box, cube, words, eye, which = null) {
  const all = which ? which.map(what => NAMED.find(m => m.what === what)) : NAMED.filter(m => !m.what.endsWith("'")), two = !!which; box.classList.toggle('two', two);      // with ' only the ring goes the other way
  box.replaceChildren(...all.map(m => { const e = document.createElement('figure'), c = document.createElement('canvas'), t = document.createElement('figcaption'); t.textContent = short(m); t.dir = 'ltr'; e.append(t, c); return e; }), ...(words ? [Object.assign(document.createElement('p'), { textContent: words })] : []));
  box.querySelectorAll('canvas').forEach((c, i) => { const d = new Drawing(c, true), goes = new Set(move(cube, all[i]).moving);
    d.stays = q => !goes.has(q); d.arrows = arrows(all[i], eye).map(pts => ({ pts, axis: pts.axis, far: pts.far })); d.show(cube); });
}

/** The puzzle before a move, small, with the arrow of the move: beside the large one, which shows it afterwards. */
export function before(canvas, { cube, move: m }, eye, stays) {
  const d = kept(canvas) || new Drawing(canvas, true); d.simple = null; d.stays = stays || undefined; d.arrows = arrows(m, eye).map(pts => ({ pts, axis: pts.axis, far: pts.far })); d.show(cube);
  const g = d.g, n = canvas.width / 9; g.save(); g.fillStyle = quiet(); g.font = `600 ${n}px system-ui, sans-serif`; g.textAlign = 'center'; g.fillText(T('before'), canvas.width / 2, /^d/i.test(m.what) ? .8 * n : canvas.height - .12 * n);      /* the arrow of F and f is at the bottom: then the word is at the top */ g.restore();
}

const ORDER = 'BRGO';
const nextTo = c => ORDER[(ORDER.indexOf(c) + 1) % 4];
/** The two side colours of a white corner, in the order of the ring: the second comes after the first. */
export const pairOf = colours => { const l = colours.filter(c => c !== 'W'); return nextTo(l[0]) === l[1] ? l : [l[1], l[0]]; };
/** The simple cube of Step 1, small: white below, this side colour in front; numbers: {place: number}, null: all in colour. */
export function map(canvas, front, numbers) {
  let cube = move(move(solved(), OPEN).next, { kind: 'hold', what: 'FD' }).next; for (let i = 0; i < 4 && look(cube)['DRF.F'] !== front; i++) cube = move(cube, { kind: 'hold', what: 'UR' }).next;
  const d = kept(canvas) || new Drawing(canvas, true); d.simple = { cube, numbers }; d.stays = undefined; d.arrows = []; d.show(cube);
}
