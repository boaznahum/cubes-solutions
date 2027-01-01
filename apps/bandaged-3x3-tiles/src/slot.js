// The cyan outline is a place: where the piece goes. It stays from the explanation to the last turn, and then the piece stands in it (#280). The rule is that of the bandaged 5x5 (its src/slot.js, #75):
// the turn that takes the place away takes the outline too, if a later turn of the same layer brings it home; all other turns go on below it. The whole cube takes it along, always.
// Its shape is that of the piece that comes, whatever lies there meanwhile: so it has its own tiles, and not those of the cube at that moment.
import { PLACE, carry, spec } from './cube.js';

const on = (ids, [axis, layers]) => ids.every(id => layers.includes(PLACE[id][axis])), moved = (ids, move) => ids.map(id => carry(move)[id]), same = (a, b) => a.every((id, i) => id === b[i]);
/** Where the place is before each of the moves and after the last one, and with which of them it goes: {at: [ids, ...], rides: [true, ...]} */
export function travel(ids, moves) {
  const at = [ids], rides = []; let away = null;                      // {axis, until: the turn that brings it home}
  moves.forEach((m, i) => {
    const s = spec(m), here = at[i], whole = 'xyz'.includes(m[0]);
    if (!away && !whole && on(here, s)) {
      let p = here; for (let j = i; j < moves.length && !away; j++) { const t = spec(moves[j]); if (t[0] === s[0] && on(p, t)) { p = moved(p, moves[j]); if (j > i && same(p, here)) away = { axis: s[0], until: j }; } }
    }
    const go = whole || !!away && s[0] === away.axis && on(here, s);
    rides.push(go); at.push(go ? moved(here, m) : here); if (away?.until === i) away = null;
  });
  return { at, rides };
}
/** The outline of a place, for the drawing, when `made` of the moves are made. ids: its squares; cube: one on which they have the tiles of the piece that comes. */
export function slot(ids, cube, moves, made) {
  const { at, rides } = travel(ids, moves), long = cube.long(), now = at[made], own = ids.filter(id => !(ids.includes(long[id]) && long[id] < id));
  return { ids: now, tiles: own.map(id => [id, long[id]].filter(x => ids.includes(x)).map(x => now[ids.indexOf(x)])), colour: 'cyan', still: !rides[made] };
}
