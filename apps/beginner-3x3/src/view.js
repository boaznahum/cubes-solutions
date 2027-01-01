// Which hidden faces the guiding draws, and how large the cube is then (#258, #268; Boaz, 2027-01-01: only the face that matters, and none when none does; it must not jump).
import { squares } from './cube.js';
const HIDDEN = 'LBD', OUT = 2.75, C30 = Math.cos(Math.PI / 6);      // OUT: so far out the hidden faces float, as in render.js
const hidden = at => squares(at).map(id => id[0]).filter(f => HIDDEN.includes(f));
/** The faces for these outlines: a piece that the page speaks of shows all its colours; a place, and a piece on its way, only if nothing of it is seen on the cube. */
const of = (marks, way) => marks.filter(m => m.at).flatMap(m => { const l = hidden(m.at); return m.colour === 'orange' && !way || l.length === m.at.length ? l : []; });
const KNOWN = new WeakMap();
/** For each page of the guiding: the hidden faces, 'LD' ... ''. They change only where a new piece begins (BEGINS), never while it is on its way. */
const BEGINS = (s, was) => s.stage !== was.stage || s.round !== was.round;
export function needed(steps) {
  if (KNOWN.has(steps)) return KNOWN.get(steps);
  const runs = []; steps.forEach((s, i) => { if (!i || BEGINS(s, steps[i - 1])) runs.push({ pages: [], faces: new Set(), marked: false }); const r = runs[runs.length - 1]; r.pages.push(i);
    const lists = [s.before, ...s.acts.filter(a => a.marks).map(a => a.marks)]; if (lists.some(l => l.length)) r.marked = true; lists.forEach(l => of(l, s.at > 0).forEach(f => r.faces.add(f)));
    if (s.stage === 'start') { r.fixed = true; [...HIDDEN].forEach(f => r.faces.add(f)); } if (s.done) r.fixed = true; });      // the reader compares the whole cube; the solved one needs nothing
  // a page that speaks of no piece goes with its neighbour: the words of a step with its first piece, the words at its end with the last one
  runs.forEach((r, k) => { if (r.marked || r.fixed) return; const first = steps[r.pages[0]], on = runs.slice(k + 1).find(x => x.marked && steps[x.pages[0]].stage === first.stage), back = runs.slice(0, k).reverse().find(x => x.marked); const like = first.over ? back || on : on || back; if (like) r.faces = like.faces; });
  const out = []; runs.forEach(r => r.pages.forEach(i => { out[i] = [...HIDDEN].filter(f => r.faces.has(f)).join(''); })); KNOWN.set(steps, out); return out;
}

const flat = ([x, y, z]) => [(x - z) * C30, (x + z) / 2 - y], FAR = 1.5 + OUT + .1, H = 1.5;
const SHAPE = { cube: [[-H, H, -H], [H, H, -H], [H, -H, -H], [H, -H, H], [-H, -H, H], [-H, H, H]], L: [[-FAR, H, -H], [-FAR, H, H], [-FAR, -H, H], [-FAR, -H, -H]], B: [[-H, H, -FAR], [H, H, -FAR], [H, -H, -FAR], [-H, -H, -FAR]], D: [[-H, -FAR, -H], [H, -FAR, -H], [H, -FAR, H], [-H, -FAR, H]] };
for (const k in SHAPE) SHAPE[k] = SHAPE[k].map(flat);
const within = (q, [x, y]) => { const s = q.map((a, m) => { const b = q[(m + 1) % q.length]; return (b[0] - a[0]) * (y - a[1]) - (b[1] - a[1]) * (x - a[0]) > 0; }); return s.every(v => v === s[0]); };
const EDGE = .15;      // the room round it, for the rim, an outline and the axis of a turn
/** The largest cube with these faces in w x h that leaves the buttons free (boxes [left, top, right, bottom]): { s: one cubie, ox, oy: the middle of the cube }. */
export function place(w, h, faces, free = []) {
  const shapes = ['cube', ...faces].map(k => SHAPE[k]), all = shapes.flat(), [x0, x1, y0, y1] = [[0, Math.min], [0, Math.max], [1, Math.min], [1, Math.max]].map(([i, f], k) => f(...all.map(p => p[i])) + (k % 2 ? EDGE : -EDGE));
  const spots = free.flatMap(([l, t, r, b]) => Array.from({ length: 9 }, (_, i) => i / 8).flatMap(f => [[l + (r - l) * f, t], [l, t + (b - t) * f], [r, t + (b - t) * f]]));
  for (let s = Math.min(w / (x1 - x0), h / (y1 - y0)); s > 4; s *= .985) for (const up of [.5, .25, 0]) {
    const ox = (w - (x1 + x0) * s) / 2, oy = (h - (y1 - y0) * s) * up - y0 * s, k = 1 + .12 / 3;
    if (!spots.some(([x, y]) => shapes.some(q => within(q.map(p => p.map(v => v * k)), [(x - ox) / s, (y - oy) / s])))) return { s, ox, oy };
  }
  return { s: 4, ox: w / 2, oy: h / 2 };
}
