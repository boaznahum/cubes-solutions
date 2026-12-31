// The solved cube for the tests: test/solved.py, until the guide's own is there.
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { Cube } from '../src/cube.js';
const s = JSON.parse(execFileSync('python3', [fileURLToPath(new URL('solved.py', import.meta.url))], { encoding: 'utf8' }));
export const SOLVED = () => new Cube(s.colours, s.tiles);
/** mulberry32 */
export const random = seed => () => { seed = (seed + 0x6D2B79F5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
/** A cube after 60 allowed turns */
export function anyCube(rnd, turns = 60) { const c = SOLVED(), all = [...'UDFBRL'].flatMap(f => [f, f + "'", f + '2']); for (let n = 0; n < turns;) { const m = all[Math.floor(rnd() * 18)]; if (!c.blocked(m)) { c.turn(m); n++; } } return c; }
