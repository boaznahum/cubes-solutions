// Which hidden faces the guiding draws, and how large the cube is then (#258, #268): only those that matter for the piece, the slots or the moves, and none when none does. They change only where a new piece, a new hold of step 2 or a new case begins. place() and its geometry are those of the 3x3 app (its src/view.js), on the big 3x3.
import { kind, moved, pieceOf } from './cube.js';
const HIDDEN = 'LBD', OUT = 2.76, C30 = Math.cos(Math.PI / 6);      // OUT: so far out the hidden faces float, in cubies of the big 3x3 (render.js: 4.6 small ones)
/** The hidden faces that these outlines need, so that every outlined square is seen. only: one square, not its piece; a red outline too. */
const of = marks => (marks || []).flatMap(m => { const [a, ...more] = m.place.split(' '); return [a, ...more, ...(m.colour !== 'red' && !m.only ? pieceOf(a) : [])]; }).map(id => id[0]).filter(f => HIDDEN.includes(f));
/** The hidden faces that an arrow lies on. */
const under = a => (a[0] === 'tile' || a[0] === 'to' ? a.slice(1, 3).map(t => t[0]) : []).filter(f => HIDDEN.includes(f));
/** All outlines of a page that the reader has time to look at: before the turns, those of the words and of the cases, and at the end. */
const lists = s => [s.before, s.open, ...s.acts.filter(a => a.marks && !a.flash).map(a => a.marks), ...(s.tries || []).map(t => t.all), ...s.lines.map(l => l.marks), (s.tiles || (s.tile ? [s.tile] : [])).map(place => ({ place, colour: 'orange' })), s.marks];
/** Step 2, before a case is found: the colour, the side and the turn of the bottom that the page looks at. */
const hold = s => (s.place?.colour !== undefined && s.place.number === undefined ? [s.place.colour, s.place.side, s.place.dw].join() : null);
const BEGINS = (s, was) => s.round !== was.round || s.opens !== was.opens || !s.ends !== !was.ends || hold(s) !== null && hold(s) !== hold(was);
const KNOWN = new WeakMap();
/** For each page: its hidden faces, 'LBD' ... ''. The first pages and the opening of a step show all: there the reader compares the whole cube. */
export function needed(steps) {
  if (steps[0]?.lesson) return steps.map(s => s.faces);                // a lesson says itself what it needs (lesson.js)
  if (KNOWN.has(steps)) return KNOWN.get(steps);
  const runs = []; steps.forEach((s, i) => {
    if (!i || BEGINS(s, steps[i - 1])) runs.push({ pages: [], faces: new Set(), marked: false });
    const r = runs[runs.length - 1]; r.pages.push(i); if (s.opens || s.mend || s.end && s.title === 'No case fits') { r.marked = true; [...HIDDEN].forEach(f => r.faces.add(f)); }
    for (const l of lists(s)) if (l?.length) { r.marked = true; of(l).forEach(f => r.faces.add(f)); } s.acts.forEach(a => (a.arrows || []).forEach(x => under(x).forEach(f => r.faces.add(f))));
  });
  const out = []; runs.forEach((r, k) => { const like = r.marked ? r : runs.slice(k + 1).find(x => x.marked) || runs.slice(0, k).reverse().find(x => x.marked) || r, f = [...HIDDEN].filter(x => like.faces.has(x)).join(''); r.pages.forEach(i => { out[i] = f; }); });
  KNOWN.set(steps, out); return out;
}

const flat = ([x, y, z]) => [(x - z) * C30, (x + z) / 2 - y], FAR = 1.5 + OUT + .1, H = 1.5;
const SHAPE = { cube: [[-H, H, -H], [H, H, -H], [H, -H, -H], [H, -H, H], [-H, -H, H], [-H, H, H]], L: [[-FAR, H, -H], [-FAR, H, H], [-FAR, -H, H], [-FAR, -H, -H]], B: [[-H, H, -FAR], [H, H, -FAR], [H, -H, -FAR], [-H, -H, -FAR]], D: [[-H, -FAR, -H], [H, -FAR, -H], [H, -FAR, H], [-H, -FAR, H]] };
for (const k in SHAPE) SHAPE[k] = SHAPE[k].map(flat);
const EDGE = .15, WORD = [[1.28, 5.6], [2.55, 5.85]];      // EDGE: the room round it, for the rim, an outline and the axis of a turn; WORD: the box of "bottom", right of that face (draw.js)
const boxed = ([[l, t], [r, b]]) => [[l, t], [r, t], [r, b], [l, b]], SLIDE = [.5, .25, .75, 0, 1];
/** Two shapes without a dent lie on each other, if no side of one of them parts them. */
const meet = (a, b) => ![a, b].some(q => q.some((p, i) => { const n = q[(i + 1) % q.length], u = [n[1] - p[1], p[0] - n[0]], on = l => l.map(([x, y]) => x * u[0] + y * u[1]), [A, B] = [on(a), on(b)]; return Math.max(...A) <= Math.min(...B) || Math.max(...B) <= Math.min(...A); }));
/** The largest cube with these faces in w x h that leaves the buttons free (boxes [left, top, right, bottom]): { s: one cubie, ox, oy: the middle of the cube }. In the middle if it can be, else it slides to a side. */
export function place(w, h, faces, free = []) {
  const shapes = ['cube', ...faces].map(k => SHAPE[k]); if (faces.includes('D')) shapes.push(boxed(WORD));
  const all = shapes.flat(), xs = all.map(p => p[0]), ys = all.map(p => p[1]), x0 = Math.min(...xs) - EDGE, x1 = Math.max(...xs) + EDGE, y0 = Math.min(...ys) - EDGE, y1 = Math.max(...ys) + EDGE, boxes = free.map(([l, t, r, b]) => boxed([[l, t], [r, b]])), least = faces === HIDDEN ? { s: 4, ox: w / 2, oy: h / 2 } : place(w, h, HIDDEN, free);      // least: with fewer faces never smaller than with all
  for (let s = Math.min(w / (x1 - x0), h / (y1 - y0)); s > least.s; s *= .985) for (const up of [.5, .25, 0]) for (const side of SLIDE) {
    const ox = (w - (x1 - x0) * s) * side - x0 * s, oy = (h - (y1 - y0) * s) * up - y0 * s, room = boxes.map(b => b.map(([x, y], i) => [(x - ox) / s + (i % 3 ? EDGE : -EDGE), (y - oy) / s + (i > 1 ? EDGE : -EDGE)]));
    if (!room.some(b => shapes.some(q => meet(q, b)))) return { s, ox, oy };
  }
  return least;
}
