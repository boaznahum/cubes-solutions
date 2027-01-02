// The ready barrels (cubes.json, made by build/bank.mjs) and "Scramble". Nothing of a solution is stored: it is solved now, by the guide's cases.
import { Barrel, CORNERS } from './barrel.js';
import { count, solve } from './engine.js';
export const ready = c => Barrel.from(c.barrel);
/** What the list says: [the first step that has something to do, how many corners are turned]. */
export function about(barrel, recipes) { const list = solve(barrel, recipes); return [list.length ? +list[0].step[0] : 0, count(list)]; }
/** A mixed barrel: any corner, either way, never the same one twice in a row. random: 0 to 1, as Math.random. */
export function scramble(random = Math.random, n = 40) {
  const barrel = new Barrel(); let last = null;
  for (let k = 0; k < n; k++) { const from = CORNERS.filter(c => c !== last); last = from[Math.floor(random() * from.length)]; barrel.turn(last + (random() < .5 ? 'i' : '')); }
  return barrel;
}
