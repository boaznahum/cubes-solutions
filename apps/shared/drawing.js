// A puzzle in a canvas of the page (#140): it is drawn again when the phone emptied it, its outlines come, go and flash, its arrows grow, all at the reader's pace. How it is drawn and how it turns is each app's own: its src/draw.js.
import { part } from './arrow.js';

/** The next picture. A hidden page gets no frames: then after a tenth of a second. */
export const frame = () => new Promise(r => { let done = false; const go = () => { if (!done) { done = true; r(); } }; requestAnimationFrame(go); setTimeout(go, 100); });
/** The colour of the small words on the picture, on a light and on a dark page. */
export const quiet = () => (matchMedia('(prefers-color-scheme: dark)').matches ? '#b9b7ae' : '#6b6a64');
/** Is the point [x, y] in this shape with corners q, one after the other round it? */
export const inside = (q, [x, y]) => { const side = q.map((a, m) => { const b = q[(m + 1) % q.length]; return (b[0] - a[0]) * (y - a[1]) - (b[1] - a[1]) * (x - a[0]) > 0; }); return side.every(v => v === side[0]); };

/** Every picture of the page, the small ones too: drawn again when the phone took the picture away, and when the page comes back from the background: the phone may have emptied every canvas (#100, #196). */
const pictures = new Map(); let listens = false;
const tidy = () => { for (const el of pictures.keys()) if (!el.isConnected) pictures.delete(el); };
function again(lost) {
  if (document.hidden) return; tidy();
  for (const d of [...pictures.values()]) if (lost && d.patience) setTimeout(() => document.hidden || d.again(), d.patience); else d.again();
}
/** d.again(): draws what is in this canvas once more. d.patience: so long after the picture was taken away, in thousandths of a second. */
export function keepDrawn(canvas, d) {
  if (!listens) { listens = true; document.addEventListener('picturelost', () => again(true)); document.addEventListener('visibilitychange', () => again()); addEventListener('pageshow', () => again()); }      // with the first picture: these files are also used without a page
  pictures.set(canvas, d);
}
/** What keepDrawn() has for this canvas. */
export const kept = canvas => pictures.get(canvas);

/** What the Drawing of every app can do. The app's own has show(cube, marks, turning), which keeps the three in this.last, and play().
 *  Each of these gives true at its end, and false when stop() or something newer came between. */
export class Moving {
  /** small: only the puzzle, without what stands beside it (the pictures in the lists). flash: how long one flash of an outline takes. */
  constructor(canvas, small, flash) { this.el = canvas; this.g = canvas.getContext('2d'); this.small = small; this.flashes = flash; keepDrawn(canvas, this); }
  run = 0;
  arrows = [];                                                        // [{pts, both, dash}], drawn while nothing turns
  last = null;
  rate = 1;                                                           // 3: everything that moves goes three times as fast, also what has begun (pace.js)
  again() { if (this.last) this.show(...this.last); }
  next() { return frame(); }                                          // waits for the next picture
  stop() { this.run++; }
  /** How much of ms is over, 0 to 1. */
  clock(ms) { let f = 0, t = performance.now(); return () => { const now = performance.now(); f = Math.min(1, f + (now - t) * this.rate / ms); t = now; return f; }; }

  /** These arrows grow on the puzzle; they stay until this.arrows is emptied. */
  async growing(cube, marks, all, ms) {
    const run = ++this.run, over = this.clock(ms);
    for (let f = 0; f < 1;) {
      f = over(); const e = 1 - (1 - f) ** 3;
      this.arrows = all.map(a => ({ ...a, pts: part(a, Math.max(6, Math.round(a.pts.length * e))) }));
      this.show(cube, marks); await this.next(); if (run !== this.run) return false;
    }
    return true;
  }
  /** From the outlines `old` to the outlines `now`: slowly, what is in both stays. */
  async fade(cube, old, now, ms) {
    const run = ++this.run, over = this.clock(ms), id = m => (m.piece || m.at || m.place || m.ids) + m.colour, not = l => { const has = new Set(l.map(id)); return m => !has.has(id(m)); };
    const go = old.filter(not(now)), stay = old.filter(m => !go.includes(m)), come = now.filter(not(old));
    for (let f = 0; f < 1;) {
      f = over(); this.show(cube, [...stay, ...go.map(m => ({ ...m, alpha: 1 - f })), ...come.map(m => ({ ...m, alpha: f }))]);
      await this.next(); if (run !== this.run) return false;
    }
    return true;
  }
  /** The outlines of this colour flash, softly, until over() says that the sentence is done; then they stand still again. While held() they wait (#202). */
  async flash(cube, marks, colour, over, held) {
    const run = ++this.run; let ms = 0, t = performance.now();
    while (!over()) {
      const now = performance.now(); if (!held()) ms += now - t; t = now;
      this.flashed(cube, marks, colour, .58 + .42 * Math.cos(ms / this.flashes * 2 * Math.PI));
      await this.next(); if (run !== this.run) return false;
    }
    this.show(cube, marks); return true;
  }
  /** One picture of it: the outlines of this colour are seen so much, 0 to 1. */
  flashed(cube, marks, colour, alpha) { this.show(cube, marks.map(m => (m.colour === colour ? { ...m, alpha } : m))); }
  /** Small words on the picture: [[words, their place in space]]. */
  names(list, size) { const { g } = this; g.fillStyle = quiet(); g.font = `${size}px system-ui, sans-serif`; g.textAlign = 'center'; for (const [t, p] of list) g.fillText(t, ...this.at(p)); }
}
