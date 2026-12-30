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
    // SIDE VERSION 5 (Boaz, 30 December 2026, with the numbers of tools/polaris-cube/corner_names.cjs: "3 target 2 source", then "check if can rotate only 5"; not the guide's way yet). The target is always Front (3, bottom front left), the source is Right (2, top front right), and only the half round Top (5, top back left) ever turns: 2 and 3 stay where they are.
    //   T' r T   the leaf in the front gap of the source goes into the left gap of the target, and the one that was there goes to the source: just what D' f D did
    //   B l B' l B l B'   at the very end: a corner's own three leaves go one place round. At Left (1, top front left): only there all three leaves are seen on the puzzle (Boaz: "on the upper corner when it is more visible"; measured with tools/polaris-cube/step3_seen.cjs). To compare, #...&last=2: at Right, T' r T r T' r T
    // A leaf that waits at another corner (5 or 8): tilt the whole puzzle round the target, until its corner is at Right. Nothing else can bring it: with turns round 5 alone a leaf of 5 stays at 5.
    // First the 4 bottom corners, each comes to Front in turn; then the bottom goes to the back, and the last 4 are in front. Each row from the model: tools/polaris-cube/leaves_rl_try.mjs row "K' r K" (K there is T here)
    const base = mine?.base || colour('D'), down = FACES.find(f => colour(f) === base), left = CORNERS.filter(c => !finished(c)); if (!left.length) return { do: 'done' };
    const is = (l, c, f) => set(l) === set(beside(c, f)), own3 = c => [...c].every(f => !right(c, f) && [...c].some(g => is(leaf(c, g), c, f)));      // its own three leaves in the wrong order: they wait for the very end of the step (Boaz, 30 December)
    const low = left.filter(c => c.includes(down) && !own3(c)), first = low.length > 0, now = first ? low : left.filter(c => !own3(c)), kept = now.find(c => piece(c) === mine?.corner), hs = HOLDS.filter(h => (first ? 'DLF' : 'B').includes(h.to[down]));
    const S = say => [{ turn: "ULB'", say: 'Down' }, { twist: 'urf', say }, { turn: 'ULB', say: 'Up' }], best = l => l.reduce((a, b) => { const i = a.cost.findIndex((x, i) => x !== b.cost[i]); return i >= 0 && b.cost[i] < a.cost[i] ? b : a; });
    /** What can be done with this corner at Front, in each of the ways to hold it there. go 1: a leaf from the source; 3: a wrong leaf of this corner goes to the source. */
    const can = (c, go) => hs.filter(h => where(h, c) === 'DLF').flatMap(h => { const at = p => CORNERS.find(x => where(h, x) === p), store = at('URF'); if (!first && finished(store)) return []; const others = [at('ULB'), at('DRB')], face = (x, f) => [...x].find(g => h.to[g] === f), open = [...c].filter(f => !right(c, f)), about = { corner: c, store, first, mine: { base, corner: piece(c) } }, wants = l => open.find(f => is(l, c, f));
      if (go === 1) return [...store].flatMap(g => { const f = wants(leaf(store, g)); if (!f) return []; const m = until('URF', h.to[g], 'F'), n = until('DLF', h.to[f], 'L');
        return [{ ...play('store', [...hold(h), ...clicks('URF', m).map(a => ({ ...a, say: 'pick' })), ...clicks('DLF', n).map(a => ({ ...a, say: 'open' })), ...S('in')], { ...about, place: f, source: store, leaf: g }), cost: [h.far, +!!m + +!!n, +!!m] }]; });
      if (go === 3) return open.flatMap(g => { const l = leaf(c, g), own = open.some(f => f !== g && is(l, c, f)), other = others.some(o => !finished(o) && [...o].some(f => !right(o, f) && is(l, o, f))); return own || other ? [{ ...play('away', [...hold(h), ...clicks('DLF', until('DLF', h.to[g], 'L')).map(a => ({ ...a, say: 'open' })), ...S('out')], { ...about, place: g, source: store, leaf: face(store, 'U'), own }), cost: [+finished(store), +right(store, face(store, 'F')), +own3(store), +!own, h.far] }] : []; });
      return []; });
    // the corner that is begun first, then the others; a leaf that goes in first; and only then one goes out
    if (kept) { const l = can(kept, 1); if (l.length) return best(l); }
    if (kept) { const l = can(kept, 3).filter(x => x.own); if (l.length) return best(l); }
    for (const go of [1, 3]) { const l = now.flatMap(c => can(c, go)); if (l.length) return best(l); }
    // "when a corner holds its own three leaves, each one place round, and no diagonal corner is left unfinished"
    if (now.length) return none(); const last = left.reduce((a, b) => { const far = c => HOLDS.find(h => where(h, c) === (globalThis.LAST === '2' ? 'URF' : 'ULF')).far; return far(b) < far(a) ? b : a; });
    const at2 = globalThis.LAST === '2', at = at2 ? 'URF' : 'ULF', [f] = last, onward = [...last].find(g => is(leaf(last, g), last, f)) === after(last, f, 2), t = onward ? "'" : '', h = HOLDS.find(h => where(h, last) === at), l = at.toLowerCase() + t;
    const row = at2 ? [{ turn: "ULB'", say: 'Down' }, { twist: l, say: 'twist' }, { turn: 'ULB', say: 'Up' }] : [{ turn: 'URB', say: 'Down' }, { twist: l, say: 'twist' }, { turn: "URB'", say: 'Up' }], f1 = { twist: l, say: 'between' };
    return play('round', [...hold(h), ...row, f1, ...row], { corner: last, first, mine: { base, corner: piece(last) }, clockwise: onward, at2 });
  }

  // --- The end: "Every corner twisted back half a click: solved. A corner that closes with the wrong colours gets one more click"
  if (step === 'end') {
    const close = CORNERS.map(c => ({ corner: c, clicks: [0, 1, 2].find(n => [...c].every(f => see[`${c}.${f}`] === see[after(c, f, n)])) }));
    return close.some(x => x.clicks === undefined) ? none() : play('close', close.flatMap(x => clicks(x.corner, x.clicks)), { close });
  }
  throw new Error('no such step: ' + step);
}
