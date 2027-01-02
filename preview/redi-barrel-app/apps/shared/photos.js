// The photos as small pictures on the first page (#209): each has a number and a trash, and every text names photos by their numbers, never "the red ones". A photo keeps its number when another goes, and a new one takes the lowest number that is free.
// The looks (#thumbs) are in each app's page; the 3x3 app still has this in its own files. Tested by test/_numbers.cjs, and by the photo_page.cjs of the 2x2 and Polaris.
import { trash } from './cubes.js';

/** The photos with one more, in the order of their numbers. */
export function added(photos, p) { p.n = 1; while (photos.some(o => o.n === p.n)) p.n++; return [...photos, p].sort((a, b) => a.n - b.n); }

const listed = l => (l.length === 1 ? `${l[0]}` : `${l.slice(0, -1).join(', ')} and ${l[l.length - 1]}`);
/** "photo 3", "photos 2 and 5", "photos 1, 2 and 5"; big: at the start of a sentence. */
export const called = (photos, big = false) => `${big ? 'P' : 'p'}hoto${photos.length > 1 ? 's' : ''} ${listed(photos.map(p => p.n))}`;
/** What called() makes, in a pattern of the app's Hebrew words; and its numbers in Hebrew. */
export const CALLED = '[Pp]hotos? (\\d+(?:(?:, | and )\\d+)*)', calledHe = l => (/and/.test(l) ? `תמונות ${l.replace(' and ', ' ו-')}` : `תמונה ${l}`);

/** Draws them in box, and an empty place for each photo that is still to come. T: a text in the reader's language; net(canvas, photo): the photo with its lines; state(photo): [what it says on it, is it right]; open, away: a tap on the photo, on its trash. */
export function tiles(box, photos, coming, { T, net, state, open, away }) {
  const make = name => document.createElement(name);
  box.replaceChildren(...photos.map(p => {
    const tile = make('div'), foot = make('div'), n = make('b'), b = make('button'), c = make('canvas'), s = make('span'), [text, right] = state(p);
    c.width = 240; c.height = Math.round(240 * p.img.h / p.img.w); net(c, p); s.textContent = T(text); tile.className = right ? '' : 'bad';
    b.setAttribute('aria-label', T(`Photo ${p.n}: ${text}`)); b.append(c, s); b.onclick = () => open(p);
    n.textContent = p.n; foot.append(n, trash(T(`Remove photo ${p.n}`), () => away(p))); tile.append(b, foot); return tile;
  }), ...Array.from({ length: coming }, () => { const e = make('i'); e.setAttribute('aria-hidden', 'true'); return e; }));
}
/** The photos that the text speaks of are brought on the screen, above the text (line), which stays at its bottom. */
export function toNamed(box, line) {
  const red = [...box.querySelectorAll('.bad')].map(e => e.getBoundingClientRect()); if (!red.length) return;
  const top = red[0].top - 8, hidden = red[red.length - 1].bottom + 8 - (innerHeight - line.offsetHeight); scrollBy(0, top < 0 ? top : Math.max(0, Math.min(top, hidden)));
}
