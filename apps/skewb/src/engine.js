// THE solution: the guide's four steps, and nothing more. The app and the stress test both use this file.
// It gets the cases (page.js), the step the reader is in, and what a reader sees: see(place, face) = the colour there; see('F', 'F') = a centre.
// It gets no Skewb: it can't try a move or look ahead. It says ONE thing to do; after that it is asked again.
//   {do: 'hold', moves}         turn the whole Skewb
//   {do: 'case', rule, moves}   a case of the guide
//   {do: 'done'}                the step is over
//   {do: 'none'}                the guide has no answer
// `mine` is what the reader has in mind: in step 4 the case that they are in ("none match" or "one matches"), because both lay the Skewb on its side. It is given back with the next question.
export const STEPS = ['white', 'yellow', 'top', 'sides'];

// The bottom corners in the order in which "turn left" moves them, and the corners above them
const LOW = ['DRF', 'DLF', 'DLB', 'DRB'], HIGH = ['URF', 'ULF', 'ULB', 'URB'], SIDES = ['F', 'L', 'B', 'R'];
/** The turn of the whole Skewb after n quarter turns to the left. */
const round = n => [[], ['y'], ['y2'], ["y'"]][(n + 8) % 4];
/** The shorter turn first: none, one quarter, half round. */
const NEAR = [0, 1, 3, 2];

