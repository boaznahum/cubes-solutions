// Six read faces, in any order and any way round -> one cube. The light and the colours: apps/shared/light.js; which cubes there are: real.js.
import { colourReader, far, labOf, linear, under } from '../../shared/light.js';
import { FACES } from './cube.js';
import { LINES, WAY, cell, real } from './real.js';

export const NAMES = { W: 'white', B: 'blue', O: 'orange', Y: 'yellow', G: 'green', R: 'red' };
const CS = Object.keys(NAMES);
const LONG = .45;                     // a line this bright (against its squares) is no black line: one long tile. Real photos: .69 and more, or .12 and less
// the colours of the real cube, from its photos (solved-*.jpg), as a camera gives them
const PLAIN = { W: [208, 208, 190], B: [31, 90, 165], O: [226, 100, 35], Y: [205, 206, 40], G: [57, 168, 52], R: [190, 52, 51] };
/** Is there no black line here? j: [square, square, how bright, its colour]. A lamp that shines on a black line makes it bright, but grey: the line in a coloured long tile has the tile's colour. */
const GREY = .35, strong = (rgb, lamp) => { const [, a, b] = labOf(under(linear(rgb), lamp)); return Math.hypot(a, b); };
const isLong = ([a, b, bright, p], squares, lamp) => bright > LONG && !(p && strong(p, lamp) < GREY * Math.max(strong(squares[a], lamp), strong(squares[b], lamp)) - 2);
const M = 4, LIN = Object.fromEntries(CS.map(c => [c, linear(PLAIN[c])])), plain = l => l.map(v => 255 * (v <= .0031308 ? v * 12.92 : 1.055 * v ** (1 / 2.4) - .055));
/** The middle one of [value, weight] */
const middle = l => { l.sort((a, b) => a[0] - b[0]); let half = l.reduce((t, x) => t + x[1], 0) / 2; for (const [v, w] of l) if ((half -= w) <= 0) return v; return l[l.length - 1][0]; };
/** The light of each photo and the six colours of this very cube, from all 54 squares, once it is known what each one is (is: [photo][square] -> letter). A middle under a lamp's shine spoils nothing here. {lamps, colours} */
function learnt(faces, is) {
  const q = faces.map(f => f.squares.map(linear)); let colours = LIN, lamps;
  for (let n = 0; n < 3; n++) {
    lamps = q.map((l, i) => [0, 1, 2].map(j => Math.max(.02, middle(l.map((v, k) => [v[j] / colours[is[i][k]][j], colours[is[i][k]][j]])))));
    colours = Object.fromEntries(CS.map(c => { const l = q.flatMap((l, i) => l.filter((_, k) => is[i][k] === c).map(v => under(v, lamps[i]))); return [c, [0, 1, 2].map(j => Math.max(.005, middle(l.map(v => [v[j], 1]))))]; }));
  }
  return { lamps, colours };
}
/** Do these two photos show the same face? Their squares and long tiles must agree, one of them turned, each photo in a light of its own. Two middles that look alike under a lamp are not enough (#255). */
const SAME = 14, MOST = 8, BENDS = 2, TINT = 1.2;      // so near is the same colour (measured for 8 of 9 squares: the same face 9 at most, another one 15 at least, or 12 in a light of another tint); so many of the 9 squares; so many of the 12 lines may differ; no two lamps differ more than this in colour (else a red face would be an orange one)
export function alike(a, b) {
  const p = a.squares.map(linear), q = b.squares.map(linear), line = Object.fromEntries(b.joins.map(([x, y, bright]) => [`${Math.min(x, y)}-${Math.max(x, y)}`, bright > LONG]));
  return WAY.some(w => {
    const light = [0, 1, 2].map(j => Math.max(.01, middle(p.map((v, k) => [v[j] / Math.max(.004, q[w[k]][j]), 1]))));
    if (Math.abs(Math.log(light[0] / light[1])) + Math.abs(Math.log(light[2] / light[1])) > TINT) return false;
    return a.joins.filter(([x, y, bright]) => bright > LONG !== line[`${Math.min(w[x], w[y])}-${Math.max(w[x], w[y])}`]).length <= BENDS && p.filter((v, k) => far(labOf(under(v, light)), labOf(q[w[k]])) < SAME).length >= MOST;
  });
}
const { centres, ownLights, shining } = colourReader({ n: 3, plain: PLAIN, middle: 3 });
/** The photos may be bent only so little for a real cube (good photos, also with shine: 25 at most; a layer turned between them: 34 and more), and every other real cube must be so much further away: else the page says so. */
export const BENT = 30, GAP = 15, FAR = 90;      // FAR: bent more than this, the photos can't be of one cube
const SURELY = 1200, EVEN = 5, ODD = 20;      // EVEN: bent less than this, there is nothing to make better; ODD: a square so far from all six colours isn't explained by any, and what is more than this counts as bent

/** solved: the guide's solved cube. {assemble, fits, cubes: real(solved)} */
export function reader(solved) {
  const cubes = real(solved), faceOf = Object.fromEntries([...FACES].map(f => [solved.colours[f + '22'], f])), first = d => CS.reduce((a, b) => (d[b] < d[a] ? b : a));
  /** faces: six of readFace(). {error: 'twice', photos: [[0, 3], ...]}: photos that show the same face. Else {cube, ways, odd, sure, bent, seen}:
   *  the nearest cube (no two look alike on six photos: test/all_cubes.mjs); ways: how each photo was turned; odd: the squares that looked like another colour; sure: false: far from every real cube, or another one is nearly as near; seen: for mend(). */
  function assemble(faces) {
    const c = centres(faces), tries = [...(c.twice.length ? [] : [{ centre: c.centre }]), ...ownLights(faces, 2)]; let best = null;
    const look = (centre, lamps, far, more = 0, most = 45) => {
      const long = faces.map((f, i) => f.joins.map(j => isLong(j, f.squares, lamps?.[i] || c.lamp))), given = Object.fromEntries(centre.map((x, i) => [faceOf[x], { far: far[i], long: long[i], photo: i }])), list = cubes.search(given, GAP);
      const bent = list[0].cost + more - far.flat().reduce((t, d) => t + Math.min(most, d[first(d)]), 0); if (!best || bent < best.bent) best = { given, list, bent, centre };
    };
    for (const { centre, lamps } of tries) look(centre, lamps, shining(faces, centre, lamps));
    for (let n = 0; n < 2 && best.bent > EVEN; n++) {      // again, with the colours and the lights that the nearest cube gives
      const { centre, list: [a] } = best, was = best, { lamps, colours } = learnt(faces, centre.map((x, i) => faces[i].squares.map((_, k) => a.cube.colours[cell(faceOf[x], WAY[a.ways[faceOf[x]]][k])])));
      if (CS.some(x => first(Object.fromEntries(CS.map(y => [y, far(labOf(colours[x]), labOf(LIN[y]))]))) !== x)) break;      // an orange that is really a red: one face twice, or not one cube
      const now = shining(faces.map((f, i) => ({ squares: [...f.squares.map((s, k) => (k === M ? plain(colours[centre[i]].map((v, j) => v * lamps[i][j])) : s)), f.squares[M]] })), centre, lamps), mids = now.map(l => l.pop());
      look(centre, lamps, now, mids.reduce((t, d, i) => t + d[centre[i]] - Math.min(ODD, d[first(d)]), 0), ODD); if (best === was) break;
    }
    if (best.bent > BENT) { const photos = faces.flatMap((a, i) => faces.slice(0, i).flatMap((b, j) => (alike(b, a) ? [[j, i]] : []))); if (photos.length) return { error: 'twice', photos }; }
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
