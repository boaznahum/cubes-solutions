// Word for word apps/beginner-3x3/src/engine.js: step 3 of the 4x4 guide is the 3x3 guide. Never change it here: test/like3.mjs compares the two.
// THE solution: the guide's six steps, and nothing more. The app and the stress test both use this file.
// It gets the cases (page.js), the step the reader is in, and what a reader sees: see(place, face) = the colour there; see('F', 'F') = a centre.
// It gets no cube: it can't try a move or look ahead. It says ONE thing to do; after that it is asked again.
//   {do: 'hold', moves}   turn the whole cube
//   {do: 'set', moves}    turn a layer until something is where it must be
//   {do: 'case', rule, moves, before, after}   a case of the guide (before, after: turns of the top, there and back)
//   {do: 'done'}          the step is over
//   {do: 'none'}          the guide has no answer
// `mine` is the piece that the reader has in mind until it is in its place: the answer names it, and it is given back with the next question.

export const STEPS = ['cross', 'corners', 'middle', 'up', 'sides', 'places', 'twist'];

// Places in a circle, in the order in which U and y bring them to the front (D and E: the other way round)
const SIDES = ['F', 'R', 'B', 'L'], CORNERS = ['FR', 'BR', 'BL', 'FL'];
const turn = (layer, n) => ['', layer, layer + '2', layer + "'"][n % 4];
/** The shorter way to bring what is at number n of the circle to number 0. */
const bring = (layer, n) => { const t = turn(layer, 'DE'.includes(layer) ? 4 - n : n); return t ? [t] : []; };

