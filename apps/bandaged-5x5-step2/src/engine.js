// THE solution: step 2's recipe from the guide, and nothing more. The app and the stress test both use this file.
// It gets the page's rules (page.js) and what a reader sees: where the 8 long tiles lie in each hold. It gets no cube: it can't try
// a move, search, or know what a move does. If nothing fits, it says so.
//
// The recipe: 1. colour, 2. side in front (y), 3. Dw, 4. every source in front: its cases from the top, the first that fits.

export const COLOURS = ['green', 'blue', 'grey'];

/** One picture against the cube: what the reader checks, in the page's order. */
export function check(picture, seen) {
  const has = s => seen.includes(s), out = { cyan: null, purple: null, red: [] };
  if (picture.free) out.cyan = !has(picture.free);
  if (picture.alsofree) out.purple = !has(picture.alsofree);
  if (picture.occupied) out.purple = has(picture.occupied);
  out.red = picture.red.filter(has);
  out.fits = has(picture.tile) && out.cyan !== false && out.purple !== false && !out.red.length;
  return out;
}

/** One stop of the search: one colour, one hold. Which sources are in front, and what was found for each case, up to the first fit. */
export function stop(cases, colour, seen) {
  const mine = cases.filter(c => c.colour === colour).flatMap(c => c.pictures.map((p, i) => ({ number: c.number, mirror: i === 1, picture: p })));
  const sources = [...new Set(mine.map(m => m.picture.tile))].filter(t => seen.includes(t)), tried = [];
  for (const source of sources) for (const m of mine) {
    if (m.picture.tile !== source) continue;
    const found = check(m.picture, seen);
    tried.push({ source, ...m, found });
    if (found.fits) return { sources, tried, fit: tried[tried.length - 1] };
  }
  return { sources, tried, fit: null };
}

/** The whole search from the hold the cube has now. view(side, dw) = where the long tiles lie after `side` times y and `dw` times Dw.
 *  Returns every stop, in order; the last one has the fit, or fit is null: the page has no case. */
export function search(cases, view) {
  const stops = [];
  for (const colour of COLOURS) for (let side = 0; side < 4; side++) for (let dw = 0; dw < 4; dw++) {
    const s = { colour, side, dw, ...stop(cases, colour, view(side, dw)) };
    stops.push(s);
    if (s.fit) return { stops, fit: s };
  }
  return { stops, fit: null };
}
