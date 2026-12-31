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
export const BENT = 30, GAP = 15;

/** solved: the guide's solved cube. {assemble, fits, cubes: real(solved)} */
export function reader(solved) {
  const cubes = real(solved), faceOf = Object.fromEntries([...FACES].map(f => [solved.colours[f + '22'], f])), first = d => CS.reduce((a, b) => (d[b] < d[a] ? b : a));
  /** faces: six of readFace(). {error: 'twice', photos: [[0, 3], ...]}: photos that show the same face. Else {cube, all, sure, odd, bent, gap}:
   *  all: every cube that these photos can show (more than one: only the reader can tell); sure: false: too far from every real cube; odd: the squares that looked like another colour. */
  function assemble(faces) {
    const c = centres(faces), long = faces.map(f => f.joins.map(j => j[2] > LONG)), tries = [...(c.twice.length ? [] : [{ centre: c.centre }]), ...ownLights(faces, 2)]; let best = null;
    for (const { centre, lamps } of tries) {
      const far = shining(faces, centre, lamps), given = Object.fromEntries(centre.map((x, i) => [faceOf[x], { far: far[i], long: long[i], photo: i }])), list = cubes.search(given, GAP), [a] = list;
      const free = far.flat().reduce((t, d) => t + d[first(d)], 0), bent = a.cost - free;
      if (!best || bent < best.bent) best = { given, list, bent };
    }
    if (c.twice.length && best.bent > BENT) return { error: 'twice', photos: c.twice.map(i => [c.own.findIndex((x, j) => j !== i && x === c.own[i]), i]) };
    const { given, list, bent } = best, [a] = list, all = list.filter(x => x.cost - a.cost < 1e-6), next = list.find(x => x.cost - a.cost >= 1e-6);
    const odd = [...FACES].flatMap(f => given[f].far.map((d, k) => [cell(f, WAY[a.ways[f]][k]), first(d)])).filter(([id, x]) => a.cube.colours[id] !== x).map(([id]) => id);
    return { cube: a.cube, all: all.map(x => x.cube), sure: bent <= BENT && !next, odd, bent, gap: next ? next.cost - a.cost : GAP };
  }
  /** All cubes that look like this one on six photos, whichever way round each face was held. */
  function fits(cube) {
    const long = cube.long();
    return cubes.search(Object.fromEntries([...FACES].map(f => [f, { far: WAY[0].map(k => Object.fromEntries(CS.map(c => [c, cube.colours[cell(f, k)] === c ? 0 : 45]))), long: LINES.map(([a, b]) => long[cell(f, a)] === cell(f, b)) }]))).filter(x => !x.cost).map(x => x.cube);
  }
  return { assemble, fits, cubes };
}
