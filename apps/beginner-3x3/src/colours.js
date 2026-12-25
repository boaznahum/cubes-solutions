// Where to start (Boaz, 2026-12-25): Advanced starts from what is done already: a whole layer; if none, a cross; if none, white. Beginner: always white.
// The guide speaks of white and yellow. For another start colour the solution and the steps still work with white and yellow: the cube is given to them
// in other colours (blue for white, green for yellow ...), and back() puts the real ones in what is said and drawn. So engine.js knows nothing of it.
import { Cube, SOLVED } from './cube.js';
import { NAMES } from './legal.js';
export const ORDER = 'WYBRGO';
const FACES = 'UDFBRL', TOP = [['UF', 'UR', 'UB', 'UL'], ['UFR', 'UBR', 'UBL', 'UFL']], fits = (cube, at) => [...at].every(f => cube.see(at, f) === cube.see(f, f));
const UP = ['', 'x2', 'x', "x'", 'z', "z'"], ROUND = ['', 'y', 'y2', "y'"], top = (cube, colour) => UP.map(m => cube.copy().turn(m)).find(c => c.see('U', 'U') === colour);
/** 2: the layer of this colour is done, 1: its cross, 0: neither. Done: the sides fit their centres too. */
export function grade(cube, colour) { const c = top(cube, colour); return !TOP[0].every(at => fits(c, at)) ? 0 : TOP[1].every(at => fits(c, at)) ? 2 : 1; }
/** The colour to start from. White wins between two that are equal. */
export function startOf(cube, way) {
  if (way !== 'advanced' || cube.solved()) return 'W';
  const g = Object.fromEntries([...ORDER].map(c => [c, grade(cube, c)]));
  return [...ORDER].find(c => g[c] === 2) || [...ORDER].find(c => g[c] === 1) || 'W';
}
/** Advanced is chosen, or a solve is opened again, in the middle: is more done of another colour than of this one? Then that colour, else null.
 *  Only before step 3, and in step 2 only for a whole layer: later the turns of a case break the layer for a moment. */
export function betterStart(cube, base, stage) {
  const c = startOf(cube, 'advanced'), g = grade(cube, c);
  return c !== base && g > grade(cube, base) && (['start', 'cross'].includes(stage) || stage === 'corners' && g === 2) ? c : null;
}
/** {to, back}: real colour -> the colour of the guide, and the other way. The start colour is its white; its blue is the first side colour of BRGOWY. */
const TABLE = {};
export function table(base) {
  if (TABLE[base]) return TABLE[base];
  const down = top(new Cube(SOLVED), base).turn('x2'), front = [...'BRGOWY'].find(c => ![down.see('U', 'U'), base].includes(c)), c = ROUND.map(m => down.copy().turn(m)).find(x => x.see('F', 'F') === front), to = {}, back = {};
  for (const f of FACES) { to[c.see(f, f)] = SOLVED[f + '22']; back[SOLVED[f + '22']] = c.see(f, f); }
  return (TABLE[base] = { to, back });
}
const paint = (cube, by) => new Cube(Object.fromEntries(Object.entries(cube.colours).map(([id, c]) => [id, by[c]])));
export const guided = (cube, base) => (base === 'W' ? cube.copy() : paint(cube, table(base).to));
export const real = (cube, base) => (base === 'W' ? cube.copy() : paint(cube, table(base).back));
const LETTER = Object.fromEntries(Object.entries(NAMES).map(([k, v]) => [v, k])), big = (t, like) => (like[0] < 'a' ? t[0].toUpperCase() + t.slice(1) : t);
/** A text of the guide in the real colours. "..: orange" at the end is the outline on the picture, no colour of the cube. */
export const back = (text, base) => (base === 'W' || !text ? text : text.replace(/(?<!: (?=orange))\b(white|yellow|blue|red|green|orange)\b/gi, w => big(NAMES[table(base).back[LETTER[w.toLowerCase()]]], w)));
