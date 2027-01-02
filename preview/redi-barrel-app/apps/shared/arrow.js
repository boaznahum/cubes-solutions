// The arrows on the puzzle: how one looks and how it grows (#140). Thick, tapered, purple with a white rim. Which arrows there are and where they lie, each app says itself: its src/arrows.js.
const PURPLE = ['#b05cff', '#7a1fd1'];
/** The points of an arrow: f(0) ... f(1). */
export const row = (f, n = 32) => Array.from({ length: n + 1 }, (_, i) => f(i / n));
/** The first n points of an arrow that grows; with two heads it grows from its middle to both sides. */
export const part = ({ pts, both }, n) => { const from = both ? Math.floor((pts.length - n) / 2) : 0; return pts.slice(from, from + n); };
/** Draws one: pts on the picture, s = the length of a cubie there. both: a head at each end, for two that change places; dash: a broken line; most: a head is never longer than this part of the arrow; bold: so many times as thick (the small pictures, #260). */
export function arrow(g, pts, s, { both = false, dash = false, most = .42, bold = 1 } = {}) {
  s *= bold;
  const [light, deep] = PURPLE, len = [0]; pts.forEach((p, i) => { if (i) len.push(len[i - 1] + Math.hypot(p[0] - pts[i - 1][0], p[1] - pts[i - 1][1])); });
  const all = len[len.length - 1], head = Math.min(.5 * s, all * most), at = l => { let i = 1; while (i < pts.length - 1 && len[i] < l) i++; const f = (l - len[i - 1]) / (len[i] - len[i - 1] || 1), a = pts[i - 1], b = pts[i], h = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, (b[0] - a[0]) / h, (b[1] - a[1]) / h]; };
  /** The outline of the piece from l0 to l1, with a head at the end, at the start, or without. */
  const shape = (l0, l1, tip, tail) => {
    const left = [], right = [], K = 28, put = (l, w) => { const [x, y, dx, dy] = at(l); left.push([x - dy * w, y + dx * w]); right.push([x + dy * w, y - dx * w]); }, a = l0 + (tail ? head : 0), b = l1 - (tip ? head : 0);
    if (tail) { left.push(at(l0).slice(0, 2)); put(a, .27 * s); }
    for (let i = 0; i <= K; i++) { const l = a + (b - a) * i / K; put(l, s * (both || dash ? .115 : .05 + .075 * l / (all - head))); }
    if (tip) put(b, .27 * s);
    return [...left, ...(tip ? [pts[pts.length - 1]] : []), ...right.reverse()];
  };
  const shapes = []; if (dash) { const n = Math.max(1, Math.round((all - head) / (.62 * s))), one = (all - head) / n; for (let i = 0; i < n; i++) shapes.push(shape(i * one, (i + .56) * one)); shapes.push(shape(all - head, all, true)); } else shapes.push(shape(0, all, true, both));
  const paint = g.createLinearGradient(...pts[0], ...pts[pts.length - 1]); paint.addColorStop(0, both ? deep : light); paint.addColorStop(1, deep);
  const path = () => { g.beginPath(); for (const l of shapes) { l.forEach((p, i) => (i ? g.lineTo(...p) : g.moveTo(...p))); g.closePath(); } };
  g.save(); g.lineJoin = g.lineCap = 'round';
  g.shadowColor = 'rgba(0,0,0,.45)'; g.shadowBlur = .14 * s; g.shadowOffsetY = .05 * s; g.strokeStyle = '#fff'; g.lineWidth = .15 * s; path(); g.stroke(); g.shadowColor = 'transparent';
  g.fillStyle = paint; g.fill(); g.strokeStyle = 'rgba(0,0,0,.25)'; g.lineWidth = .015 * s; g.stroke(); g.restore();
}
