// THE solution of step 1, "the yellow layer": the beginner 3x3 guide's steps 1 and 2 (cross, corners), as the bandaged guide says: yellow where it says white, every letter with a w,
// only y stays as it is. The app and the stress test both use this file. (The same code as the first two steps in apps/beginner-3x3/src/engine.js.)
// It gets the cases (page.js), the part the reader is in, and what a reader sees of the big 3x3, the corners, edge middles and centres:
// see(place, face) = the colour there; see('F', 'F') = a centre. It gets no cube: it can't try a move or look ahead. It says ONE thing to do; after that it is asked again.
//   {do: 'hold', moves}   turn the whole cube
//   {do: 'set', moves}    turn the bottom until the piece is where it must be
//   {do: 'case', rule, moves, before, after}   a case of the guide (before, after: turns of the top, there and back)
//   {do: 'done'}          the part is over
//   {do: 'none'}          the guide has no answer
// `mine` is the piece that the reader has in mind until it is in its place: the answer names it, and it is given back with the next question.

export const STAGES1 = ['cross', 'corners'];

// Places in a circle, in the order in which Uw and y bring them to the front (Dw: the other way round)
const SIDES = ['F', 'R', 'B', 'L'], CORNERS = ['FR', 'BR', 'BL', 'FL'], TOP = 'Y';
/** The shorter way to bring what is at number n of the circle to number 0. */
const bring = (layer, n) => { const k = (layer === 'Dw' ? 4 - n : n) % 4; return k ? [layer + ['', '2', "'"][k - 1]] : []; };
const BACK = { Uw: "Uw'", "Uw'": 'Uw', Uw2: 'Uw2' };

export function next(stage, cases, see, mine = null) {
  const centre = f => see(f, f), name = at => [...at].map(f => see(at, f)).sort().join(''), fits = at => [...at].every(f => see(at, f) === centre(f));
  const PLACES = ['U', 'D'].flatMap(l => [...SIDES, ...CORNERS].map(s => l + s)).concat(CORNERS), find = piece => PLACES.find(at => at.length === piece.length && name(at) === piece);
  // the page of the 3x3 says "white R": the colour of the top face is on the right
  const rule = (c, ok) => cases.find(x => x.case === c && ok(x)), shows = at => x => x.at === at && see(at, x.shows.split(' ')[1]) === TOP;
  const play = (r, more = {}) => (r ? { do: 'case', rule: r, moves: r.moves, before: [], after: [], ...more } : { do: 'none', ...more });
  const home = piece => [...SIDES, ...CORNERS].map(s => 'U' + s).find(at => at.length === piece.length && [...at].map(centre).sort().join('') === piece);
  const hold = (n, more) => ({ do: 'hold', moves: bring('y', n), ...more });
  if (centre('U') !== TOP) return { do: 'none' };

  // --- 3x3 step 1: "Do the four white edges one at a time": blue, red, green, orange
  if (stage === 'cross') {
    const other = [...'BRGO'].find(c => !fits(home([c, TOP].sort().join(''))));
    if (!other) return { do: 'done' };
    const piece = [other, TOP].sort().join(''), at = find(piece), about = { piece, at, to: home(piece) };
    if (!at) return { do: 'none', ...about };
    // "turn the whole cube until the centre of its other colour is in front"
    if (centre('F') !== other) return hold(SIDES.findIndex(f => centre(f) === other), about);
    // "On top, but wrong ... Take it down first: turn U until the edge is on the right, do R', and turn the top back"
    if (at[0] === 'U') { const before = bring('Uw', (SIDES.indexOf(at[1]) + 3) % 4); return play(rule('cross-out', x => x.at === 'UR'), { ...about, before, after: before.map(m => BACK[m]) }); }
    // "On the bottom. Turn D until the edge is right under its place"
    if (at[0] === 'D' && at !== 'DF') return { do: 'set', moves: bring('Dw', SIDES.indexOf(at[1])), ...about };
    // "Find the edge, and look where its white side faces"
    return play(rule('cross-in', shows(at)), about);
  }

  // --- 3x3 step 2: the corners one at a time: the place at the front right first, then y to the next one
  // A corner on top that is wrong: "Always from the same place": it comes to the front right first (page.js, simple: without the moves for the other three places),
  // before its place does (out: the place comes later), and it stays the one in mind until it is home.
  if (stage === 'corners') {
    const n = CORNERS.findIndex(s => !fits('U' + s));
    if (n < 0) return { do: 'done' };
    const kept = mine && mine.length === 3 && home(mine), to = kept && !fits(kept) ? kept : 'U' + CORNERS[n], piece = [...to].map(centre).sort().join(''), at = find(piece), about = { piece, at, to };
    if (!at) return { do: 'none', ...about };
    const out = at[0] === 'U' && at !== to && !rule('corner-out', x => x.at === at && at !== 'UFR'), first = CORNERS.indexOf((out ? at : to).slice(1));
    if (out) about.out = true;
    if (first) return hold(first, about);
    if (at[0] === 'U') return play(rule('corner-out', x => [...x.at].sort().join() === [...at].sort().join()), about);
    if (at !== 'DFR') return { do: 'set', moves: bring('Dw', CORNERS.indexOf(at.slice(1))), ...about };
    return play(rule('corner-in', shows('DFR')), about);
  }
  throw new Error('no such part: ' + stage);
}
