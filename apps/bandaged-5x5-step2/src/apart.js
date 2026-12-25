// Step 4, "Elsewhere on the front": the guide's short row, taken apart as the guide says it: "turn the front to bring the piece to a case's spot, do that case, then
// turn the front back. Turn the case's f the same way as the front: then its last f and the turn back go together, as one Fw."
import { moved } from './cube.js';

const BACK = { F: "F'", "F'": 'F' }, OTHER = { f: "f'", "f'": 'f' };
/** {setup, core: the moves of the case, undo, base: that case, other: its f turns the other way, wide: the merged turn}, or null: this case is no other one's. */
export function apart(c, cases) {
  const moves = c.moves.split(' '), setup = moves[0], undo = BACK[setup], wide = moves[moves.length - 1];
  if (!undo || wide !== undo.replace('F', 'Fw')) return null;
  const core = [...moves.slice(1, -1), undo.toLowerCase()], row = core.join(' '), turned = core.map(m => OTHER[m] || m).join(' '), at = l => l.split(' ')[0];
  const base = cases.find(b => at(b.check[0]) === moved(at(c.check[0]), setup) && b.check[1] === c.check[1] && [row, turned].includes(b.moves));
  return base ? { setup, core, undo, base, other: base.moves !== row, wide } : null;
}
