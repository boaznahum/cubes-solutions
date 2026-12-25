// The beginner mode (Boaz, 2026-12-24): one sequence for the yellow cross too. It has no moves of its own: it uses only the guide's sequence of
// the line. Held as in the guide, it makes an L of a dot, a line of an L, the cross of a line. All other cases are the guide's, in both modes.
export function simple(cases) {
  const line = cases.find(c => c.case === 'cross-up' && c.top === 'UL UR');
  return cases.map(c => (c.case === 'cross-up' && c.moves.length > 1 ? { ...c, moves: line.moves, parts: line.parts } : c));
}
