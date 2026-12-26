// The cyan outline is a place: where the piece goes. It stays from the explanation to the end of the row of moves (#75), and travels as in the 3x3 app:
// the turn that takes the place away takes the outline too, other layers turn without it, and it comes home with the same layer. A place that no later turn brings home stays where it is.
import { PLACE, moved, pieceOf, spec } from './cube.js';

/** Where the place is after each of the moves, and with which of them it goes: {at: [the place, ...], rides: [true, ...]} */
export function travel(place, moves) {
  const at = [place], rides = [], on = (p, [axis, layers]) => p.split(' ').every(id => layers.includes(PLACE[id][axis]));
  let away = null;                                                   // {axis, home, until: the move that brings it home}
  moves.forEach((m, i) => {
    const s = spec(m), here = at[i];
    if (!away && on(here, s)) {
      let p = here, end = -1;
      for (let j = i; j < moves.length && end < 0; j++) { const t = spec(moves[j]); if (t[0] === s[0] && on(p, t)) { p = moved(p, moves[j]); if (p === here) end = j; } }
      if (end > i) away = { axis: s[0], until: end };
    }
    const go = !!away && s[0] === away.axis && on(here, s);
    rides.push(go); at.push(go ? moved(here, m) : here); if (away && away.until === i) away = null;
  });
  return { at, rides };
}

const cyanOf = marks => (marks || []).filter(m => m.colour === 'cyan'), noCyan = marks => (marks || []).filter(m => m.colour !== 'cyan'), plain = l => l.map(({ still, ...m }) => m), whole = m => 'xyz'.includes(m[0]);
const names = m => [...new Set(m.place.split(' ').flatMap(id => (m.place.includes(' ') ? [id] : pieceOf(id))))].sort().join();
/** The steps, from n on, that are one row of moves: all turns of its sequence, its other parts, and in step 1 the single turns of one case. */
function rowAt(steps, n) {
  const s = steps[n], row = [s]; let left = s.sequence.length - s.turn.length;
  for (let t = steps[n + 1]; t?.sequence && t.turn.length && (left > 0 || t.more && !t.at || s.place?.part === 1 && s.sequence.length === 1 && t.place?.id === s.place.id); t = steps[n + row.length]) { if (left <= 0) left = t.sequence.length; left -= t.turn.length; row.push(t); }
  return row;
}
/** The steps, with the cyan outline that is on the page when a turn begins on every turn of it. */
export function slots(steps) {
  let seen = [];                                                     // the cyan outlines at the end of the step before, where no piece stands yet
  for (let n = 0; n < steps.length;) {
    const s = steps[n], row = s.sequence && s.turn.length ? rowAt(steps, n) : [s], first = s.acts.findIndex(a => a.move);
    if (first >= 0 && !s.tries) {
      const told = s.acts.slice(0, first).filter(a => a.marks).pop(), here = cyanOf(told ? told.marks : s.before), now = plain(here.length || !s.sequence ? here : seen);
      if (now.length) cyan(row, now);
    }
    const end = row[row.length - 1], full = (end.marks || []).filter(m => m.colour === 'orange').map(names);
    seen = cyanOf(end.marks).filter(m => !full.includes(names(m))); n += row.length;
  }
  return steps;
}
function cyan(row, now) {
  const moves = row.flatMap(s => s.turn), end = cyanOf(row[row.length - 1].marks).map(m => m.place);
  const ways = now.map(m => {
    if (m.stays) return { at: [m.place, ...moves.map(() => m.place)], rides: moves.map(() => false) };      // (the side colours: the place at the back, whatever the top does)
    if (row[0].sequence) return travel(m.place, moves);
    const at = [m.place], rides = []; const goes = moves.reduce(moved, m.place), home = end.includes(m.place) || !end.includes(goes);      // one turn: the place stays, or it goes along (the whole cube turns), as the outline at the end of the step says
    for (const x of moves) { const go = whole(x) || !home; rides.push(go); at.push(go ? moved(at[at.length - 1], x) : at[at.length - 1]); }
    return { at, rides };
  });
  let k = 0;
  for (const s of row) {
    const put = (i, still) => now.map((m, j) => ({ ...m, place: ways[j].at[i], ...(still && !ways[j].rides[i] ? { still: true } : {}) }));
    let tiles = s.tiles || (s.tile ? [s.tile] : []); const orange = () => tiles.map(place => ({ place, colour: 'orange' }));
    if (s.sequence) s.before = [...put(k), ...noCyan(s.before || orange())];
    s.acts = s.acts.map(a => { if (!a.move) return a; const b = { ...a, along: [...put(k, true), ...noCyan(a.along || orange())] }; k++; tiles = tiles.map(t => moved(t, a.move)); return b; });
    if (s.sequence) s.marks = [...put(k), ...noCyan(s.marks)];
  }
}
