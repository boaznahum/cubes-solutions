// THE solution: the guide's three steps, and nothing more. The app and the stress test both use this file.
// It gets the step the reader is in and what a reader sees (see.js). It gets no cube: it can't try a move or look ahead. It says ONE thing to do; after that it is asked again.
//   {do: 'case', case, acts, ...what the reader looks at}     acts, in this order: {hold: 'RF'} the whole puzzle anew (see held() in cube.js), {turn: "URF'"}, {twist: 'ulb'}, each named as the puzzle is held at that moment
//   {do: 'done'}     the step is over
//   {do: 'none'}     the guide has no answer
// `mine` is what the reader has in mind, given back with the next question. Step 1: how many corners they have done in this row, and if they have turned left already. Step 2: which star is the first one. Step 3: in which order they do the corners.
import { AFTER } from './see.js';
export const STEPS = ['corners', 'stars', 'leaves', 'end'];

const FACES = ['U', 'D', 'F', 'B', 'R', 'L'], OPP = { U: 'D', D: 'U', F: 'B', B: 'F', L: 'R', R: 'L' }, CORNERS = Object.keys(AFTER);
const set = l => [...new Set(l)].sort().join(''), named = l => CORNERS.find(c => set(c) === set(l));
/** All 24 holds, the nearest first: {what: 'RF', to: the face now -> the face then, far: 0 none, 1 a quarter, 2 a third (round a corner), 3 half round}. */
const HOLDS = FACES.flatMap(u => FACES.filter(f => f !== u && f !== OPP[u]).map(f => {
  const right = FACES.find(x => x !== u && x !== f && AFTER[named([u, f, x])]?.[u] === x), to = { [u]: 'U', [f]: 'F', [right]: 'R', [OPP[u]]: 'D', [OPP[f]]: 'B', [OPP[right]]: 'L' }, same = FACES.filter(x => to[x] === x).length, over = FACES.some(x => to[x] === OPP[x]);
  return { what: u + f, to, far: same === 6 ? 0 : over ? 3 : same ? 1 : 2 };
})).sort((a, b) => a.far - b.far);
const where = (h, corner) => named([...corner].map(f => h.to[f])), hold = h => (h.what === 'UF' ? [] : [{ hold: h.what }]);
/** The hold that brings each of these corners to its place: {ULB: 'the corner now', ...}; the nearest one. */
const holding = want => HOLDS.find(h => Object.entries(want).every(([to, now]) => where(h, now) === to));
const clicks = (corner, n) => (n ? [{ twist: corner.toLowerCase() + (n === 2 ? "'" : '') }] : []), after = (c, f, n) => (n ? after(c, AFTER[c][f], n - 1) : f);
/** How many clicks clockwise take the gap `from` of this corner to the gap `to`. */
const until = (c, from, to) => [0, 1, 2].find(n => after(c, from, n) === to);
const diagonal = (a, b) => [...a].filter(f => b.includes(f)).length === 1;
const FOUR = [{ turn: "URF'", say: 'Right down' }, { turn: 'ULF', say: 'Left down' }, { turn: 'URF', say: 'Right up' }, { turn: "ULF'", say: 'Left up' }];      // Step 2, "The algorithm"

/** Step 2 as Boaz planned it (30 December 2026, #221): the first star, its opposite, then the other four. The guide's pattern: tools/polaris-cube/step2_story_try.py; the test: test/stars.mjs.
 *  "The star moves once": R' L R L' y2, twice: back -> top -> front -> back; left, right and bottom are the three safe places.
 *  home: {the face where a star is now: the face where it belongs}. mine: {first: the face of the first star}, or nothing: then a star in place is taken. The answer: case, star (the one that goes home, if the reader can see it), home, first, safe (the stars that must stay), acts. */
export function starsStep(home, mine = null) {
  const right = f => home[f] === f, at = f => FACES.find(x => home[x] === f), once = [...FOUR, { hold: 'UB', say: 'half round' }]; if (FACES.every(right)) return { do: 'done' };
  const go = (name, want, more, ok = () => true) => { const h = HOLDS.find(h => Object.entries(want).every(([to, now]) => h.to[now] === to) && ok(f => FACES.find(x => h.to[x] === f))); return h && { do: 'case', case: name, far: h.far, acts: [...hold(h), ...once, ...once], ...more }; }, nearest = l => l.filter(Boolean).reduce((a, b) => (b.far < a.far ? b : a));
  // the first star: "one that is in place"; the best is one whose opposite is in place too
  const first = mine?.first && right(mine.first) ? mine.first : FACES.find(f => right(f) && right(OPP[f])) || FACES.find(right), white = mine?.white;
  if (!first) { const star = at(white), about = { star, home: white, first: null, safe: [] }; return star === OPP[white] ? go('first-opposite', { F: star, B: white }, about) : go('first', { B: star, U: white }, about); }      // none: "bring white home"
  const other = OPP[first], about = { first, mine: { first } };
  if (!right(other)) return go('second', { D: first, B: at(other) }, { ...about, star: at(other), home: other, safe: [first] });      // "hold the first one at the bottom, the opposite star at the back; its home is then on top"
  const four = FACES.filter(f => f !== first && f !== other), there = four.filter(right), sides = now => [now('L'), now('R')].every(f => f === first || f === other);
  if (there.length === 1) return go('last', { D: there[0] }, { ...about, safe: [first, other, there[0]] }, now => sides(now) && home[now('B')] === now('U'));      // "one: hold it at the bottom; the star at the back must belong on top, else turn half way round"
  if (!there.length) return nearest(four.map(f => go('none', { B: f }, { ...about, safe: [first, other] }, sides)));      // "none: the star moves once in any such hold, then exactly one is in place"
  return { do: 'none', ...about };      // "never two or three"
}

