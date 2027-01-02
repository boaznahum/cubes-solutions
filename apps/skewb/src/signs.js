// The small signs, where colours don't say it yet (#266). Step 2, the four top corners: a tick: yellow on top; a cross: not yet. Step 4, the four side centres: a tick: it matches the corners round it; a cross: not yet;
// a lock: the centre that matches, while the star algorithm goes on: it stays. Each goes with its piece while the Skewb turns (#276); what it says changes only when all moves of a case are made.
// The picture of a sign is ../../shared/signs.js. Without a page: the tests use it too.
import { AXIS, CORNERS, inTurn, movedTo, spec, spun } from './cube.js';
const ASIDE = { U: [.56, 0, 0], D: [.56, 0, 0], F: [-.56, 0, 0], B: [.56, 0, 0], R: [0, .56, 0], L: [0, .56, 0] };      // on a centre not in the middle: there the arrows of the star algorithm lie
const onCorner = at => [...at].reduce((s, f) => s.map((v, i) => v + AXIS[f][i] * (f === 'U' ? 1 : .68)), [0, 0, 0]), onCentre = f => AXIS[f].map((v, i) => v + ASIDE[f][i]);
/** Does the centre of this face have the colour of the four corners round it? */
export const matching = (c, f) => CORNERS.filter(at => at.includes(f)).every(at => c.see(at, f) === c.see(f, f));
/** [{kind, at: the place of its piece, p: where it stands in space, n: the way it looks}] for the Skewb of this page while nothing of its case is turned, or when all of it is. star: the star algorithm begins. */
function signs(s, cube, star) {
  if (s.done || s.none) return [];
  if (s.stage === 'yellow') return CORNERS.filter(at => at[0] === 'U').map(at => ({ kind: cube.see(at, 'U') === 'Y' ? 'yes' : 'no', at, p: onCorner(at), n: AXIS.U }));
  if (s.stage === 'sides') return [...'UDFBRL'].filter(f => !'WY'.includes(cube.see(f, f))).map(f => ({ kind: !matching(cube, f) ? 'no' : star ? 'safe' : 'yes', at: f, p: onCentre(f), n: AXIS[f] }));
  return [];
}
/** The signs after a turn: each has gone with its piece. */
export const ridden = (l, move) => { const t = spec(move); return l.map(s => (inTurn(t, s.at) ? { ...s, at: movedTo(s.at, move), p: spun(t, s.p), n: spun(t, s.n).map(v => Math.round(v) + 0) } : s)); };
/** The face that a sign is on. */
export const faceOf = s => Object.keys(AXIS).find(f => AXIS[f].every((v, i) => v === s.n[i]));
/** The signs on page i when so many of its turns are made. The star algorithm has three pages (sum: "1 of 3"). */
export function standing(steps, i, made) {
  const s = steps[i], [, part, of] = /^(\d) of (\d)$/.exec(s.sum || '') || [0, 1, 1]; if (made >= s.turn.length && part === of) return signs(s, s.after, false);
  const k = Math.max(0, i - part + 1); let l = signs(steps[k], steps[k].cube, !!steps[k].sequence);
  for (let n = k; n < i; n++) l = steps[n].turn.reduce(ridden, l);
  return s.turn.slice(0, made).reduce(ridden, l);
}
