// The ready cubes (cubes.json, made by build/bank.py): a reader can watch one solved without a cube of their own.
import { CELLS, Cube, UP } from './cube.js';
import { script } from './guide.js';

const SORTED = [...CELLS].sort();                                  // the order of the colours in the file: B11, B12, ... U55
export const ready = c => new Cube(Object.fromEntries(SORTED.map((id, i) => [id, c.colours[i]])), c.tiles.split(' ').map(t => t.split('-')));

/** All colours of a cube in one word, in that order. */
export const packed = c => SORTED.map(id => c.colours[id]).join('');

/** What the list says about a cube: with which step it starts, and that step's cases. Nothing is stored: it is solved now, by the guide's cases. */
export function about(cube, cases, later = null) {
  const used = [], down = cube.look().filter(t => !UP.includes(t)).length;
  const steps = script(cube, cases, 'quick', 'bank', later), part = steps[0].first || (down || !later ? 2 : (steps.find(s => s.part) || { part: 4 }).part);      // (more: a part of a case, not its first)
  for (const s of steps) if (s.sequence && !s.more && s.place.id !== 'set' && (part === 2 ? !s.part : s.part === part)) used.push(s.place);
  return { down, used, part, colours: ['green', 'blue', 'grey'].map(colour => ({ colour, cases: [...new Set(used.filter(u => u.colour === colour).map(u => u.number))].sort((a, b) => a - b) })).filter(c => c.cases.length) };
}