export function next(step, see, mine = null) {
  const piece = c => set([...c].map(f => see[`${c}.${f}`])), none = more => ({ do: 'none', ...more }), play = (name, acts, more) => ({ do: 'case', case: name, acts, ...more });
  /** The one colour that all 4 corners of a face have: "A star's face is the one whose 4 corners all have its colour". */
  const colour = f => { const of = CORNERS.filter(c => c.includes(f)).map(piece), all = [...of[0]].filter(x => of.every(p => p.includes(x))); return all.length === 1 ? all[0] : null; };

  // --- Step 1. "Look first: does every face have one colour that all its 4 corners have? Then the corners are in place already"
  if (step === 'corners') {
    if (FACES.every(colour)) return { do: 'done' };
    /** "Look straight at the corner you just did. Start at its white and go round anticlockwise: the next colour is the one you need." */
    const need = c => { const white = [...c].find(f => see[`${c}.${f}`] === 'W'); return white && see[`${c}.${after(c, white, 2)}`]; };
    const wanted = c => CORNERS.find(x => x !== c && piece(x).includes('W') && piece(x).includes(need(c)));
    if (!mine) {      // "Take any corner with white. Hold the puzzle so that it is at the bottom front right": one that has the most next corners at its right already, then the nearest
      let best = null;
      for (const h of HOLDS) {
        const now = to => CORNERS.find(c => where(h, c) === to), row = [now('DRF')]; if (!piece(row[0]).includes('W')) continue;
        for (const to of ['DRB', 'DLB', 'DLF']) { if (wanted(row.at(-1)) !== now(to)) break; row.push(now(to)); }
        if (!best || row.length > best.row.length) best = { h, row };
      }
      return play('first', hold(best.h), { corner: best.row[0], ready: best.row.length - 1, mine: { done: 1, turned: false } });
    }
    if (!mine.turned) return mine.done < 4 ? play('left', [{ hold: 'UR' }], { mine: { ...mine, turned: true } }) : none();
    const at = wanted('DLF'), about = { look: 'DLF', colour: need('DLF'), corner: at }, did = { mine: { done: mine.done + 1, turned: false } };
    if (at === 'DRF') return play('there', [], { ...about, ...did });
    if (at === 'ULF') return play('right-down', [FOUR[0]], { ...about, ...did });
    if (at === 'URB') return play('right-up', [FOUR[2]], { ...about, ...did });
    return none(about);      // "Second corner only: it can also be at the bottom back left": never here, because at least two white corners are in a row from the start (test/way.py proves it)
  }

  // --- Step 2, "The plan": the first star, the opposite star, the last four. mine: {first: the colour of the first star, opposite: true when its opposite is in place too}
  if (step === 'stars') {
    if (!FACES.every(colour)) return none();
    const home = Object.fromEntries(FACES.map(f => [f, FACES.find(g => colour(g) === see[f])])), at = c => FACES.find(f => see[f] === c), hit = starsStep(home, mine?.first ? { first: at(mine.first) } : { white: FACES.find(f => colour(f) === 'W') }); if (hit.do !== 'case') return hit;
    return { ...hit, mine: { first: hit.first ? see[hit.first] : 'W', ...(hit.first && { opposite: true }) } };      // what is true after these moves
  }

  const beside = (c, f) => see[`${c}.${f}`] + see[`${c}.${AFTER[c][f]}`], leaf = (c, f) => see[`${c}:${f}`], right = (c, f) => leaf(c, f) === beside(c, f), finished = c => [...c].every(f => right(c, f));
  // --- Step 3, "Solving all the leaves"
  if (step === 'leaves') {
    if (!FACES.every(f => colour(f) && colour(f) === see[f])) return none();
    // SIDE VERSION 3 (Boaz, 30 December 2026: "F the target corner and T the source, using the back left corner to rotate", "left top back corner", "both target and source visible as much"; not the guide's way yet). The target is always the Left corner (top front left), the store is Top (top back right), and every turn goes round Back (top back left): B, a small twist, B'.
    //   B l' B'   the leaf in the top gap of the store goes into the front gap of the target, and the one that was there goes to the store (its right gap)
    //   B t B'    the store is filled: the leaf in the left gap of Under (bottom back left) goes into the right gap of the store
    //   B' t B l B' t B   the target's own three leaves go one place round, all of them in sight
    // First the 4 front corners, each comes to Left in turn, and the front fills up; then the front goes to the bottom, and the last 4 are on top. Each row from the model: tools/polaris-cube/leaves_rl_try.mjs row "K l' K'" (there K is this B)
    const base = mine?.base || colour('F'), down = FACES.find(f => colour(f) === base), left = CORNERS.filter(c => !finished(c)); if (!left.length) return { do: 'done' };
    const low = left.filter(c => c.includes(down)), first = low.length > 0, now = first ? low : left, kept = now.find(c => piece(c) === mine?.corner), hs = HOLDS.filter(h => h.to[down] === (first ? 'F' : 'D'));
    const L = (twist, say) => [{ turn: 'ULB', say: 'Down' }, { twist, say }, { turn: "ULB'", say: 'Up' }], is = (l, c, f) => set(l) === set(beside(c, f)), best = l => l.reduce((a, b) => { const i = a.cost.findIndex((x, i) => x !== b.cost[i]); return i >= 0 && b.cost[i] < a.cost[i] ? b : a; });
    /** What can be done with this corner at F. go 1: a leaf from the store; 2: the store is filled; 3: a wrong leaf of this corner goes up to the store. */
    const can = (c, go) => { const h = hs.find(h => where(h, c) === 'ULF'); if (!h) return []; const at = p => CORNERS.find(x => where(h, x) === p), store = at('URB'); if (!first && finished(store)) return []; const top = at('DLB'), third = at('DRF'), face = (x, f) => [...x].find(g => h.to[g] === f), open = [...c].filter(f => !right(c, f)), about = { corner: c, store, first, mine: { base, corner: piece(c) } }, wants = l => open.find(f => is(l, c, f));
      if (go === 1) return [...store].flatMap(g => { const f = wants(leaf(store, g)); if (!f) return []; const m = until('URB', h.to[g], 'U'), n = until('ULF', h.to[f], 'F');
        return [{ ...play('store', [...hold(h), ...clicks('URB', m).map(a => ({ ...a, say: 'pick' })), ...clicks('ULF', n).map(a => ({ ...a, say: 'open' })), ...L("ulf'", 'in')], { ...about, place: f, source: store, leaf: g }), cost: [+(!first && right(store, g)), +!!m + +!!n, +!!m] }]; });
      if (go === 2 && first) return [...top].flatMap(g => { const f = wants(leaf(top, g)), n = until('DLB', h.to[g], 'L'); return f ? [{ ...play('fill', [...hold(h), ...clicks('DLB', n).map(a => ({ ...a, say: 'pick' })), ...L('urb', 'fill')], { ...about, place: f, source: top, leaf: g, to: face(store, 'R') }), cost: [+!!n] }] : []; });
      if (go === 3) return open.flatMap(g => { const l = leaf(c, g), own = open.some(f => f !== g && is(l, c, f)), other = first && !finished(third) && [...third].some(f => !right(third, f) && is(l, third, f)); return own || other ? [{ ...play('away', [...hold(h), ...clicks('ULF', until('ULF', h.to[g], 'F')).map(a => ({ ...a, say: 'open' })), ...L("ulf'", 'out')], { ...about, place: g, source: store, leaf: face(store, 'R'), own }), cost: [+(!first && right(store, face(store, 'U'))), +!own] }] : []; });
      return []; };
    // the corner that is begun first, then the others; a leaf in the store first, then a leaf for the store; and only then one goes up
    for (const go of [1, 2]) if (kept) { const l = can(kept, go); if (l.length) return best(l); }
    if (kept) { const l = can(kept, 3).filter(x => x.own); if (l.length) return best(l); }
    for (const go of [1, 2, 3]) { const l = now.flatMap(c => can(c, go).map(x => ({ ...x, cost: [...x.cost, hs.find(h => where(h, c) === 'ULF').far] }))); if (l.length) return best(l); }
    // "when a corner holds its own three leaves, each one place round, and no diagonal corner is left unfinished"
    const last = now.find(c => [...c].every(f => !right(c, f) && [...c].some(g => is(leaf(c, g), c, f)))); if (!last) return none();
    const [f] = last, onward = [...last].find(g => is(leaf(last, g), last, f)) === after(last, f, 2), t = onward ? "'" : '', h = hs.find(h => where(h, last) === 'ULF') || HOLDS.find(h => where(h, last) === 'ULF'), row = [{ turn: "ULB'", say: 'Down' }, { twist: 'urb' + t, say: 'twist' }, { turn: 'ULB', say: 'Up' }];
    return play('round', [...hold(h), ...row, { twist: 'ulf' + t, say: 'between' }, ...row], { corner: last, first, mine: { base, corner: piece(last) }, clockwise: onward });
  }

  // --- The end: "Every corner twisted back half a click: solved. A corner that closes with the wrong colours gets one more click"
  if (step === 'end') {
    const close = CORNERS.map(c => ({ corner: c, clicks: [0, 1, 2].find(n => [...c].every(f => see[`${c}.${f}`] === see[after(c, f, n)])) }));
    return close.some(x => x.clicks === undefined) ? none() : play('close', close.flatMap(x => clicks(x.corner, x.clicks)), { close });
  }
  throw new Error('no such step: ' + step);
}
