// What a reader sees of a cube in the turning position, as it is held now: the colours, and nothing else. engine.js gets only this.
import { GUIDE } from './guide.js';
import { AXIS, CORNERS, cap, nameOf, on, spin, times } from './cube.js';

export const COLOUR = { U: 'O', D: 'R', F: 'Y', B: 'W', R: 'G', L: 'B' };      // the face of the solved cube -> orange, red, yellow, white, green, blue
const faceOf = v => Object.keys(AXIS).find(f => AXIS[f].every((x, i) => Math.abs(x - v[i]) < 1e-3));
/** The next face of a corner, clockwise as you look straight at it: AFTER.URF.U = 'R'. */
export const AFTER = Object.fromEntries(CORNERS.map(c => [nameOf(c), Object.fromEntries([...nameOf(c)].map(f => [f, faceOf(on(spin(c, -120), AXIS[f]))]))]));
const back = Object.fromEntries(CORNERS.map(c => [nameOf(c), spin(c, -60)]));

/** {F: the colour of the star in front, 'URF.U': the colour of that corner on its upper side, 'URF:U': the leaf in the gap of the upper star at that corner, two letters: the colour beside the corner's side U, then the one beside its next side clockwise} */
export function look(cube) {
  if (!cube.open) throw new Error('In the cube shape this is not asked: first twist every corner half a click.');
  const see = {};
  for (const [q, m] of Object.entries(cube.pose)) {
    const [kind, name] = q.split(':');
    if (kind === 'star') { see[faceOf(on(m, AXIS[name]))] = COLOUR[name]; continue; }
    const c = nameOf(cap(m, q)), home = times(back[c], m), at = Object.fromEntries([...GUIDE.pieces[q].colours].map(x => [faceOf(on(home, AXIS[x])), COLOUR[x]]));      // home: the half click taken back, so every side is a side of the cube again
    if (kind === 'corner') for (const f of c) see[`${c}.${f}`] = at[f];
    else { const f = [...c].find(f => at[f] && at[AFTER[c][f]]); see[`${c}:${f}`] = at[f] + at[AFTER[c][f]]; }
  }
  return see;
}

/** The place of a leaf: 'URF:U' is the gap of the upper star at that corner, as in look(). */
export function leafPlace(cube, q) { const m = cube.pose[q], c = nameOf(cap(m, q)), home = times(back[c], m), at = [...GUIDE.pieces[q].colours].map(x => faceOf(on(home, AXIS[x]))); return `${c}:${[...c].find(f => at.includes(f) && at.includes(AFTER[c][f]))}`; }
/** The places whose leaf is right: each of its colours beside the corner's face of the same colour. */
export const rightLeaves = see => Object.keys(see).filter(k => k[3] === ':').filter(k => { const [c, f] = k.split(':'); return see[k] === see[`${c}.${f}`] + see[`${c}.${AFTER[c][f]}`]; });
