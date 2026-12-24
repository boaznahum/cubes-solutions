// The beginner mode (Boaz, 2026-12-24): one sequence for each thing to do in the last layer. It has no moves of its own: it uses fewer of the guide's.
//   the yellow cross: only the sequence of the line. Held as in the guide, it makes an L of a dot, a line of an L, the cross of a line
//   the corners' places: only the first sequence, once or twice. The reverse is never spoken of
export function simple(cases) {
  const line = cases.find(c => c.case === 'cross-up' && c.top === 'UL UR'), round = cases.find(c => c.case === 'places');
  return cases.filter(c => c.case !== 'places').map(c => (c.case === 'cross-up' && c.moves.length > 1 ? { ...c, moves: line.moves, parts: line.parts } : c)).concat({ ...round, at: undefined, to: undefined });
}
