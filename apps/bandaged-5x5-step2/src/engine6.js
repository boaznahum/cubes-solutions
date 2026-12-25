// THE solution of step 6, the small pieces: the guide's recipes 6a, 6b and 6c, and nothing more. The app and the stress test both use this file.
// It gets the page's cases (page.js) and what a reader sees: see(side, u)(square) = the colour there, after `side` times y and `u` times U.
// It gets no cube: it can't try a move, search, or know what a move does. It says one thing to do, and is asked again after it. mine: what the
// reader keeps in mind, the answer's `piece` or `face`: the edge half that is on its way (6a), the face that is being filled (6c).
//   {do: 'hold', moves: ['y'], over}   turn the whole cube (over: white must come to the top)
//   {do: 'set', moves: ['U'], line}    turn the white layer: to a place, or (line) until it lines up
//   {do: 'case', part, case, kind, at, to}   kind: 'in' the piece at `at` goes to `to`; 'out' the wrong piece at `at` goes out (no place for it is known); 'swapped' parity
//   {do: 'done'}, {do: 'none'}
// at, to: as the squares are named with the cube turned y `side` times (no side: as it is held now).
// part: 'side' (6a), 'white' (6b), 'centres' (6c). Each answer has it.

const ROUND = [...'FRBL'], SIDES = [0, 1, 3, 2], TOP = 'W';              // the shortest turn first
const Y = [[], ['y'], ['y2'], ["y'"]], U = [[], ['U'], ['U2'], ["U'"]];
/** The two squares of an edge half */
const HALF = { U54: 'F14', U52: 'F12', U14: 'B12', U12: 'B14', U41: 'L14', U21: 'L12', U45: 'R12', U25: 'R14', F25: 'R21' };
const SPOTS = ['22', '23', '24', '32', '34'], fits = (at, id) => at(id) === at(id[0] + '33'), home = (at, id) => fits(at, id) && fits(at, HALF[id]);
/** "F12 = F": the square has the colour of the front's centre. "not home U54": that half isn't the one that belongs there. */
function holds(rule, at) {
  const h = /^(not )?home ([FRBLUD]\d\d)$/.exec(rule);
  if (h) return home(at, h[2]) !== !!h[1];
  const [, square, not, face] = /^([FRBLUD]\d\d) (!?)= ([FRBLUD])$/.exec(rule);
  return (at(square) === at(face + '33')) !== !!not;
}
const all = (rules, at) => rules.every(r => holds(r, at)), first = rule => rule.slice(0, 3), upTo = rule => /home (\w+)/.exec(rule)[1];

/** A case has one list of rules, or several of which one must hold. */
const ways = c => (Array.isArray(c.check[0]) ? c.check : [c.check]);

export function next(cases, see, mine = null) {
  const now = see(0, 0);
  if (now('U33') !== TOP) return { do: 'hold', part: 'side', moves: ['z2'], over: true };
  const lined = [0, 1, 2, 3].find(u => ROUND.every(f => ['11', '13', '15'].every(k => see(0, u)(f + k) === now(f + '33'))));
  if (![0, 1, 2, 3].every(s => home(see(s, 0), 'F25'))) return side(cases['6a'], see, mine);
  if (lined === undefined) return { do: 'none', part: 'side' };
  const white = ['U54', 'U52', 'U14', 'U12', 'U41', 'U21', 'U45', 'U25'], wrong = white.filter(id => !home(see(0, lined), id));
  if (wrong.length) return lined ? { do: 'set', part: 'side', moves: U[lined], line: true } : edges(cases['6b'], see, wrong);
  const hit = centres(cases['6c'], see, mine);
  return hit.do === 'done' && lined ? { do: 'set', part: 'centres', moves: U[lined], line: true } : hit;
}

