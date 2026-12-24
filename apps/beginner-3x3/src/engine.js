// THE solution: the guide's six steps, and nothing more. The app and the stress test both use this file.
// It gets the cases (page.js), the step the reader is in, and what a reader sees: see(place, face) = the colour there; see('F', 'F') = a centre.
// It gets no cube: it can't try a move or look ahead. It says ONE thing to do; after that it is asked again.
//   {do: 'hold', moves}   turn the whole cube
//   {do: 'set', moves}    turn a layer until something is where it must be
//   {do: 'case', rule, moves, before, after}   a case of the guide (before, after: the middle layer, there and back)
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

  // --- Step 1: "Do the four white edges one at a time (white-blue, white-red, white-green, white-orange)"
  if (step === 'cross') {
    if (centre('U') !== 'W') return { do: 'none' };
    const other = [...'BRGO'].find(c => !fits(home([c, 'W'].sort().join(''))));
    if (!other) return { do: 'done' };
    const piece = [other, 'W'].sort().join(''), at = find(piece), about = { piece, at, to: home(piece) };
    // "turn the cube (y) so the centre of its other colour is in front"
    if (centre('F') !== other) return hold(SIDES.findIndex(f => centre(f) === other), about);
    if (at[0] === 'U') return play(rule('cross-drop', x => x.at === at), about);
    // "turn the middle layer until the edge is on the front face ... Turn the middle layer back"
    if (at.length === 2 && at[0] !== 'D') {
      const before = at === 'BR' ? ["E'"] : at === 'BL' ? ['E'] : [], front = at.replace('B', 'F');
      return play(rule('cross-down', x => x.at === front), { ...about, before, after: before.map(m => (m === 'E' ? "E'" : 'E')) });
    }
    if (at !== 'DF') return { do: 'set', moves: bring('D', SIDES.indexOf(at[1])), ...about };
    return play(rule('cross-in', shows('DF')), about);
  }

  // --- Step 2: the corners one at a time: the place at the front right first, then y to the next one
  if (step === 'corners') {
    const n = CORNERS.findIndex(s => !fits('U' + s));
    if (n < 0) return { do: 'done' };
    const to = 'U' + CORNERS[n], piece = [...to].map(centre).sort().join(''), at = find(piece), about = { piece, at, to };
    if (n) return hold(n, about);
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
    const goes = top.find(at => [...at].map(centre).sort().join('') === name('UFL'));       // where the front left corner belongs tells which way
    return play(rule('places', x => !x.to || (x.at === 'UFL' && x.to === goes)), { ...about, at: 'UFL', to: goes });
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
