// The colours in six photos (#140): which photo has which centre, in which light, and how far each square is from each colour. For every cube with a middle square and six colours; the size and the colours come in as parameters.
// A colour is compared as [lightness (half: shadows), and two colour numbers]. A photo is what net.js reads: {squares: [[red, green, blue], ...]}, row by row.
export const linear = rgb => rgb.map(v => { v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; });
export function labOf([r, g, b]) {
  const f = t => (t > .008856 ? Math.cbrt(t) : 7.787 * t + 16 / 116);
  const x = f((.4124 * r + .3576 * g + .1805 * b) / .9505), y = f(.2126 * r + .7152 * g + .0722 * b), z = f((.0193 * r + .1192 * g + .9505 * b) / 1.089);
  return [(116 * y - 16) * .5, 500 * (x - y), 200 * (y - z)];      // brightness counts half: shadows
}
export const far = (a, b) => Math.min(45, Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2])), mid = a => a.slice().sort((x, y) => x - y)[a.length >> 1];
export const under = (c, g) => c.map((v, k) => v / g[k]), sum = a => a[0] + a[1] + a[2];      // under: the same square in plain light
const perms = l => (l.length < 2 ? [l] : l.flatMap((x, i) => perms([...l.slice(0, i), ...l.slice(i + 1)]).map(p => [x, ...p])));
/** Square i after a quarter turn of the photo, clockwise; n squares in a row. */
export const spun = n => i => (i % n) * n + n - 1 - Math.floor(i / n);

const TINTS = []; for (let r = -.5; r <= .61; r += .1) for (let b = -1.1; b <= .51; b += .1) TINTS.push([r, b, 0]);
// A lamp that shines on some stickers (#134): each square is one of the six centres of this very cube, darker or brighter, with white light on top. Not a colour of the textbook: an orange may be nearly red.
const DARKER = [], SHINE = []; for (let a = -1.2; a < 1.21; a += .15) DARKER.push(a); for (let g = 0; g < .81; g += .04) SHINE.push(g);

