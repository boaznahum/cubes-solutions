// THE solution: the guide's three steps, and nothing more. The app and the stress test both use this file.
// It gets the cases (page.js), the step the reader is in, and what a reader sees: see(place, face) = the colour there.
// It gets no cube: it can't try a move or look ahead. It says ONE thing to do; after that it is asked again.
//   {do: 'hold', moves}   turn the whole cube
//   {do: 'set', moves}    turn a layer until something is where it must be
//   {do: 'case', rule, moves}   a case of the guide
//   {do: 'done'}          the step is over
//   {do: 'none'}          the guide has no answer

/** Step 1; Step 2a and 2b; Step 3. */
export const STEPS = ['white', 'first', 'last', 'middle'];

// Places in a circle, in the order in which U and y bring them to the front right (D and E: the other way round); SIDES[n]: the side of place n that is in front then, SIDES[n + 1] the one on the right
const ROUND = ['FR', 'BR', 'BL', 'FL'], SIDES = ['F', 'R', 'B', 'L'], ALL = [0, 1, 2, 3];
export const TOP = ROUND.map(s => 'U' + s), LOW = ROUND.map(s => 'D' + s), MID = ROUND;
/** So many quarter turns of a layer, the shorter way round. */
const turns = (layer, n) => { const t = ['', layer, layer + '2', layer + "'"][((n % 4) + 4) % 4]; return t ? [t] : []; };
/** Two of four places beside each other: the number of the first one in the circle; null: they are across from each other. */
const beside = l => ALL.find(k => l.includes(k) && l.includes((k + 1) % 4)) ?? null;

/** way: 'advanced' has the two shorter sequences of the guide's last part: no pair (Step 2) and one piece that fits (Step 3). */
export function next(step, cases, see, way = 'beginner') {
  const play = (name, more = {}) => { const rule = cases.find(c => c.case === name); return rule ? { do: 'case', rule, moves: rule.moves, ...more } : { do: 'none', ...more }; };
  const hold = (n, more) => ({ do: 'hold', moves: turns('y', n), ...more }), set = (layer, n, more) => ({ do: 'set', moves: turns(layer, n), ...more });

  // --- Step 1: "Count the whites on top and go to that case. After it, count again."
  if (step === 'white') {
    const tops = ALL.filter(k => see(TOP[k], 'U') === 'W'), lows = ALL.filter(k => see(LOW[k], 'D') === 'W'), about = { tops, lows };
    if (tops.length === 4) return { do: 'done', ...about };
    if (tops.length < 2) return play('1 over', { ...about, kind: 'over' });
    if (tops.length === 3) {                                         // "until the yellow one on top is at the front right", "until the white at the bottom is at the front left"
      const k = ALL.find(n => !tops.includes(n)), now = { ...about, kind: 'three' }; if (k) return hold(k, now);
      return lows[0] !== 3 ? set('D', 3 - lows[0], now) : play('1 three', now);
    }
    const a = beside(tops), b = beside(lows), kind = `${a === null ? 'across' : 'side'}/${b === null ? 'across' : 'side'}`, now = { ...about, kind };
    if (a !== null && a !== 2) return hold(a - 2, now);              // side by side: on the left
    if (b) return set('D', -b, now);                                 // side by side at the bottom: on the right
    if (kind === 'across/across' && tops[0] !== lows[0]) return set('D', 1, now);      // "until each white is right below a white"
    return play('1 ' + kind, now);
  }

  // --- Step 2: the pairs of the layer on top: 2a the white one, 2b the yellow one
  if (step === 'first' || step === 'last') {
    const up = step === 'first' ? 'W' : 'Y'; if (TOP.some(at => see(at, 'U') !== up)) return TOP.every(at => see(at, 'U') !== up) ? { do: 'hold', over: true, moves: ['z2'] } : { do: 'none' };
    const pairs = ALL.filter(k => see(TOP[(k + 3) % 4], SIDES[k]) === see(TOP[k], SIDES[k])).map(k => SIDES[k]), about = { pairs };      // side number k: between the places k - 1 and k
    if (pairs.length === 4) return { do: 'done', ...about };
    if (pairs.length > 1) return { do: 'none', ...about };
    if (!pairs.length) return play(way === 'advanced' ? 'adv across' : '2 no pair', about);
    return pairs[0] === 'L' ? play('2 one pair', about) : hold(SIDES.indexOf(pairs[0]) - 3, about);
  }

  // --- Step 3: the middle layer
  if (step === 'middle') {
    // 3a: "Turn U until the side colours on top are those at the bottom"
    const over = n => ALL.every(k => see(TOP[(k + n) % 4], SIDES[(k + n) % 4]) === see(LOW[k], SIDES[k])), n = [0, 1, 3, 2].find(over); if (n === undefined) return { do: 'none' };
    if (n) return set('U', n, { match: true });
    // 3b: "A piece fits when both its colours are those of the corners above and below it." The pieces that fit when the middle layer is m quarter turns further
    const fitting = m => ALL.filter(k => { const j = (k - m + 4) % 4; return [0, 1].every(s => see(MID[j], SIDES[(j + s) % 4]) === see(LOW[k], SIDES[(k + s) % 4])); });
    const fits = fitting(0), about = { fits };
    if (!fits.length) { const m = [1, 3, 2].find(k => fitting(k).length); return m ? set('E', m, { ...about, find: true }) : play('3 none', about); }
    // 3c: count them
    if (fits.length === 4) return { do: 'done', ...about };
    if (fits.length === 1) return fits[0] !== 2 ? hold(fits[0] - 2, about) : play(way === 'advanced' ? 'adv circle' : '3 one', about);
    if (fits.length === 3) return { do: 'none', ...about };
    const a = beside(fits); if (a !== null) return a !== 2 ? hold(a - 2, about) : play('3 two side', about);
    return fits[0] ? hold(1, { ...about, across: true }) : play('3 two across', { ...about, across: true });
  }
  throw new Error('no such step: ' + step);
}
