// THE solution of step 5, "finish the 3x3": the beginner 3x3 guide's steps 3 to 6, as the bandaged guide says: white where it says yellow, every letter with a w,
// only y stays as it is. The app and the stress test both use this file. (The same code as in apps/beginner-3x3/src/engine.js, from its middle layer on.)
// It gets the cases (page.js), the part the reader is in, and what a reader sees of the big 3x3, the corners, edge middles and centres:
// see(place, face) = the colour there; see('F', 'F') = a centre. It gets no cube: it can't try a move or look ahead. It says ONE thing to do; after that it is asked again.
//   {do: 'hold', moves}   turn the whole cube
//   {do: 'set', moves}    turn a layer until something is where it must be
//   {do: 'case', rule, moves}   a case of the guide
//   {do: 'done'}          the part is over
//   {do: 'none'}          the guide has no answer
// `mine` is the piece that the reader has in mind until it is in its place: the answer names it, and it is given back with the next question.

export const STAGES = ['middle', 'up', 'sides', 'places', 'twist'];

// Places in a circle, in the order in which Uw and y bring them to the front
const SIDES = ['F', 'R', 'B', 'L'], CORNERS = ['FR', 'BR', 'BL', 'FL'], TOP = 'W';
/** The shorter way to bring what is at number n of the circle to number 0. */
const bring = (layer, n) => (n % 4 ? [layer + ['', '2', "'"][n % 4 - 1]] : []);

export function next(stage, cases, see, mine = null) {
  const centre = f => see(f, f), colours = at => [...at].map(f => see(at, f)), name = at => colours(at).sort().join('');
  const belongs = at => name(at) === [...at].map(centre).sort().join(''), fits = at => [...at].every(f => see(at, f) === centre(f));
  const PLACES = [...[...SIDES, ...CORNERS].map(s => 'U' + s), ...CORNERS], find = piece => PLACES.find(at => at.length === piece.length && name(at) === piece);
  // the page of the 3x3 says "yellow R": the colour of the top face is on the right
  const rule = (c, ok) => cases.find(x => x.case === c && ok(x)), shows = at => x => x.at === at && see(at, x.shows.split(' ')[1]) === TOP;
  const play = (r, more = {}) => (r ? { do: 'case', rule: r, moves: r.moves, ...more } : { do: 'none', ...more });
  const home = piece => CORNERS.find(at => [...at].map(centre).sort().join('') === piece);
  const hold = (n, more) => ({ do: 'hold', moves: bring('y', n), ...more });

  // "Turn the cube over like a steering wheel: yellow at the bottom, white on top"
  if (centre('U') !== TOP) return { do: 'hold', over: true, moves: ['z2'] };

  // --- 3x3 step 3: the middle layer, white on top
  if (stage === 'middle') {
    const wrong = CORNERS.findIndex(s => !fits(s));
    if (wrong < 0) return { do: 'done' };
    // "Find such an edge in the top layer": look at the front, right, back, left; the first with no white, and it stays that one
    const top = SIDES.map(s => 'U' + s).filter(at => !colours(at).includes(TOP)), at = top.find(t => name(t) === mine) || top[0];
    if (!at) {                                                     // "a middle edge is stuck"
      const about = { stuck: true, piece: name(CORNERS[wrong]), at: CORNERS[wrong], to: null };
      return wrong ? hold(wrong, about) : play(rule('middle-out', () => true), about);
    }
    const piece = name(at), side = see(at, at[1]), about = { piece, at, to: home(piece), side };
    if (centre('F') !== side) return hold(SIDES.findIndex(f => centre(f) === side), about);
    if (at !== 'UF') return { do: 'set', moves: bring('Uw', SIDES.indexOf(at[1])), ...about };
    return play(rule('middle-in', x => see('UF', 'U') === centre(x.to.replace('F', ''))), about);
  }

  // --- 3x3 step 4a: white up on the edges. How many show white on top: a dot, a line, an L, the cross
  if (stage === 'up') {
    const up = SIDES.map((s, n) => (see('U' + s, 'U') === TOP ? n : -1)).filter(n => n >= 0), is = (x, k) => { const t = x.top.split(' ').filter(Boolean); return t.length === up.length && up.every(n => t.includes('U' + SIDES[(n + 4 - k) % 4])); };
    if (up.length === 4) return { do: 'done' };
    const shape = up.length === 0 ? 'dot' : up.length === 2 ? ((up[1] - up[0]) % 2 ? 'L' : 'line') : null, about = { shape, up: up.map(n => 'U' + SIDES[n]) };
    if (!shape) return { do: 'none', ...about };
    const now = rule('cross-up', x => is(x, 0));
    if (now) return now.moves.length === 1 ? { do: 'set', moves: now.moves, ...about } : play(now, about);
    for (const k of [1, 3, 2]) if (rule('cross-up', x => x.moves.length > 1 && is(x, k))) return { do: 'set', moves: bring('Uw', k), ...about };      // "turn U to get there"
    return { do: 'none', ...about };
  }

  // --- 3x3 step 4b: "Turn U until the right edge's side colour matches the right centre. Then look at the back edge"
  if (stage === 'sides') {
    const of = s => find([centre(s), TOP].sort().join(''));
    if (!fits('UR')) return { do: 'set', moves: bring('Uw', (SIDES.indexOf(of('R')[1]) + 3) % 4), at: of('R'), to: 'UR' };
    if (!fits('UB')) return play(rule('sides', x => x.at === of('B')), { at: of('B'), to: 'UB' });
    if (!fits('UL')) return play(rule('swap', x => x.at === of('L')), { at: of('L'), to: 'UL', last: true });
    return { do: 'done' };
  }

  // --- 3x3 step 5: every top corner to its place; it may still be turned
  if (stage === 'places') {
    const top = CORNERS.map(s => 'U' + s), right = top.filter(belongs), about = { right };
    if (right.length === 4) return { do: 'done' };
    if (!right.length) return play(rule('places-none', () => true), about);
    if (right[0] !== 'UFR') return hold(top.indexOf(right[0]), about);
    return play(rule('places', x => x.at === 'UFR'), about);       // once; then look again, and once more if needed
  }

  // --- 3x3 step 6: turn the corners, only Uw' between them
  if (stage === 'twist') {
    const n = CORNERS.findIndex((_, k) => see('U' + CORNERS[(4 - k) % 4], 'U') !== TOP);      // how many Uw' until a wrong one is at the front right
    if (n < 0) {                                                                      // "Then turn U until the sides match"
      const k = SIDES.findIndex(s => see('U' + s, s) === centre('F'));
      return k ? { do: 'set', moves: bring('Uw', k), last: true } : { do: 'done' };
    }
    if (n) return { do: 'set', moves: Array(n).fill("Uw'"), at: 'U' + CORNERS[(4 - n) % 4], to: 'UFR' };
    return play(rule('twist', shows('UFR')), { at: 'UFR', to: 'UFR' });
  }
  throw new Error('no such part: ' + stage);
}