/** The colours of one kind of cube. n: squares in a row; or, for another face, fields: how many, and centre: the place of the centre among them (0: the first). plain: {letter: [red, green, blue]}, its six colours in plain light; W is the white one. middle: how much the middle square counts when a photo's own light is looked for. */
export function colourReader({ n, fields = n * n, centre: M = fields >> 1, plain, middle: heavy }) {
  const CS = Object.keys(plain), LIN = Object.fromEntries(CS.map(c => [c, linear(plain[c])])), NOMINAL = Object.fromEntries(CS.map(c => [c, labOf(LIN[c])])), ORDERS = perms(CS);
  /** The light in the photos, if the centres have these colours: how strong its red, green and blue are. A warm lamp has little blue. */
  const light = (C, p) => [0, 1, 2].map(k => Math.max(.02, C.reduce((s, c, i) => s + c[k] * LIN[p[i]][k], 0) / C.reduce((s, c, i) => s + LIN[p[i]][k] ** 2, 0)));
  /** How far the six middle squares C (linear) are from the colours p in one light, and that light. */
  function named(C, p) {
    const g = light(C, p), tint = Math.abs(Math.log(g[0] / g[1])) + Math.abs(Math.log(g[2] / g[1]));
    return [p.reduce((s, c, i) => s + far(labOf(under(C[i], g)), NOMINAL[c]), 0) + 10 * tint, g];
  }
  /** The six centres: six different colours in one light. {centre: the colour of each photo's middle, lamp, own: the colour that each middle is nearest to, twice: photos whose middle is clearly another one's colour} */
  function centres(faces) {
    const C = faces.map(f => linear(f.squares[M]));
    let best = [1e9]; for (const p of ORDERS) { const [d, g] = named(C, p); if (d < best[0]) best = [d, p, g]; }
    const [, centre, lamp] = best, mids = C.map(c => labOf(under(c, lamp))), own = mids.map(m => CS.slice().sort((a, b) => far(m, NOMINAL[a]) - far(m, NOMINAL[b]))[0]);
    const twice = own.map((c, i) => (c !== centre[i] && far(mids[i], NOMINAL[centre[i]]) - far(mids[i], NOMINAL[c]) > 14 ? i : -1)).filter(i => i >= 0);
    return { centre, lamp, own, twice };
  }
  /** One photo's squares in this light. Its centre's colour is known: that tells how bright the photo is. */
  function inLight(face, colour, lamp) { const b = Math.min(3, Math.max(1 / 3, sum(under(linear(face.squares[M]), lamp)) / sum(LIN[colour]))); return face.squares.map(q => labOf(under(linear(q), lamp.map(v => v * b)))); }
  /** Each photo in a light of its own (#19, #108): the light in which its squares look most like the six colours, if its centre is this colour. [how far off, the lamp] */
  function ownLight(face, colour) {
    const q = face.squares.map(linear), m = sum(LIN[colour]);
    const lampOf = ([r, b, s]) => { const l = [Math.exp(r), 1, Math.exp(b)], k = Math.exp(s) * sum(under(q[M], l)) / m; return l.map(v => v * k); };
    const cost = x => { const lamp = lampOf(x); return q.reduce((d, v, i) => { const p = labOf(under(v, lamp)); return d + (i === M ? heavy * far(p, NOMINAL[colour]) : Math.min(...CS.map(c => far(p, NOMINAL[c])))); }, 0) / (fields + heavy - 1) + 2 * (Math.abs(x[0]) + Math.abs(x[1])) + 4 * Math.abs(x[2]); };
    let top = TINTS.map(x => [cost(x), x]).sort((a, b) => a[0] - b[0]).slice(0, 4);
    top = top.map(([c, x]) => { for (let h = .08; h > .01; h /= 2) for (let go = true; go;) { go = false; for (let k = 0; k < 3; k++) for (const s of [h, -h]) { const y = x.slice(); y[k] += s; const d = cost(y); if (d < c - 1e-6) { c = d; x = y; go = true; } } } return [c, x]; });
    const [c, x] = top.sort((a, b) => a[0] - b[0])[0]; return [c, lampOf(x)];
  }
  /** The best few ways to say which photo has which centre, each photo in its own light: [{centre, lamps}, ...] */
  function ownLights(faces, few) {
    const all = faces.map(f => Object.fromEntries(CS.map(c => [c, ownLight(f, c)])));
    return ORDERS.map(p => [p.reduce((s, c, i) => s + all[i][c][0], 0), p]).sort((a, b) => a[0] - b[0]).slice(0, few).map(([, centre]) => ({ centre, lamps: centre.map((c, i) => all[i][c][1]) }));
  }
  /** How far each square is from each colour when a lamp may shine on it: [photo][square]{colour: distance}. lamps: the own light of each photo, to be taken away first (none: the photos as they are). */
  function shining(faces, centre, lamps) {
    const all = faces.map((f, i) => f.squares.map(q => (lamps ? under(linear(q), lamps[i]) : linear(q)))), mids = CS.map(c => all[centre.indexOf(c)][M]), white = mids[CS.indexOf('W')], top = Math.max(...white, .05);
    const could = mids.map((m, i) => DARKER.flatMap(a => (CS[i] === 'W' ? [0] : SHINE).map(g => [labOf(m.map((v, k) => Math.min(1, v * Math.exp(a) + g * white[k] / top))), 4 * Math.abs(a) + 10 * g])));
    return all.map((sq, i) => sq.map((v, k) => { const p = labOf(v); return Object.fromEntries(CS.map((c, n) => [c, k === M ? (c === centre[i] ? 0 : 45) : could[n].reduce((s, [q, price]) => Math.min(s, price + Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2])), 45)])); }));
  }
  return { CS, M, NOMINAL, named, centres, inLight, ownLights, shining };
}
