// Before the start: can this cube be solved? The app solves it once, silently, with the guide's own steps, from its start to its end (#67).
import { packed } from './bank.js';
import { script } from './guide.js';

const told = new Map(), key = cube => packed(cube) + JSON.stringify(cube.tiles);
/** true, false, or undefined: not solved yet. */
export const answer = cube => told.get(key(cube));
/** Solves it, or takes the answer of the last time. */
export function solvable(cube, cases, later) {
  const k = key(cube);
  if (!told.has(k)) { let can = false; try { const l = script(cube, cases, 'quick', 'photos', later); can = !!l[l.length - 1].done; } catch { /* a piece that no step knows */ } told.set(k, can); }
  return told.get(k);
}
