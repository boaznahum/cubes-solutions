// The small signs on the pieces of the last layer, steps 4 to 6 (#266; Boaz, 2027-01-01: smaller, and only there): a tick: right for this step, a cross: not yet, a lock: finished.
// The picture of a sign is ../../shared/signs.js. Without a page: the tests use it too.
// Each goes with its piece while the cube turns (#276); what it says changes only when the pieces of the last layer are all on top again. A joined pair has one sign, in its middle.
// When an inner layer turns, the pairs come apart: then the signs go, until the page is at its end.
import { AT, SPIN, carry, spec } from './cube.js';
import { PLACE_OF, squares } from './spot.js';
const EDGES = ['UB', 'UR', 'UF', 'UL'], CORNERS = ['UBR', 'UFR', 'UFL', 'UBL'], ALL = [...EDGES, ...CORNERS];
const on = (p, f) => AT[p].map(x => x[f]);                            // the squares of a place on this face
const up = (c, p) => c.see(p, 'U') === c.colours.U22, fits = (c, p) => [...p].every(f => c.see(p, f) === c.colours[f + '22']);
const between = (c, p) => { const sorted = l => l.sort().join(); return sorted([...p].map(f => c.see(p, f))) === sorted([...p].map(f => c.colours[f + '22'])); };
/** What is right in each step; the step's own pieces. The others of the top are finished, or grey and without a sign. */
const RIGHT = { up: [EDGES, up], sides: [EDGES, fits], places: [CORNERS, between], twist: [CORNERS, up] };
/** [{ids: the squares in whose middle it stands, kind}] for the cube of this step. Nothing in the first two layers, and nothing in the middle of a row of moves, while pieces of the lower layers are on top. */
export function signs(stage, cube) {
  if (!RIGHT[stage] || ALL.some(p => !cube.joined(p) || !squares(p).some(id => cube.colours[id] === cube.colours.U22))) return [];
  const [its, right] = RIGHT[stage], done = its === CORNERS ? EDGES : [];
  return [...done.map(p => [p, 'safe']), ...its.map(p => [p, right(cube, p) ? 'yes' : 'no'])].map(([p, kind]) => ({ ids: on(p, 'U'), kind }));
}
export const hidden = id => SPIN[id].some(v => v < 0);
/** The signs after a turn: each goes with its square; is that one hidden now, it goes over to a side of its piece that is seen. */
export const ridden = (l, move) => (spec(move)[1].some(k => Math.abs(k) === 1) && !'xyz'.includes(move[0]) ? [] : l.map(s => { const ids = s.ids.map(id => carry(move)[id]), to = hidden(ids[0]) && [...PLACE_OF[ids[0]]].find(f => 'UFR'.includes(f)); return { ...s, ids: to ? on(PLACE_OF[ids[0]], to) : ids }; }));
/** The signs on page i when so many of its turns are made. A row of moves can go over more than one page: then they ride from the last page that had them, in the same round. */
export function standing(steps, i, made) {
  const s = steps[i]; if (s.done) return []; if (s.turn.length && made >= s.turn.length) { const l = signs(s.stage, s.after); if (l.length) return l; }
  let k = i, l = signs(s.stage, s.cube); while (!l.length && k && !s.lesson && steps[k - 1].stage === s.stage && steps[k - 1].round === s.round) { k--; l = signs(s.stage, steps[k].cube); }
  for (; k < i; k++) l = steps[k].turn.reduce(ridden, l); return s.turn.slice(0, made).reduce(ridden, l);
}