export function next(step, cases, see, mine = null) {
  const centre = f => see(f, f), colours = at => [...at].map(f => see(at, f)), has = (at, c) => colours(at).includes(c), face = (at, c) => [...at].find(f => see(at, f) === c);
  const rule = (c, ok = () => true) => cases.find(x => x.case === c && ok(x)), play = (r, more = {}) => (r ? { do: 'case', rule: r, moves: r.moves, ...more } : { do: 'none', ...more });
  const hold = (n, more) => ({ do: 'hold', moves: round(n), ...more }), fits = f => { const at = 'UD'.includes(f) ? `${f}RF` : `D${'LR'.includes(f) ? f : 'R'}${'FB'.includes(f) ? f : 'F'}`; return centre(f) === see(at, f); };

  // --- Step 1: "Hold: white centre at the bottom for all of Step 1"
  if (step === 'white') {
    if (centre('D') !== 'W') return { do: 'none' };
    // the corners that are done: white down, and next to each other with the same side colour. The longest row of them; of two, the one that is held right
    const down = at => see(at, 'D') === 'W', pair = (a, b) => { const f = [...a].find(x => x !== 'D' && b.includes(x)); return down(a) && down(b) && see(a, f) === see(b, f); };
    const rows = [1, 0, 2, 3].map(end => { let n = down(LOW[end]) ? 1 : 0; while (n && n < 4 && pair(LOW[(end + n - 1) % 4], LOW[(end + n) % 4])) n++; return { end, n }; }), best = rows.reduce((a, b) => (b.n > a.n ? b : a)), done = best.n;
    if (done === 4) return { do: 'done' };
    if (!done) {
      // "Take any white corner. If it is at the bottom, turn the puzzle so it is at the bottom front right. If it is on top, turn the puzzle so it is on top at the front left."
      const low = NEAR.find(n => has(LOW[(4 - n) % 4], 'W')), high = NEAR.find(n => has(HIGH[(5 - n) % 4], 'W')), at = low !== undefined ? LOW[(4 - low) % 4] : HIGH[(5 - high) % 4], n = low ?? high;
      return slot(at, colours(at).sort().join(''), n, { done, first: true });
    }
    // "Turn left. The corner you just did goes to the bottom front left": the last one of the row must be there
    const about = { done };
    if (best.end !== 1) return hold(1 - best.end, { ...about, turned: true });
    // "Find the corner that goes here. It has white and the front colour of the corner at the bottom front left."
    const side = see('DLF', 'F'), at = [...LOW, ...HIGH].find(x => x !== 'DLF' && has(x, 'W') && has(x, side));
    return at ? slot(at, colours(at).sort().join(''), 0, about) : { do: 'none', ...about };
  }
  /** One white corner on its way to the bottom front right. */
  function slot(at, piece, turns, about) {
    about = { ...about, piece, at, to: 'DRF' };
    if (turns) return hold(turns, about);
    // "Look where its white faces". (White down: it would be in the row already, or its side colours don't match: then no case.)
    if (at === 'DRF') return play(rule('twist', x => x.shows === 'white ' + face(at, 'W')), about);
    return play(rule('bring', x => x.at === at) || (about.done === 1 || about.first ? rule('back', x => x.at === at) : null), about);
  }

  // --- Step 2: how many of the four top corners show yellow on top?
  if (step === 'yellow') {
    const up = HIGH.filter(at => see(at, 'U') === 'Y'), about = { up }, after = n => at => HIGH[(HIGH.indexOf(at) + 4 - n) % 4], faceAfter = (n, f) => SIDES[(SIDES.indexOf(f) + 4 - n) % 4];
    if (up.length === 4) return { do: 'done' };
    if (up.length !== 0 && up.length !== 2) return { do: 'none', ...about };
    // yellow of the corner that is at `at` after n turns to the left faces f then
    const shows = (n, at, f) => see(after(n)(at), faceAfter(n, f)) === 'Y';
    if (!up.length) {                                    // "Turn the puzzle so that side is on the right"
      const n = NEAR.find(n => shows(n, 'URF', 'R') && shows(n, 'URB', 'R')); if (n === undefined) return { do: 'none', ...about };
      const pair = ['URF', 'URB'].map(after(n)); return n ? hold(n, { ...about, pair }) : play(rule('none-up'), { ...about, pair });
    }
    const n = NEAR.find(n => shows(n, 'URF', 'F')); if (n === undefined) return { do: 'none', ...about };      // "at the top front right with its yellow facing the front"
    const pair = [after(n)('URF')]; return n ? hold(n, { ...about, pair }) : play(rule('two-up'), { ...about, pair });
  }

  // --- Step 3: "Yellow centre on top: done." Else: "turn the puzzle so the yellow centre is at the back"
  if (step === 'top') {
    if (centre('U') === 'Y') return { do: 'done' };
    const at = SIDES.find(f => centre(f) === 'Y'), about = { at, to: 'U' };
    if (!at) return { do: 'none' };
    return at === 'B' ? play(rule('star-top'), about) : hold((2 - SIDES.indexOf(at) + 4) % 4, about);
  }

  // --- Step 4: the last centres
  if (step === 'sides') {
    if (centre('D') === 'W' && centre('U') === 'Y') {     // it stands: "look at the four side centres"
      const right = SIDES.filter(fits), about = { right };
      if (right.length === 4) return { do: 'done' };
      if (!right.length) return { do: 'hold', moves: ['side'], mine: 'none', ...about };                                  // "Lay it on its side"
      if (right.length > 1) return { do: 'none', ...about };
      return right[0] === 'R' ? { do: 'hold', moves: ['side'], mine: 'one', ...about } : hold((3 - SIDES.indexOf(right[0]) + 4) % 4, { mine: 'one', ...about });      // "so that the centre that matches is on the right"
    }
    if (mine === 'none') return centre('L') === 'W' ? play(rule('star-none'), { mine }) : { do: 'hold', moves: ['side'], mine, stand: true };      // "Stand it up, white at the bottom: again the top goes to the right"
    if (mine !== 'one') return { do: 'none' };
    if (['U', 'F', 'D', 'B'].every(fits)) return { do: 'done' };
    const about = { mine, at: 'U' }, top = centre('U');    // "Look at the top centre. Has it the colour of the front face's corners? Go on. If not, turn half round"
    if (top === see('DRF', 'F')) return play(rule('star-one'), about);
    return top === see('DRB', 'B') ? { do: 'hold', moves: ['y2'], half: true, ...about } : { do: 'none', ...about };
  }
  throw new Error('no such step: ' + step);
}
