// Shapes in a photo: the four corners of a face, and any place on it. For every app (#140).
const mean = a => a.reduce((s, v) => s + v, 0) / a.length;

/** -> (u, v), each 0..1 across the face: its place in the photo. q = corners: top left, top right, bottom right, bottom left. */
export function maker(q) {
  const [a, b, c, d] = q, x1 = b[0] - c[0], x2 = d[0] - c[0], x3 = a[0] - b[0] + c[0] - d[0];
  const y1 = b[1] - c[1], y2 = d[1] - c[1], y3 = a[1] - b[1] + c[1] - d[1];
  const k = x1 * y2 - x2 * y1, g = (x3 * y2 - x2 * y3) / k, h = (x1 * y3 - x3 * y1) / k;
  return (u, v) => { const w = g * u + h * v + 1; return [((b[0] - a[0] + g * b[0]) * u + (d[0] - a[0] + h * d[0]) * v + a[0]) / w, ((b[1] - a[1] + g * b[1]) * u + (d[1] - a[1] + h * d[1]) * v + a[1]) / w]; };
}
export const onto = (q, u, v) => maker(q)(u, v);

export function hullOf(P) {
  P.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const turn = (a, b, c) => (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);
  const half = l => { const o = []; for (const p of l) { while (o.length > 1 && turn(o[o.length - 2], o[o.length - 1], p) <= 0) o.pop(); o.push(p); } o.pop(); return o; };
  return [...half(P), ...half(P.slice().reverse())];
}

/** The 4 corners round a shape: sides are taken away, the cheapest first, until 4 are left. */
export function fourSides(hull) {
  const area2 = (a, b, c) => Math.abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]));
  hull = hull.slice();
  while (hull.length > 4) {
    let best = [1e9, -1, null];
    hull.forEach((b, i) => {
      const n = hull.length, a = hull[(i + n - 1) % n], c = hull[(i + 1) % n], d = hull[(i + 2) % n];
      const r = [b[0] - a[0], b[1] - a[1]], s = [c[0] - d[0], c[1] - d[1]], k = r[0] * s[1] - r[1] * s[0];
      if (Math.abs(k) < 1e-9) return;
      const t = ((d[0] - a[0]) * s[1] - (d[1] - a[1]) * s[0]) / k, u = ((d[0] - a[0]) * r[1] - (d[1] - a[1]) * r[0]) / k;
      if (t < 1 || u < 1) return;
      const m = [a[0] + t * r[0], a[1] + t * r[1]], g = area2(b, m, c);
      if (g < best[0]) best = [g, i, m];
    });
    if (best[1] < 0) return null;
    const j = (best[1] + 1) % hull.length;
    hull[best[1]] = best[2];
    hull.splice(j, 1);
  }
  return hull.length === 4 ? hull : null;
}

/** Corners in the order top left, top right, bottom right, bottom left, as the photo shows them. */
export function inOrder(q) {
  const m = [mean(q.map(p => p[0])), mean(q.map(p => p[1]))];
  const s = q.slice().sort((a, b) => Math.atan2(a[1] - m[1], a[0] - m[0]) - Math.atan2(b[1] - m[1], b[0] - m[0]));
  const first = s.reduce((k, p, i) => (p[0] + p[1] < s[k][0] + s[k][1] ? i : k), 0);
  return [0, 1, 2, 3].map(i => s[(first + i) % 4]);
}
