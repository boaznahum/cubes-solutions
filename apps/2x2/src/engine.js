// THE solution: the guide's three steps, and nothing more. The app and the stress test both use this file.
// It gets the cases (page.js), the step the reader is in, and what a reader sees: see(place, face) = the colour there.
// It gets no cube: it can't try a move or look ahead. It says ONE thing to do; after that it is asked again.
//   {do: 'hold', moves}   turn the whole cube
//   {do: 'set', moves}    turn a layer until something is where it must be
//   {do: 'case', rule, moves}   a case of the guide
//   {do: 'done'}          the step is over
//   {do: 'none'}          the guide has no answer
// `mine` is what the reader keeps in mind inside a step: which corners are done, which one comes now, how often the top was turned. It is in the answer, and is given back with the next question.

export const STEPS = ['first', 'next', 'places', 'twist'];

// Places in a circle, in the order in which U and y bring them to the front right (D: the other way round); SIDES[n]: the side of corner n that is in front then
const CORNERS = ['FR', 'BR', 'BL', 'FL'], SIDES = ['F', 'R', 'B', 'L'];
const TOP = CORNERS.map(s => 'U' + s), LOW = CORNERS.map(s => 'D' + s), PLACES = [...TOP, ...LOW];
const turn = (layer, n) => ['', layer, layer + '2', layer + "'"][n % 4];
/** The shorter way to bring what is at number n of the circle to number 0. */
const bring = (layer, n) => { const t = turn(layer, layer === 'D' ? 4 - n : n); return t ? [t] : []; };

// Step 1a, for a corner anywhere: which turn brings each face to the top, and where the four sides are after it
const TILT = { U: ['', 'FRBL'], F: ['x', 'DRUL'], B: ["x'", 'URDL'], D: ['x2', 'BRFL'], R: ["z'", 'FDBU'], L: ['z', 'FUBD'] };
/** Held with this face on top, a corner of this face at the top front left: the faces that are in front and at the left then, and the turn of the whole cube that does it. */
function held(at, up) {
  const [tilt, sides] = TILT[up], n = [0, 1, 2, 3].find(k => at.includes(sides[k]) && at.includes(sides[(k + 3) % 4]));      // in front: side k; at the left: the one before it
  return { front: sides[n], right: sides[(n + 1) % 4], moves: [tilt, turn('y', n)].filter(Boolean) };
}

