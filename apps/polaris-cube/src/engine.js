// THE solution: the guide's three steps, and nothing more. The app and the stress test both use this file.
// It gets the step the reader is in and what a reader sees (see.js). It gets no cube: it can't try a move or look ahead. It says ONE thing to do; after that it is asked again.
//   {do: 'case', case, acts, ...what the reader looks at}     acts, in this order: {hold: 'RF'} the whole puzzle anew (see held() in cube.js), {turn: "URF'"}, {twist: 'ulb'}, each named as the puzzle is held at that moment
//   {do: 'done'}     the step is over
//   {do: 'none'}     the guide has no answer
// `mine` is what the reader has in mind, given back with the next question. Step 1: how many corners they have done in this row, and if they have turned left already. Step 3: in which order they do the corners.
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

export function next(step, see, mine = null) {
  const piece = c => set([...c].map(f => see[`${c}.${f}`])), none = more => ({ do: 'none', ...more }), play = (name, acts, more) => ({ do: 'case', case: name, acts, ...more });
  /** The one colour that all 4 corners of a face have: "A star's face is the one whose 4 corners all have its colour". */
  const colour = f => { const of = CORNERS.filter(c => c.includes(f)).map(piece), all = [...of[0]].filter(x => of.every(p => p.includes(x))); return all.length === 1 ? all[0] : null; };

  // --- Step 1. "Look first: does every face have one colour that all its 4 corners have? Then the corners are in place already"
  if (step === 'corners') {
    if (FACES.every(colour)) return { do: 'done' };
    const RING = ['DRF', 'DLF', 'DLB', 'DRB'];      // the way that "Turn left" takes a bottom corner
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
    if (at === RING[0]) return play('there', [], { ...about, ...did });
    if (at === 'ULF') return play('right-down', [FOUR[0]], { ...about, ...did });
    if (at === 'URB') return play('right-up', [FOUR[2]], { ...about, ...did });
    return at === 'DLB' && mine.done === 1 ? play('behind', [{ hold: 'UB' }, FOUR[2], { hold: 'UB' }], { ...about, mine }) : none(about);      // "Second corner only"
  }

  // --- Step 2, "Solving all six stars"
  if (step === 'stars') {
    if (!FACES.every(colour)) return none();
    const home = Object.fromEntries(FACES.map(f => [f, FACES.find(g => colour(g) === see[f])])), wrong = FACES.filter(f => home[f] !== f), bad = f => wrong.includes(f), about = { wrong };
    if (!wrong.length) return { do: 'done' };
    if (wrong.length < 3) return none(about);
    const by = (name, want, more) => { const h = HOLDS.find(h => Object.entries(want).every(([to, now]) => h.to[now] === to)); return { far: h.far, ...play(name, [...hold(h), ...FOUR, { hold: 'UB', say: 'half round' }, ...FOUR], { ...about, ...more }) }; };
    const nearest = l => l.length ? l.reduce((a, b) => (b.far < a.far ? b : a)) : none(about), opposite = l => l.some(f => l.includes(OPP[f]));
    if (wrong.length === 3) {
      const third = wrong.find(f => !bad(OPP[f]) || !opposite(wrong));
      if (opposite(wrong)) return by('two-opposite', { U: third, F: home[third] }, { star: third, home: home[third] });      // "Hold the third one on top ... so that the top star's home is in front"
      return nearest(wrong.map(f => by('at-a-corner', { U: home[f], B: f }, { star: f, home: home[f] })));                    // "Hold a wrong star's home on top and the star at the back"
    }
    // "three ways to bring a star home. Choose the hold where the star that also moves is not home."
    const ways = wrong.flatMap(f => { const h = home[f], more = { star: f, home: h }; return f === OPP[h] ? FACES.filter(t => t !== f && t !== h && bad(t)).map(t => by('opposite', { F: f, B: h, U: t }, { ...more, also: t }))
      : [...(bad(OPP[f]) ? [by('beside-top', { U: h, B: f }, { ...more, also: OPP[f] })] : []), ...(bad(OPP[h]) ? [by('beside-front', { F: h, U: f }, { ...more, also: OPP[h] })] : [])]; });
    const good = wrong.length === 4 ? ways.filter(w => opposite(wrong.filter(f => f !== w.home))) : [];      // "When you have a choice, leave three wrong stars with two of them on opposite faces"
    return nearest(good.length ? good : ways);
  }

  const beside = (c, f) => see[`${c}.${f}`] + see[`${c}.${AFTER[c][f]}`], leaf = (c, f) => see[`${c}:${f}`], right = (c, f) => leaf(c, f) === beside(c, f), finished = c => [...c].every(f => right(c, f));
  // --- Step 3, "Solving all the leaves"
  if (step === 'leaves') {
    if (!FACES.every(f => colour(f) && colour(f) === see[f])) return none();
    const order = mine?.order || ['ULF', 'URF', 'DRF', 'DLF', 'ULB', 'URB', 'DRB', 'DLB'].map(piece);      // "You can start with the four corners of one face"
    const corner = order.map(p => CORNERS.find(c => piece(c) === p)).find(c => !finished(c)); if (!corner) return { do: 'done' };
    const near = CORNERS.filter(c => diagonal(c, corner)), places = [...corner].filter(f => !right(corner, f)), about = { corner, mine: { order } }, least = l => l.reduce((a, b) => { const i = a.cost.findIndex((x, i) => x !== b.cost[i]); return i >= 0 && b.cost[i] < a.cost[i] ? b : a; });
    /** "The leaf that belongs to your corner sits at the corner itself or at one of its 3 diagonal corners." */
    const find = (f, at) => at.flatMap(c => [...c].filter(g => set(leaf(c, g)) === set(beside(corner, f))).map(g => ({ c, g })));

    // "If the leaf is at a diagonal corner, bring it with the elevator."
    const lifts = places.flatMap(f => find(f, near).flatMap(({ c: source, g }) => {
      const h = holding({ ULB: source, DLF: corner }), from = h.to[g], to = h.to[f];      // source above, target below; the rotation corner URF; its stars U and F
      return ['B', 'L'].map(wait => {
        const n = until('ULB', from, wait), m = until('DLF', to, 'F'), gap = [...source].find(x => after('ULB', h.to[x], n) === 'U');      // the place of the source corner that goes into the gap
        const breaks = right(source, gap), second = [[leaf(corner, f), gap], [leaf(source, gap), g]].filter(([l, to]) => set(l) === set(beside(source, to))).length;      // the ring: the target's wrong leaf goes to the gap's place, the gap's leaf to the place of the sent one. How many of these two come home?
        return { ...play('elevator', [...hold(h), ...clicks('ULB', n).map(a => ({ ...a, say: 'source' })), ...clicks('DLF', m).map(a => ({ ...a, say: 'target' })), { turn: 'URF', say: 'Up' }, { twist: wait === 'B' ? 'ulb' : "ulb'", say: 'into the gap' }, { turn: "URF'", say: 'Down' }], { ...about, place: f, source, leaf: g, gap, breaks, second }), cost: [+breaks, -second, !!n + !!m, h.far] };
      });
    }));
    if (lifts.length) return least(lifts);
    if (places.some(f => !find(f, [corner]).length)) return none(about);
    // "If the leaf is at the corner itself but in the wrong place, use the short elevator. It mixes up a diagonal corner that is not finished"
    const shorts = places.flatMap(f => { const [{ g }] = find(f, [corner]); return near.flatMap(turning => near.filter(x => x !== turning && !finished(x)).flatMap(other => {
      const h = holding({ DLF: corner, URF: turning, DRB: other }); if (!h) return [];
      const n = until('DLF', h.to[g], 'F'), m = until('DLF', after('DLF', h.to[f], n), 'F'), gone = [...other].find(x => h.to[x] === 'R');
      return [{ ...play('short', [...hold(h), ...clicks('DLF', n).map(a => ({ ...a, say: 'the leaf into the gap' })), { turn: 'URF', say: 'Up' }, ...clicks('DLF', m).map(a => ({ ...a, say: 'its place into the gap' })), { turn: "URF'", say: 'Down' }], { ...about, place: f, leaf: g, other, breaks: right(other, gone) }), cost: [+right(other, gone), +!!n, h.far] }];
    })); });
    if (shorts.length) return least(shorts);
    // "when a corner holds its own three leaves, each one place round, and no diagonal corner is left unfinished"
    if (places.length !== 3 || near.some(c => !finished(c))) return none(about);
    const [f] = places, onward = find(f, [corner])[0].g === after(corner, f, 2), t = onward ? "ulb'" : 'ulb', h = HOLDS.find(h => where(h, corner) === 'ULB'), up = { turn: 'URF', say: 'Up' }, down = { turn: "URF'", say: 'Down' }, twist = { twist: t, say: 'twist' };
    return play('round', [...hold(h), up, twist, down, twist, up, twist, down], { ...about, clockwise: onward });      // "the twists always go against the way the leaves must go"
  }

  // --- The end: "Every corner twisted back half a click: solved. A corner that closes with the wrong colours gets one more click"
  if (step === 'end') {
    const close = CORNERS.map(c => ({ corner: c, clicks: [0, 1, 2].find(n => [...c].every(f => see[`${c}.${f}`] === see[after(c, f, n)])) }));
    return close.some(x => x.clicks === undefined) ? none() : play('close', close.flatMap(x => clicks(x.corner, x.clicks)), { close });
  }
  throw new Error('no such step: ' + step);
}
