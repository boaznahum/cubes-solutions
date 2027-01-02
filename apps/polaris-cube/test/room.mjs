// How large the cube can be on each screen (src/flat.js, room), with the buttons and the pictures that stand over the drawing, and with the hidden faces near (-) or further out (R, RD, D).   node test/room.mjs
import { FRONT, FRONT_D, HIDDEN, places, room } from '../src/flat.js';
const size = s => Math.max(.24 * s, 11.5);      // as wordOf in src/draw.js
for (const [w, h] of [[358, 324], [328, 305], [288, 237], [362, 339]]) for (const [name, b] of [['', []], ['tips', [w - 66, h - 93, w, h]], ['map', w < 300 ? [w - 88, h - 88, w, h] : [w - 112, h - 112, w, h]]]) {
  const boxes = [[0, h - 92, 64, h], [w - 76, 0, w, 44], ...(name ? [b] : [])];
  console.log(w, h, name.padEnd(4), ['', 'R', 'RD', 'D'].map(o => { const r = room(w, h, HIDDEN, places(o), { boxes, size, front: o.includes('D') ? FRONT_D : FRONT }); return `${o || '-'} ${r.s.toFixed(1)} at ${r.x.toFixed(0)},${r.y.toFixed(0)}`; }).join('  '));
}
