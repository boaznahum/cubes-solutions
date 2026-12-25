// THE solution of steps 3 and 4: the guide's recipes, and nothing more. The app and the stress test both use this file.
// It gets the page's cases (page.js) and what a reader sees: see(side, uw)(square) = the colour there, after `side` times y and `uw` times Uw.
// It gets no cube: it can't try a move, search, or know what a move does. It says one thing to do, and is asked again after it:
//   {line: n}     Uw, n times: the yellow layer matches the centres again
//   {side, uw, case, pairs: [[tile or piece, where it goes]]}     the hold, then the case
//   {done: true}  the step is over;   null  the guide has no answer

const SIDES = [0, 1, 2, 3], ROUND = [...'FRBL'];
/** "F12 = B": the square has the colour of the back face's centre. */
const same = (rule, at) => { const [, square, not, face] = /^([FRBLUD]\d\d) (!?)= ([FRBLUD])$/.exec(rule); return (at(square) === at(face + '33')) !== !!not; };
/** The rules that hold, or null. A case has one list of rules, or several of which one must hold. */
const holds = (check, at) => (Array.isArray(check[0]) ? check : [check]).find(l => l.every(r => same(r, at))) || null;
const lined = see => SIDES.find(uw => ROUND.every(f => ['11', '13', '15'].every(k => see(0, uw)(f + k) === see(0, uw)(f + '33'))));

/** Step 3: "Two swaps at once: look for this first". Else a tile on the wrong face, one of the two places in front, and the swap for it. */
export function step3(cases, see) {
  const uw = lined(see);
  if (uw === undefined) return null;
  if (uw) return { line: uw };
  if (ROUND.every(f => ['12', '14'].every(k => see(0, 0)(f + k) === see(0, 0)(f + '33')))) return { done: true };
  const two = cases.filter(c => c.check.every(l => l.length === 2)), one = cases.filter(c => !two.includes(c));
  for (const list of [two, one]) for (const side of SIDES) for (const c of list) {
    const fits = holds(c.check, see(side, 0));
    // "F12 = B": the tile in F12 goes to the same place on the back
    if (fits) return { side, uw: 0, case: c, pairs: fits.map(r => [r.slice(0, 3), r.slice(-1) + r.slice(1, 3)]).map(p => p.map(q => `${q} ${q[0]}2${q[2]}`)) };
  }
  return null;
}

/** Step 4: a yellow piece that isn't on top, in front where a case shows it; Uw until its spot isn't yellow; the case. At the end Uw until the sides match. */
export function step4(cases, see) {
  const top = ['22', '23', '24', '32', '34', '42', '43', '44'].every(k => see(0, 0)('U' + k) === see(0, 0)('U33'));
  if (top) { const uw = lined(see); return uw === undefined ? null : uw ? { line: uw } : { done: true }; }
  for (const side of SIDES) for (const c of cases) {
    const [piece, spot] = c.check;                                 // "F44 = U", "U44 != U"
    if (!same(piece, see(side, 0))) continue;
    const uw = SIDES.find(n => same(spot, see(side, n)));
    if (uw !== undefined) return { side, uw, case: c, pairs: [[piece.slice(0, 3), spot.slice(0, 3)]] };
  }
  return null;
}
