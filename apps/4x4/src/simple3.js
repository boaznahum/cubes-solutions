// Word for word apps/beginner-3x3/src/simple.js. Never change it here: test/like3.mjs compares the two.
// The beginner mode (Boaz, 2026-12-24): one sequence for one job. It has no moves of its own: it uses fewer of the guide's.
// White corners (his issue 10, 2026-12-25): a corner on top that is wrong is always taken down at the front right; engine.js turns the whole cube to bring it there.
// White cross (his issue 88, 2026-12-26): nothing is turned on the back. An edge at the back with white on the side: the whole cube turns first, and back at the end (the guide's "cross-turn").
// Yellow cross: only the sequence of the L, F U R U' R' F' (his issue 278, 2027-01-01; no shorter way is offered). Held as in the guide, it makes a line of a dot, an L of a line, the cross of an L. All other cases are the guide's, in both modes.
export function simple(cases) {
  const L = cases.find(c => c.case === 'cross-up' && c.top === 'UB UL');
  const turned = c => c.case === 'cross-in' && cases.find(t => t.case === 'cross-turn' && t.at === c.at && t.shows === c.shows);
  return cases.filter(c => c.case !== 'cross-turn' && (c.case !== 'corner-out' || c.at === 'UFR')).map(c => (turned(c) ? { ...turned(c), case: c.case } : c)).map(c => (c.case === 'cross-up' && c.moves.length > 1 ? { ...c, moves: L.moves, parts: L.parts } : c));
}
