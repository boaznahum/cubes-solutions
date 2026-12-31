// Six read faces, in any order and any way round -> one cube. The light and the colours: apps/shared/light.js; which cubes there are: real.js.
import { colourReader } from '../../shared/light.js';
import { FACES } from './cube.js';
import { LINES, WAY, cell, real } from './real.js';

export const NAMES = { W: 'white', B: 'blue', O: 'orange', Y: 'yellow', G: 'green', R: 'red' };
const CS = Object.keys(NAMES);
const LONG = .45;                     // a line this bright (against its squares) is no black line: one long tile. Real photos: .69 and more, or .12 and less
// the colours of the real cube, from its photos (solved-*.jpg), as a camera gives them
const PLAIN = { W: [208, 208, 190], B: [31, 90, 165], O: [226, 100, 35], Y: [205, 206, 40], G: [57, 168, 52], R: [190, 52, 51] };
const { centres, ownLights, shining } = colourReader({ n: 3, plain: PLAIN, middle: 3 });
/** The photos may be bent only so little for a real cube (good photos, also with shine: 25 at most; a layer turned between them: 34 and more), and every other real cube must be so much further away: else the page says so. */
export const BENT = 30, GAP = 15, FAR = 90;      // FAR: bent more than this, the photos can't be of one cube
const SURELY = 1200;

/** solved: the guide's solved cube. {assemble, fits, cubes: real(solved)} */
export function reader(solved) {
  const cubes = real(solved), faceOf = Object.fromEntries([...FACES].map(f => [solved.colours[f + '22'], f])), first = d => CS.reduce((a, b) => (d[b] < d[a] ? b : a));
  /** faces: six of readFace(). {error: 'twice', photos: [[0, 3], ...]}: photos that show the same face. Else {cube, ways, odd, sure, bent, seen}:
   *  the nearest cube (no two look alike on six photos: test/all_cubes.mjs); ways: how each photo was turned; odd: the squares that looked like another colour; sure: false: far from every real cube, or another one is nearly as near; seen: for mend(). */
  function assemble(faces) {
    const c = centres(faces), long = faces.map(f => f.joins.map(j => j[2] > LONG)), tries = [...(c.twice.length ? [] : [{ centre: c.centre }]), ...ownLights(faces, 2)]; let best = null;
    for (const { centre, lamps } of tries) {
      const far = shining(faces, centre, lamps), given = Object.fromEntries(centre.map((x, i) => [faceOf[x], { far: far[i], long: long[i], photo: i }])), list = cubes.search(given, GAP), [a] = list;
      const free = far.flat().reduce((t, d) => t + d[first(d)], 0), bent = a.cost - free;
      if (!best || bent < best.bent) best = { given, list, bent };
    }
    if (c.twice.length && best.bent > BENT) return { error: 'twice', photos: c.twice.map(i => [c.own.findIndex((x, j) => j !== i && x === c.own[i]), i]) };
    return { ...found(best.given, best.list), sure: best.bent <= BENT && best.list.length === 1, bent: best.bent, seen: best.given };
  }
  /** The nearest cube of a search, with how each face was held, and the squares that looked like another colour (odd). */
  const found = (seen, [a]) => ({ cube: a.cube.copy(), ways: a.ways, odd: [...FACES].flatMap(f => seen[f].far.map((d, k) => [cell(f, WAY[a.ways[f]][k]), first(d)])).filter(([id, x]) => a.cube.colours[id] !== x).map(([id]) => id) });
  /** The reader says which colours some squares have: fixed: [{face, k: the square of the photo, colour}]. The nearest cube that has them, so one tap can put right all that was read wrong; null: no cube near what was seen has them all. */
  function mend(seen, fixed) {
    const now = Object.fromEntries([...FACES].map(f => [f, { ...seen[f], far: seen[f].far.map((d, k) => { const x = fixed.find(x => x.face === f && x.k === k); return x ? Object.fromEntries(CS.map(c => [c, c === x.colour ? 0 : SURELY])) : d; }) }]));
    const free = [...FACES].flatMap(f => now[f].far).reduce((t, d) => t + d[first(d)], 0);      // what a cube costs that is just as seen
    for (const more of [50, 120, 190]) { const list = cubes.search(now, 0, { limit: free + more }); if (list.length) return found(now, list); }      // the near ones first, that is a hundred times faster; and one that differs in more than four other squares is no answer
    return null;
  }
  /** The square of the photo that is this square of the cube */
  const squareOf = (ways, id) => ({ face: id[0], k: WAY[ways[id[0]]].findIndex(k => cell(id[0], k) === id) });
  /** All cubes that look like this one on six photos, whichever way round each face was held. */
  function fits(cube) {
    const long = cube.long();
    return cubes.search(Object.fromEntries([...FACES].map(f => [f, { far: WAY[0].map(k => Object.fromEntries(CS.map(c => [c, cube.colours[cell(f, k)] === c ? 0 : 45]))), long: LINES.map(([a, b]) => long[cell(f, a)] === cell(f, b)) }]))).filter(x => !x.cost).map(x => x.cube);
  }
  return { assemble, mend, squareOf, fits, cubes };
}
