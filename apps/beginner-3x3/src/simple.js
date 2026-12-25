// The beginner mode (Boaz, 2026-12-24): one sequence for one job. It has no moves of its own: it uses fewer of the guide's.
// White corners (his issue 10, 2026-12-25): a corner on top that is wrong is always taken down at the front right; engine.js turns the whole cube to bring it there.
// Yellow cross: only the sequence of the line. Held as in the guide, it makes an L of a dot, a line of an L, the cross of a line. All other cases are the guide's, in both modes.
export function simple(cases) {
  const line = cases.find(c => c.case === 'cross-up' && c.top === 'UL UR');
  return cases.filter(c => c.case !== 'corner-out' || c.at === 'UFR').map(c => (c.case === 'cross-up' && c.moves.length > 1 ? { ...c, moves: line.moves, parts: line.parts } : c));
}