export function next(step, cases, see, mine = null) {
  const centre = f => see(f, f), colours = at => [...at].map(f => see(at, f)), name = at => colours(at).sort().join('');
  const belongs = at => name(at) === [...at].map(centre).sort().join(''), fits = at => [...at].every(f => see(at, f) === centre(f));
  const PLACES = ['U', 'D'].flatMap(l => [...SIDES, ...CORNERS].map(s => l + s)).concat(CORNERS), find = piece => PLACES.find(at => at.length === piece.length && name(at) === piece);
  const rule = (c, ok) => cases.find(x => x.case === c && ok(x)), shows = at => x => { const [colour, face] = x.shows.split(' '); return x.at === at && see(at, face) === colour[0].toUpperCase(); };
  const play = (r, more = {}) => (r ? { do: 'case', rule: r, moves: r.moves, before: [], after: [], ...more } : { do: 'none', ...more });
  const home = piece => [...SIDES.map(s => 'U' + s), ...CORNERS.map(s => 'U' + s), ...CORNERS].find(at => at.length === piece.length && [...at].map(centre).sort().join('') === piece);
  const hold = (n, more) => ({ do: 'hold', moves: bring('y', n), ...more });

  // --- Step 1: "Do the four white edges one at a time": blue, red, green, orange
  if (step === 'cross') {
    if (centre('U') !== 'W') return { do: 'none' };
    const other = [...'BRGO'].find(c => !fits(home([c, 'W'].sort().join(''))));
    if (!other) return { do: 'done' };
    const piece = [other, 'W'].sort().join(''), at = find(piece), about = { piece, at, to: home(piece) };
    // "turn the whole cube until the centre of its other colour is in front"
    if (centre('F') !== other) return hold(SIDES.findIndex(f => centre(f) === other), about);
    // "On top, but wrong ... Take it down first: turn U until the edge is on the right, do R', and turn the top back"
    if (at[0] === 'U') {
      const before = bring('U', (SIDES.indexOf(at[1]) + 3) % 4), after = before.map(m => ({ U: "U'", "U'": 'U', U2: 'U2' })[m]);
      return play(rule('cross-out', x => x.at === 'UR'), { ...about, before, after });
    }
    // "Find the edge, and look where its white side faces"
    if (at[0] !== 'D') return play(rule('cross-in', shows(at)), about);
    if (at !== 'DF') return { do: 'set', moves: bring('D', SIDES.indexOf(at[1])), ...about };
    return play(rule('cross-in', shows('DF')), about);
  }

  // --- Step 2: the corners one at a time: the place at the front right first, then y to the next one
  // A corner on top that is wrong: the guide has moves for all four places. With those of the front right only (simple.js) the corner itself comes there first,
  // before its place does (out: the place comes later), and it stays the one in mind until it is home.
  if (step === 'corners') {
    const n = CORNERS.findIndex(s => !fits('U' + s));
    if (n < 0) return { do: 'done' };
    const kept = mine && mine.length === 3 && home(mine), to = kept && !fits(kept) ? kept : 'U' + CORNERS[n], piece = [...to].map(centre).sort().join(''), at = find(piece), about = { piece, at, to };
    const out = at[0] === 'U' && at !== to && !rule('corner-out', x => x.at !== 'UFR'), first = CORNERS.indexOf((out ? at : to).slice(1));
    if (out) about.out = true;
    if (first) return hold(first, about);
    if (at[0] === 'U') return play(rule('corner-out', x => x.at === at), about);
    if (at !== 'DFR') return { do: 'set', moves: bring('D', CORNERS.indexOf(at.slice(1))), ...about };
    return play(rule('corner-in', shows('DFR')), about);
  }

  // --- Step 3: the middle layer, yellow on top
  if (step === 'middle') {
    if (centre('U') !== 'Y') return { do: 'hold', over: true, moves: ['x2'] };
    const wrong = CORNERS.findIndex(s => !fits(s));
    if (wrong < 0) return { do: 'done' };
    // "Find such an edge in the top layer": look at the front, right, back, left; the first with no yellow, and it stays that one
    const top = SIDES.map(s => 'U' + s).filter(at => !colours(at).includes('Y')), at = top.find(t => name(t) === mine) || top[0];
    if (!at) {                                                     // "a middle edge is stuck"
      const about = { stuck: true, piece: name(CORNERS[wrong]), at: CORNERS[wrong], to: null };
      return wrong ? hold(wrong, about) : play(rule('middle-out', () => true), about);
    }
    const piece = name(at), side = see(at, at[1]), about = { piece, at, to: home(piece), side };
    if (centre('F') !== side) return hold(SIDES.findIndex(f => centre(f) === side), about);
    if (at !== 'UF') return { do: 'set', moves: bring('U', SIDES.indexOf(at[1])), ...about };
    return play(rule('middle-in', x => see('UF', 'U') === centre(x.to.replace('F', ''))), about);
  }

  // --- Step 4a: yellow up on the edges. How many show yellow on top: a dot, a line, an L, the cross
  if (step === 'up') {
    const up = SIDES.map((s, n) => (see('U' + s, 'U') === 'Y' ? n : -1)).filter(n => n >= 0), is = (x, k) => { const t = x.top.split(' ').filter(Boolean); return t.length === up.length && up.every(n => t.includes('U' + SIDES[(n + 4 - k) % 4])); };
    if (up.length === 4) return { do: 'done' };
    const shape = up.length === 0 ? 'dot' : up.length === 2 ? ((up[1] - up[0]) % 2 ? 'L' : 'line') : null, about = { shape, up: up.map(n => 'U' + SIDES[n]) };
    if (!shape) return { do: 'none', ...about };
    const now = rule('cross-up', x => is(x, 0));
    if (now) return now.moves.length === 1 ? { do: 'set', moves: now.moves, ...about } : play(now, about);
    for (const k of [1, 3, 2]) if (rule('cross-up', x => x.moves.length > 1 && is(x, k))) return { do: 'set', moves: bring('U', k), ...about };      // "turn U to get there"
    return { do: 'none', ...about };
  }

  // --- Step 4b: "Turn U until the right edge's side colour matches the right centre. Then look at the back edge"
  if (step === 'sides') {
    const of = s => find([centre(s), 'Y'].sort().join(''));
    if (!fits('UR')) return { do: 'set', moves: bring('U', (SIDES.indexOf(of('R')[1]) + 3) % 4), at: of('R'), to: 'UR' };
    if (!fits('UB')) return play(rule('sides', x => x.at === of('B')), { at: of('B'), to: 'UB' });
    if (!fits('UL')) return play(rule('swap', x => x.at === of('L')), { at: of('L'), to: 'UL', last: true });
    return { do: 'done' };
  }

  // --- Step 5: every top corner to its place; it may still be turned
  if (step === 'places') {
    const top = CORNERS.map(s => 'U' + s), right = top.filter(belongs), about = { right };
    if (right.length === 4) return { do: 'done' };
    if (!right.length) return play(rule('places-none', () => true), about);
    if (right[0] !== 'UFR') return hold(top.indexOf(right[0]), about);
    return play(rule('places', x => x.at === 'UFR'), about);       // once; then look again, and once more if needed
  }

  // --- Step 6: turn the corners, only U' between them
  if (step === 'twist') {
    const n = CORNERS.findIndex((_, k) => see('U' + CORNERS[(4 - k) % 4], 'U') !== 'Y');      // how many U' until a wrong one is at the front right
    if (n < 0) {                                                                      // "Then turn U until the sides match"
      const k = SIDES.findIndex(s => see('U' + s, s) === centre('F'));
      return k ? { do: 'set', moves: bring('U', k), last: true } : { do: 'done' };
    }
    if (n) return { do: 'set', moves: Array(n).fill("U'"), at: 'U' + CORNERS[(4 - n) % 4], to: 'UFR' };
    return play(rule('twist', shows('UFR')), { at: 'UFR', to: 'UFR' });
  }
  throw new Error('no such step: ' + step);
}
