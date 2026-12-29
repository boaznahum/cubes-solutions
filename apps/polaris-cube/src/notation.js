// The names of the moves (#217): a letter is a corner, as the reader holds the puzzle. A capital turns half the puzzle round it, a small one twists only the corner; with ' anticlockwise.
// And the ring of the four side colours round the white side, for Step 1: the order of the colours that nearly all cubes have (BOY).
import { step as move } from './cube.js';
import { Drawing } from './draw.js';
import { arrows } from './arrows.js';
import { camera } from './render.js';
const LETTER = { URF: 'R', ULF: 'L', URB: 'B', ulf: 'l', drf: 'd' };
/** The letter of a movement: "R'"; null: it has none (the whole puzzle, or a corner that the method doesn't use). */
export const short = m => { const c = String(m.what).replace("'", ''); return LETTER[c] ? LETTER[c] + (String(m.what).endsWith("'") ? "'" : '') : null; };
export const NAMED = ['URF', "URF'", 'ULF', "ULF'", 'URB', "URB'", 'ulf', "ulf'", 'drf', "drf'"].map(what => ({ kind: what[0] === what[0].toUpperCase() ? 'turn' : 'twist', what }));

/** The five letters as small cubes: what goes round has its colours, the rest is pale, and an arrow shows the way. cube: with its corners twisted half a click. */
export function chart(box, cube, words, eye) {
  const all = NAMED.filter(m => !m.what.endsWith("'"));      // each letter once: with ' only the ring goes the other way
  box.replaceChildren(...all.map(m => { const e = document.createElement('figure'), c = document.createElement('canvas'), t = document.createElement('figcaption'); t.textContent = short(m); t.dir = 'ltr'; e.append(t, c); return e; }),
    ...[Object.assign(document.createElement('p'), { textContent: words })]);
  box.querySelectorAll('canvas').forEach((c, i) => { const d = new Drawing(c, true), goes = new Set(move(cube, all[i]).moving), from = { URB: [36, 40], URF: [8, 13] }[all[i].what];      // seen a little otherwise, or the ring at the back is only a line, and the axis of R points at us
    if (from) d.view = { yaw: from[0], pitch: from[1] }; d.stays = q => !goes.has(q); d.arrows = arrows(all[i], from ? camera(...from).slice(6) : eye).map(pts => ({ pts, axis: pts.axis, far: pts.far })); d.show(cube); });
}

const ORDER = 'BRGO', INK = { B: '#1f55a5', R: '#e8323c', G: '#5fd05a', O: '#f07030' };
export const nextTo = c => ORDER[(ORDER.indexOf(c) + 1) % 4];
/** The two side colours of a white corner, in the order of the ring: the second comes after the first. */
export const pairOf = colours => { const l = colours.filter(c => c !== 'W'); return nextTo(l[0]) === l[1] ? l : [l[1], l[0]]; };
/** The ring as you look from above, white below, this colour in front. marked: these two have a frame: the sides of the corner in question. */
export function ring(front, marked, word) {
  const at = [[55, 95], [92, 58], [55, 21], [18, 58]], k = ORDER.indexOf(front), arrow = 'marker-end="url(#ringTip)" fill="none" stroke="#7a3fd0" stroke-width="3"';
  return `<svg viewBox="0 0 110 122" aria-hidden="true"><defs><marker id="ringTip" viewBox="0 0 8 8" refX="5" refY="4" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0L8 4L0 8z" fill="#7a3fd0"/></marker></defs>${['M31 78A32 32 0 0 0 39 88', 'M71 88A32 32 0 0 0 80 78', 'M80 38A32 32 0 0 0 71 28', 'M39 28A32 32 0 0 0 31 38'].map(d => `<path ${arrow} d="${d}"/>`).join('')}<circle cx="55" cy="58" r="13" fill="#fff" stroke="#888"/>${at.map(([x, y], i) => { const c = ORDER[(k + i) % 4], on = marked.includes(c); return `<circle cx="${x}" cy="${y}" r="13" fill="${INK[c]}" stroke="${on ? '#e5007d' : '#888'}" stroke-width="${on ? 4 : 1}"/>`; }).join('')}<text x="55" y="120" text-anchor="middle" font-size="12" fill="currentColor">${word}</text></svg>`;
}
