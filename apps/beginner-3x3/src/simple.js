// The beginner mode (Boaz, 2026-12-24): one sequence for one job. It has no moves of its own: it uses fewer of the guide's.
// White corners (his issue 10, 2026-12-25): a corner on top that is wrong is always taken down at the front right; engine.js turns the whole cube to bring it there.
// White cross (his issue 88, 2026-12-26): nothing is turned on the back. An edge at the back with white on the side: the whole cube turns first, and back at the end (the guide's "cross-turn").
// Yellow cross: only the sequence of the line. Held as in the guide, it makes an L of a dot, a line of an L, the cross of a line. All other cases are the guide's, in both modes.
export function simple(cases) {
  const line = cases.find(c => c.case === 'cross-up' && c.top === 'UL UR');
  const turned = c => c.case === 'cross-in' && cases.find(t => t.case === 'cross-turn' && t.at === c.at && t.shows === c.shows);
  return cases.filter(c => c.case !== 'cross-turn' && (c.case !== 'corner-out' || c.at === 'UFR')).map(c => (turned(c) ? { ...turned(c), case: c.case } : c)).map(c => (c.case === 'cross-up' && c.moves.length > 1 ? { ...c, moves: line.moves, parts: line.parts } : c));
}
