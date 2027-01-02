// A photo of one side -> where the side is, which of the two kinds it is, and the colour of its squares. This cube has two small faces, two by two, and four sides, two by three, and a side may stand or lie in the photo.
// So the shared reader (apps/shared/net.js) is asked three times, each time with another net of black lines, and the net that fits best wins. Two by two also fits on a part of a side: a long net that fits goes before it.
import { reader } from '../../shared/net.js';
import { maker, onto } from '../../shared/shape.js';
import { linear } from '../../shared/light.js';
export { onto };
/** The three nets: so many squares across and down. */
export const KINDS = { small: [2, 2], stands: [2, 3], lies: [3, 2] };
const RIM = .018;
/** The places on a face of w x h squares, as net.js wants them: the black lines at the crossings and in the middle between two of them, each with the squares round it. */
function layout([w, h]) {
  const fields = [], dark = [], x = i => (i === 0 ? RIM * 2 / w : i === w ? 1 - RIM * 2 / w : i / w), y = i => (i === 0 ? RIM * 2 / h : i === h ? 1 - RIM * 2 / h : i / h), has = l => l.filter(([r, c]) => r >= 0 && c >= 0 && r < h && c < w).map(([r, c]) => r * w + c);
  for (let r = 0; r < h; r++) for (let c = 0; c < w; c++) fields.push([(c + .5) / w, (r + .5) / h]);
  for (let r = 0; r <= h; r++) for (let c = 0; c <= w; c++) {
    dark.push([x(c), y(r), has([[r - 1, c - 1], [r - 1, c], [r, c - 1], [r, c]])]);
    if (c < w) dark.push([(c + .5) / w, y(r), has([[r - 1, c], [r, c]])]); if (r < h) dark.push([x(c), (r + .5) / h, has([[r, c - 1], [r, c]])]);
  }
  return { fields, dark };
}
const LOST = {}, make = (kind, more) => { const [w, h] = KINDS[kind], n = Math.max(w, h); return reader({ ...layout([w, h]), around: kind === 'small' ? 7 : 6, spot: .26 / n, worst: 8, points: [4, .06 / n], ...more }); };
/** quick: only the first guesses, the dark shapes; slow: everything that the shared reader knows. */
const quick = Object.fromEntries(Object.keys(KINDS).map(k => [k, make(k, { noNet: (img, settle, near) => (near ? null : { q: LOST, fit: -1 }) })])), slow = Object.fromEntries(Object.keys(KINDS).map(k => [k, make(k)]));
const SURE = .42, CLEAR = .6, d = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
/** Seen from above a side is two by three: a net that is much longer or shorter than that loses. */
function bent(q, kind) { const [w, h] = KINDS[kind], r = (d(q[0], q[1]) + d(q[3], q[2])) / (d(q[0], q[3]) + d(q[1], q[2])) * h / w; return Math.max(0, .8 - Math.min(r, 1 / r)) * 1.2; }
/** How well a net fits in these corners, moved a little: {q, fit, kind}. */
function at(img, kind, q) { const f = slow[kind].findFace(img, q); return { q: f.q, kind, fit: f.fit - bent(f.q, kind) }; }
/** A small net may lie on a part of a side. Is there one row more, on one of its four sides? It begins at the far edge, which is an edge of the cube too, and goes half as far again. */
function longer(img, q) {
  const more = (a, b, c, e) => { const v = [0, 1].map(k => (c[k] - a[k] + e[k] - b[k]) * .75); return [[a[0] + v[0], a[1] + v[1]], [b[0] + v[0], b[1] + v[1]]]; }, [a, b, c, e] = q, [dl, dr] = more(a, b, e, c), [ul, ur] = more(e, c, a, b), [rt, rb] = more(a, e, b, c), [lt, lb] = more(b, c, a, e);
  return best([['stands', [a, b, dr, dl]], ['stands', [ul, ur, c, e]], ['lies', [a, rt, rb, e]], ['lies', [lt, b, c, lb]]].filter(([, p]) => p.every(([x, y]) => x > 0 && y > 0 && x < img.w && y < img.h)).map(([kind, p]) => { let f = at(img, kind, p); for (let n = 0; n < 3 && f.fit > .25 && f.fit < CLEAR; n++) { const g = at(img, kind, f.q); if (g.fit < f.fit + .005) break; f = g; } return f; }));
}
const best = l => l.reduce((a, b) => (!a || b.fit > a.fit ? b : a), null), NEARLY = .1;
/** The best of what the three nets have found. */
function choose(img, l) {
  const long = best(l.filter(f => f.kind !== 'small')), small = best(l.filter(f => f.kind === 'small')); if (!small || long && long.fit > SURE && long.fit > small.fit - NEARLY) return long;
  if (small.fit <= SURE && long && long.fit > small.fit) return long; const more = longer(img, small.q); return more && more.fit > SURE && more.fit > small.fit - NEARLY * 3 ? more : small;
}
/** near: corners that the reader has placed roughly. {q, kind, sure, fit}: the four corners, which net, and is it certain? */
export function findFace(img, near) {
  if (near) { const f = best(Object.keys(KINDS).map(k => at(img, k, near))); return { ...f, sure: f.fit > SURE }; }
  for (const by of [quick, slow]) {
    const l = []; for (const k of ['stands', 'lies', 'small']) { const f = by[k].findFace(img); if (Array.isArray(f.q)) l.push(at(img, k, f.q)); if (k !== 'small' && l.some(x => x.fit > CLEAR)) break; }      // a long net that fits so well needs no other
    const f = l.length && choose(img, l); if (f && (f.fit > SURE || by === slow)) return { ...f, sure: f.fit > SURE };
  }
}
const middle = l => l.sort((x, y) => x - y)[l.length >> 1], GLARE = 45;
/** The squares in these corners, row by row: {cols, squares}, as assemble.js wants them. A lamp that shines on a part of a sticker adds white to it: then its colour is taken beside the glare, where the weakest of red, green and blue is the weakest. glare: how much white light the square has more at its brightest than where its colour was taken (0 to 1, linear): a little of it may lie there too. */
export function readFace({ data, w, h }, { q, kind }) {
  const [W, H] = KINDS[kind], to = maker(q), squares = [], glare = [];
  for (let r = 0; r < H; r++) for (let c = 0; c < W; c++) {
    let l = []; for (let i = -5; i <= 5; i++) for (let j = -5; j <= 5; j++) { const [x, y] = to((c + .5 + i * .06) / W, (r + .5 + j * .06) / H).map(Math.round); if (x >= 0 && y >= 0 && x < w && y < h) { const a = (y * w + x) * 4; l.push([data[a], data[a + 1], data[a + 2]]); } }
    if (!l.length) { squares.push([0, 0, 0]); glare.push(0); continue; }
    const low = p => Math.min(...p); l.sort((a, b) => low(a) - low(b)); const top = low(l[Math.floor(l.length * .95)]); if (low(l[Math.floor(l.length * .9)]) - low(l[Math.floor(l.length * .1)]) > GLARE) l = l.slice(Math.floor(l.length * .04), Math.ceil(l.length * .3)); const own = [0, 1, 2].map(k => middle(l.map(p => p[k]))); squares.push(own); glare.push(Math.max(0, linear([top, top, top])[0] - linear([low(own), 0, 0])[0]));
  }
  return { cols: W, squares, glare };
}