/** 6a: an edge half on top with no white; U until its side colour is above its centre; that face in front; its top colour says left or right. */
function side(cases, see, mine) {
  const found = [];
  for (const s of SIDES) for (const c of cases) {
    const at = first(ways(c)[0][0]), up = Object.keys(HALF).find(k => HALF[k] === at), a = see(s, 0)(at), b = see(s, 0)(up);      // F12, U52
    if (a !== TOP && b !== TOP) found.push({ s, c, at, piece: a + b });
  }
  const hit = found.find(x => x.piece === mine) || found[0];
  if (hit) {
    const { s, c, at, piece } = hit, rules = ways(c)[0], more = { part: 'side', piece };
    // which face has its side colour: so many turns of the layer (U takes the front to the left), and then it is in front there
    const u = [0, 1, 2, 3].find(n => see(s, 0)(at) === see((s + n) % 4, 0)('F33')), turn = (4 - u) % 4, there = (s + u) % 4;
    if (turn) return { do: 'set', moves: U[turn], at, side: s, ...more };
    if (there) return { do: 'hold', moves: Y[there], at, side: s, ...more };
    return all(rules, see(0, 0)) ? { do: 'case', case: c, kind: 'in', at, to: rules[1].slice(-1) === 'R' ? 'F25' : 'F21', ...more } : { do: 'none', part: 'side' };
  }
  // none on top: a side edge with the wrong upper half, to the front right
  const s = SIDES.find(n => !home(see(n, 0), 'F25')), c = cases.find(x => ways(x).slice(1).some(l => all(l, see(s, 0))));
  if (!c) return { do: 'none', part: 'side' };
  return s ? { do: 'hold', part: 'side', moves: Y[s], out: true, at: 'F25', side: s } : { do: 'case', part: 'side', case: c, kind: 'out', at: 'F25' };
}

/** 6b: the front and back edges from the store (left and right), then the last two. wrong: the halves that aren't home. */
function edges(cases, see, wrong) {
  const swap = cases.find(c => c.moves === 'u'), last = cases.filter(c => c !== swap && c.check[0].length > 2), one = cases.filter(c => c !== swap && !last.includes(c)), now = see(0, 0);
  const whole = ids => ids.every(id => !wrong.includes(id)), part = 'white';
  if (wrong.length === 2) return swap.check.some(l => all(l, now)) ? { do: 'case', part, case: swap, kind: 'swapped', at: wrong } : { do: 'none', part };
  const store = whole(['U41', 'U21', 'U45', 'U25']);
  if (!store && whole(['U54', 'U52', 'U14', 'U12'])) return { do: 'hold', part, moves: ['y'], last: true };
  const list = store ? last : one, more = { part, last: store };
  for (const s of [0, 2]) for (const c of list) if (all(c.check[0], see(s, 0))) {
    // where it is: "U41 = U", "L14 = F"; where it goes: in part 2 the good half at the back right (U14) means the front's right half
    const at = c.check[0].map(first).find(id => id[0] === 'U'), to = store ? (c.check[0][2].startsWith('U14') ? 'U54' : 'U52') : upTo(c.check[1][0]);
    return s ? { do: 'hold', moves: Y[2], at, to, side: s, ...more } : { do: 'case', case: c, kind: 'in', at, to, ...more };
  }
  // none in the store (or: all four are wrong): any picture's moves for a wrong place in front
  for (const s of [0, 2]) for (const c of list) if (all(c.check[1], see(s, 0))) return s ? { do: 'hold', moves: Y[2], out: true, at: upTo(c.check[1][0]), side: s, ...more } : { do: 'case', case: c, kind: 'out', at: upTo(c.check[1][0]), ...more };
  return { do: 'none', part };
}

/** 6c: fill the side faces one at a time from the top. */
function centres(cases, see, mine) {
  const part = 'centres', full = s => SPOTS.every(k => fits(see(s, 0), 'F' + k)), left = SIDES.filter(s => !full(s));
  if (!left.length) return { do: 'done', part };
  const next = [0, 1, 2, 3].find(s => !full(s)), kept = left.find(s => see(s, 0)('F33') === mine), s = kept ?? next, face = see(s, 0)('F33'), more = { part, face };
  const wrong = cases.filter(c => all(c.check[1], see(s, 0)));
  for (const u of SIDES) for (const c of wrong) if (all(c.check[0], see(s, u))) {
    const at = first(c.check[0][1]), to = first(c.check[0][0]);
    return s ? { do: 'hold', moves: Y[s], back: kept !== undefined, ...more } : u ? { do: 'set', moves: U[u], case: c, at, to, ...more } : { do: 'case', case: c, kind: 'in', at, to, ...more };
  }
  // none on top: it is on a side face that isn't done yet; from there it goes up
  const kinds = new Set(wrong.map(c => kindOf(first(c.check[0][1]))));
  for (const t of left) if (t !== s) for (const c of cases) if (kinds.has(kindOf(first(c.check[0][1]))) && see(t, 0)(first(c.check[0][0])) === face && all(c.check[1], see(t, 0))) return t ? { do: 'hold', moves: Y[t], at: first(c.check[0][0]), side: t, fetch: true, ...more } : { do: 'case', case: c, kind: 'out', at: first(c.check[0][0]), fetch: true, ...more };
  return { do: 'none', part };
}
/** An X-centre (corner of the nine) or a T-centre */
const kindOf = id => (id.slice(1).split('').some(k => k === '3') ? 't' : 'x');