/** way: only Step 2 has two ways: the beginner's (one corner at the front right, then the other three) and the advanced one (one sequence that swaps two). */
export function next(step, cases, see, mine = null, way = 'beginner') {
  const colours = at => [...at].map(f => see(at, f)), name = at => colours(at).sort().join(''), find = piece => PLACES.find(at => name(at) === piece);
  const rule = (c, at) => cases.find(x => x.case === c && (!at || x.at === at) && (!x.shows || see(x.at, x.shows.split(' ')[1]) === x.shows[0].toUpperCase()));
  const play = (r, more = {}) => (r ? { do: 'case', rule: r, moves: r.moves, ...more } : { do: 'none', ...more });
  const hold = (n, more) => ({ do: 'hold', moves: bring('y', n), ...more });

  // --- Step 1a: "Take any corner with white": the one that begins the longest row of white corners that fit together already (PLAN.md, choice 1).
  // The same length: white on top first, from the front left on as y brings them there; then white in front, right, back, left, at the bottom.
  if (step === 'first') {
    const all = [...'UFRBLD'].flatMap(up => (up === 'D' ? LOW : [TOP[3], ...TOP.slice(0, 3), ...LOW]).filter(at => at.includes(up) && see(at, up) === 'W').map(at => ({ at, up, ...held(at, up) })));
    const beside = c => all.find(o => o.up === c.up && o.at === PLACES.find(p => [c.up, c.front, c.right].every(f => p.includes(f)))), fit = c => { const o = beside(c); return o && see(o.at, c.front) === see(c.at, c.front) ? o : null; };
    for (const c of all) { c.row = 1; for (let o = fit(c); o && c.row < 4; o = fit(o)) c.row++; }
    const best = all.find(c => c.row === Math.max(...all.map(o => o.row))); if (!best) return { do: 'none' };
    const about = { piece: name(best.at), at: best.at, to: 'UFL', row: best.row };
    return best.moves.length ? { do: 'hold', moves: best.moves, ...about } : { do: 'done', ...about, mine: { done: [name('UFL')] } };
  }

  // --- Step 1b: the corner beside the done one, three times
  if (step === 'next') {
    let { done, piece } = mine || { done: [name('UFL')] };
    const front = see('UFL', 'F');
    // "The next one is the other corner with white and that colour"
    if (!piece) piece = PLACES.map(name).find(p => p !== name('UFL') && p.includes('W') && p.includes(front));
    if (!piece) return { do: 'none' };
    // n: "until a done corner is at the top front left and the corner beside it, at the top front right, isn't done": how many turns that is; TOP[n] is the open place
    const at = find(piece), n = TOP.findIndex((p, k) => done.includes(name(TOP[(k + 3) % 4])) && !done.includes(name(p))), about = { piece, at, to: TOP[n], mine: { done, piece } };
    // "white on top and the front stickers matching? Then it is done"; "Then the next one: turn the whole cube, y"
    if (done.includes(name('UFL')) && at === 'UFR' && see(at, 'U') === 'W' && see(at, 'F') === front) {
      const now = { ...about, already: !mine?.piece, mine: { done: [...done, piece] } };
      return now.mine.done.length === 4 ? { do: 'done', ...now } : hold(1, now);
    }
    // "On top, but wrong": to the top front right, and down
    if (at[0] === 'U') return at === 'UFR' ? play(rule('corner-out', 'UFR'), about) : hold(TOP.indexOf(at), { ...about, out: true });
    if (n) return hold(n, { ...about, back: true });
    if (at !== 'DFR') return { do: 'set', moves: bring('D', LOW.indexOf(at)), ...about };
    return play(rule('corner-in', 'DFR'), about);
  }

  // --- Step 2: every top corner to its place; it may still be turned
  if (step === 'places') {
    if (LOW.some(at => see(at, 'D') !== 'W')) return { do: 'hold', over: true, moves: ['x2'] };
    const fits = (up, low) => name(up).replace('Y', '') === name(low).replace('W', '');
    // "Leave out the yellow of the top one and the white of the bottom one. The same two?" Count them; what to do is said by what one sees (Boaz, 2026-12-27)
    const right = TOP.filter((at, k) => fits(at, LOW[k])), turned = mine?.turned || 0, about = { right, turned };
    const on = () => (turned < 3 ? { do: 'set', moves: ['U'], ...about, mine: { turned: turned + 1 } } : { do: 'none', ...about });
    if (right.length === 4) return { do: 'done', ...about };
    if (way !== 'advanced') {                                                                  // one corner first, at the front right (Boaz, 2026-12-27, #197): the least turn of the top that brings one to its place, then the one with the least turn of the cube
      for (const n of right.length ? [] : [1, 3, 2]) for (const k of [0, 1, 3, 2]) if (fits(TOP[(k + n) % 4], LOW[k])) return { do: 'set', moves: bring('U', n), ...about, from: TOP[(k + n) % 4] };
      const one = ['UFR', 'UBR', 'UFL', 'UBL'].find(at => right.includes(at)); if (!one) return { do: 'none', ...about }; if (one !== 'UFR') return hold(TOP.indexOf(one), { ...about, one });
      return play(right.length === 1 ? rule('places', 'UFR') : right.length === 2 ? rule('places-parity', 'UFR') : null, { ...about, one });      // the other three: none, or only one; then count them again
    }
    if (right.length < 2) return on();
    const k = TOP.findIndex((at, n) => right.includes(at) && right.includes(TOP[(n + 1) % 4])), wrong = TOP.filter(at => !right.includes(at));      // two, side by side: number k and the one behind it
    if (k < 0) return play(rule('places-swap'), { ...about, wrong, across: true });      // across: any hold, then count again
    const n = (k + 3) % 4;                                                                     // the two wrong ones in front
    return n ? hold(n, { ...about, wrong }) : play(rule('places-swap'), { ...about, wrong });
  }

  // --- Step 3: turn the corners, only U' between them
  if (step === 'twist') {
    const n = TOP.findIndex((_, k) => see(TOP[(4 - k) % 4], 'U') !== 'Y');                     // how many U' until a wrong one is at the front right
    if (n < 0) {                                                                              // "Then turn U until the sides match"
      const k = TOP.findIndex((at, i) => see(at, SIDES[i]) === see('DFR', 'F'));
      return k < 0 ? { do: 'none' } : k ? { do: 'set', moves: bring('U', k), last: true } : { do: 'done' };
    }
    if (n) return { do: 'set', moves: Array(n).fill("U'"), at: TOP[4 - n], to: 'UFR' };
    return play(rule('twist', 'UFR'), { at: 'UFR', to: 'UFR' });
  }
  throw new Error('no such step: ' + step);
}
