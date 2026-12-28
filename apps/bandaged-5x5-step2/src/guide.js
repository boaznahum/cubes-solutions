// Turns the solution (engine.js) into steps for the reader. Every step: what is said, what to turn, what to see.
// acts: in order, a sentence, or {move, say}: the sentence first, and when it is over the turn.
// tries: the cases to look at, one by one: its name while its outlines (all) fade in, time to look, then the answer (say, with marks: what decides it).
//       or {say, marks}: these outlines fade in while it is said (rest: then time to look); {marks} alone: they fade to these; {rest}: time to look.
// tile: in the steps with a case's moves, where the orange tile lies before them; its outline stays on it while it moves.
// tiles: the same for more than one tile (steps 3 and 4). along: outlines that go with one turn. part: 3, 4 or 5; step 2 has none. before, pale: guide5.js.
// open: the outlines before the first case, only the orange tile.
// Two ways. "learn" walks the recipe stop by stop, also where nothing fits. "quick" goes straight to the case that fits.
import { slots } from './slot.js';
import { far } from './arrows.js';
import { search } from './engine.js';
import { UP, moved, pieceOf, yellowLayer } from './cube.js';
import { NAMES } from './assemble.js';
import { part, partOf, SAY34, SAY_Y } from './guide34.js';
import { part1, SAY1 } from './guide1.js';
import { part5, SAY5 } from './guide5.js';
import { part6, SAY6 } from './guide6.js';
import { FIRST } from './layers.js';

const NUMBER = [, 'one', 'two', 'three', 'four', 'five', 'six', 'seven'], NTH = [, 'first', 'second', 'third', 'fourth', 'fifth', 'sixth'];

// Every sentence is one of a limited number, so that each can be a sound file (build/voice_list.mjs lists them all).
export const SAY = {
  cube: { photos: 'This is your cube.', hand: 'This is your cube.', bank: 'This is the cube you chose.', scramble: 'This is the scrambled cube.' },
  facing: name => `The yellow face is on top, the ${name} face is in front.`,
  down: n => (n === 1 ? 'One long tile is not in place yet.' : `${n} long tiles are not in place yet.`),
  // of the tiles that are not in place: how many lie at the top, on yellow, and how many are at the bottom
  at: (where, k, n) => (n === 1 ? `It is at the ${where}.` : k === n ? `All of them are at the ${where}.` : `${NUMBER[k][0].toUpperCase()}${NUMBER[k].slice(1)} at the ${where}.`),
  plan: { learn: 'We go over the cases one by one, until one fits. Green cases first.', quick: 'We go straight to the case that fits.' },
  skip: 'We look only at the cases for the tiles in front, and skip the others.',
  start: 'Press Next to start.',
  only: colour => `Now only the ${colour} cases.`,
  dw: 'Turn Dw: the bottom two layers.',
  dwBack: 'Turn Dw once more: the bottom is back where it was.',
  y: 'Then turn the whole cube, y: like U, so the right face comes to the front.',
  hold: name => `The ${name} face is in front now.`,
  empty: 'No tile to check in front.',
  source: 'There is one tile to check in front, highlighted in pink.',
  emptyFor: colour => `No tile in front is one for the ${colour} cases.`,
  several: n => `There are ${NUMBER[n]} tiles to check in front. We take them one by one.`,
  nth: n => (n === 1 ? 'The first tile, highlighted in pink.' : `Now the ${NTH[n]} tile, highlighted in pink.`),
  look: n => `Look at case ${n}.`,
  no: n => `Case ${n} doesn't fit.`,
  cyanFull: 'A tile stands in the cyan slot.',
  purpleFull: 'A tile stands in the purple slot.',
  purpleEmpty: 'The purple slot is empty.',
  redFull: 'A tile lies in a red outline.',
  yes: n => `Case ${n} fits.`,
  title: t => t.replace(/\.?$/, '.'),
  turnTo: { ...SAY_Y, Dw: 'Turn Dw: the bottom two layers.', Dw2: 'Turn Dw2: the bottom two layers, twice.', "Dw'": "Turn Dw': the bottom two layers, the other way." },
  stay: 'The cube is held right already.',
  moves: 'Now do the moves.',
  move: m => `${m}.`,
  again: 'Good. Start again with green.',
  done: 'All eight long tiles are up. Step 2 is done.',
  none: SAY34.noCase,
  ...SAY34,
  ...SAY5,
  ...SAY6,
  ...SAY1,
};
const TIMES = [[], [''], ['2'], ["'"]];
const short = (m, n) => TIMES[n].map(t => m + t);

/** The page's outlines. red: which of the red ones; left out: only the orange tile. */
function marks(picture, red) {
  const out = [{ place: picture.tile, colour: 'orange' }];
  if (!red) return out;
  if (picture.free) out.push({ place: picture.free, colour: 'cyan' });
  if (picture.alsofree || picture.occupied) out.push({ place: picture.alsofree || picture.occupied, colour: 'purple' });
  return [...out, ...red.map(place => ({ place, colour: 'red' }))];
}
/** Why a case doesn't fit, as the page's own questions. */
function reason({ picture, found }) {
  if (found.cyan === false) return SAY.cyanFull;
  if (found.purple === false) return picture.occupied ? SAY.purpleEmpty : SAY.purpleFull;
  return SAY.redFull;
}
/** The colour of the outline that this reason speaks of. */
const whyOf = ({ found }) => (found.cyan === false ? 'cyan' : found.purple === false ? 'purple' : 'red');
function checks({ picture, found }) {
  const out = [];
  if (picture.free) out.push({ ok: found.cyan, text: 'The cyan slot is free' });
  if (picture.alsofree) out.push({ ok: found.purple, text: 'The purple slot is free' });
  if (picture.occupied) out.push({ ok: found.purple, text: 'A tile stands in the purple slot' });
  out.push({ ok: !found.red.length, text: 'Every red outline is empty' });
  return out;
}

/** Every way the cube looked up to step `at`, the newest first: {step, done, cube}. done = how many turns of that step were made.
 *  For a reader who is lost: they compare, and go on from the one that is theirs. */
export function history(steps, at) {
  const out = [], look = c => JSON.stringify([c.colours, c.tiles]);
  for (let i = at; i >= 0; i--) for (let done = steps[i].turn.length; done >= 0; done--) {
    const cube = steps[i].cube.copy().turn(steps[i].turn.slice(0, done).join(' '));
    if (!out.length || look(out[out.length - 1].cube) !== look(cube)) out.push({ step: i, done, cube });
  }
  return out;
}

/** Does a sub-step begin with this screen (#84)? A sub-step is one thing that the reader wants to reach, a round: the words before it, the turns of the cube, the setup, the moves and the words after them.
 *  The opening of a step is one of its own, and so is its ending ("Step 3 is done"). Every screen is in one. */
export const starts = (steps, i) => { const s = steps[i], p = steps[i - 1], same = s.opens ? s.opens === p?.opens : p && !p.opens && s.round === p.round; return !p || !same || !!s.ends || !!p.ends; };
/** The way can change during a solve: "learn", or "learn.12.quick" = step by step, and from round 12 on advanced. What came before stays as it was played:
 *  the two ways don't always make the same turns (the white cross), so the rest must start from the reader's own cube. */
export const wayAt = (way, round) => { const l = way.split('.'); let now = l[0]; for (let i = 1; i < l.length; i += 2) if (+l[i] <= round) now = l[i + 1]; return now; };
export const changed = (way, round, to) => { const l = way.split('.'), out = round ? [l[0]] : [to]; for (let i = 1; round && i < l.length; i += 2) if (+l[i] < round) out.push(l[i], l[i + 1]); return out[out.length - 1] === to ? out.join('.') : [...out, round, to].join('.'); };
export const isWay = t => /^(learn|quick)(\.\d+\.(learn|quick))*$/.test(t);

/** The arrows of a row of moves (#14): from each orange piece to the place where the row leaves it, at the last sentence before the first turn. Step 4 has its own (guide34.js).
 *  A piece has two or three squares: the arrow takes one that is in view before and after, and the shortest way. A piece that comes back to its place has none, also when it takes several rows (the corners of step 5 that turn). */
function pointed(s) {
  if (!s.sequence || s.at || s.place?.id === 'twist' || s.acts.some(a => a.arrows)) return s;
  const from = s.tiles || (s.tile ? [s.tile] : (s.before || []).filter(m => m.colour === 'orange' && !m.only).map(m => m.place)), first = s.acts.findIndex(a => a.move), seen = id => 'FRU'.includes(id[0]);
  const arrows = from.filter(p => !pieceOf(p.split(' ')[0]).includes(s.sequence.reduce(moved, p).split(' ')[0])).map(p => {
    const ways = (p.includes(' ') ? [p] : [p, ...pieceOf(p).filter(id => id !== p)]).map(a => [a, s.sequence.reduce(moved, a)]), cost = ([a, b]) => 100 * (!seen(a) + !seen(b)) + far(a, b);
    return ['tile', ...ways.sort((a, b) => cost(a) - cost(b))[0]];
  });
  if (!arrows.length || first < 0) return s;
  const piece = id => pieceOf(id.split(' ')[0]);
  for (const a of arrows) if (arrows.some(b => piece(b[1]).includes(a[2].split(' ')[0]) && piece(b[2]).includes(a[1].split(' ')[0]))) a[3] = 'swap';
  const at = first && !s.acts[first - 1].marks && !s.acts[first - 1].rest ? first - 1 : first;
  return { ...s, acts: s.acts.map((a, i) => (i === at ? { ...(typeof a === 'string' ? { say: a } : a), arrows } : a)) };
}
/** All steps from this cube to the end: step 2 (unless it is done), then 3 and 4 (guide34.js), 5 (guide5.js) and 6 (guide6.js). later: the cases of steps 3 to 6 (page.js);
 *  without them only step 2; without those of step 6 up to step 5, without those of step 5 up to step 4. Each: {round, cube (before the turn), turn: [moves], title, lines, say, marks, wait, ...} */
export const script = (...of) => slots(all(...of));
function all(start, cases, way, from = 'photos', later = null) {
  const steps = [], cube = start.copy(), downOf = c => c.look().filter(t => !UP.includes(t));
  let round = 0;
  const slow = () => wayAt(way, round) === 'learn';
  const step = one => { const s = pointed(one), before = cube.copy(), turn = s.acts.filter(a => a.move).map(a => a.move); turn.forEach(m => cube.turn(m)); steps.push({ round, lines: [], marks: [], wait: true, ...s, turn, cube: before, after: cube.copy() }); };
  const known = new Set(), opening = (say, first) => step({ title: { bank: 'The cube you chose', scramble: 'The scrambled cube' }[from] || 'Your cube', opens: 'cube', acts: [SAY.cube[from], { rest: true }, SAY.facing(NAMES[cube.colours.F33]), ...say], first });
  let begin2 = 0;                                                   // the round in which step 2 begins
  if (later?.[1] && !yellowLayer(cube)) {
    opening([SAY.first1, SAY.start], 1);      // (first: with which step this cube begins)
    if (!part1({ cube, step, next: () => { round++; }, slow, later, known })) return steps;
    step({ ends: true, title: 'Step 1 is done', place: { part: 1 }, acts: [SAY.over[1]], lines: [{ ok: true, text: `The ${FIRST}, is done.` }], part: 1 });
    round++; begin2 = round;
  }
  while (downOf(cube).length) {
    const n = downOf(cube).length, here = cube.copy();
    const { stops, fit } = search(cases, (side, dw) => { const c = here.copy(); for (let i = 0; i < side; i++) c.turn('y'); for (let i = 0; i < dw; i++) c.turn('Dw'); return c.look(); });
    const orange = downOf(cube).map(place => ({ place, colour: 'orange' })), high = m => m.place.split(' ').every(s => s[0] === 'U');
    const groups = [['top', orange.filter(high)], ['bottom', orange.filter(m => !high(m))]].filter(([, g]) => g.length);
    // the start is slow: only the cube, how it is held, then the tiles that are not in place, and the cube is clean again before the search
    if (round === begin2) {
      const look = [{ say: SAY.down(n), marks: orange, rest: true }, ...groups.map(([w, g]) => ({ say: SAY.at(w, g.length, n), marks: g, rest: true })), { marks: [] }, SAY.plan[slow() ? 'learn' : 'quick'], ...(slow() ? [SAY.skip] : [])];
      if (!round) opening([...look, SAY.start]); else step({ opens: 2, title: 'Step 2', place: { part: 2 }, acts: [SAY.part[2], ...SAY.goal[2], ...look] });
    }
    else step({ title: n === 1 ? '1 tile not in place yet' : `${n} tiles not in place yet`, acts: [SAY.again, SAY.down(n)], marks: orange, wait: false, lines: [{ text: 'Pink: ' + groups.map(([w, g]) => `${g.length} at the ${w}`).join(', ') + '.' }] });
    if (!fit) { step({ title: 'No case fits', acts: [SAY.none], lines: [{ text: 'Check the photos: is every long tile where it is on your cube?' }], end: true }); return steps; }
    if (slow()) stops.forEach((s, i) => {
      const acts = [], place = { colour: s.colour, side: s.side, dw: s.dw };
      if (i && s.dw) acts.push({ move: 'Dw', say: SAY.dw });
      if (i && !s.dw) acts.push({ move: 'Dw', say: SAY.dwBack }, { move: 'y', say: SAY.y });
      const turn = acts.map(a => a.move);
      if (i && !s.dw && !s.side) acts.push(SAY.only(s.colour));
      if (!s.dw) acts.push(SAY.hold(NAMES[cube.copy().turn(turn.join(' ')).colours.F33]));
      const title = turn.length ? 'Turn ' + turn.join(' ') : 'Look at the front';
      // blue and grey look at fewer tiles: one that is down can show in front and still not be theirs
      const none = s.colour !== 'green' && stops.find(x => x.side === s.side && x.dw === s.dw).sources.length ? SAY.emptyFor(s.colour) : SAY.empty, many = s.sources.length;
      if (!many) { step({ title, acts: [...acts, none], place, lines: [{ ok: false, text: none }] }); return; }
      // one step for every tile that shows in front: its cases from the top, each with its own outlines
      const seen = [...new Set(s.tried.map(t => t.source))], told = [];      // told: the lines of the tiles before, the newest on top
      seen.forEach((source, k) => {
        const mine = s.tried.filter(t => t.source === source), last = mine[mine.length - 1];
        const tries = mine.filter(t => !t.found.fits).map(t => ({ number: t.number, say: [SAY.no(t.number), reason(t)], all: marks(t.picture, t.picture.red), line: { ok: false, text: `Case ${t.number}: ${reason(t)}`, marks: marks(t.picture, t.found.red), why: whyOf(t) } }));
        // more than one tile: said at the start, with all of them in orange, and then one by one
        const all = s.sources.map(tile => ({ place: tile, colour: 'orange' })), one = marks(mine[0].picture);
        const words = [...(k ? [] : acts), ...(!k && many > 1 ? [{ say: SAY.several(many), marks: all, rest: true }] : []), { say: many > 1 ? SAY.nth(k + 1) : SAY.source, marks: one }], name = k ? `Tile ${k + 1} of ${many} in front` : title;
        if (last.found.fits) show({ fit: last }, words, tries, place, name, [...told]);
        else step({ title: name, acts: words, place, ...list(tries, told), open: marks(mine[0].picture), marks: marks(mine[0].picture) });
        told.unshift({ text: `Tile ${k + 1}`, head: true }, ...tries.map(t => t.line).reverse());
      });
    });
    else {
      const turn = [...short('y', fit.side), ...short('Dw', fit.dw)];
      show(fit, [...(turn.length ? turn.map(m => ({ move: m, say: SAY.turnTo[m] })) : [SAY.stay]), { say: SAY.source, marks: marks(fit.fit.picture) }], [], { colour: fit.colour, side: fit.side, dw: fit.dw }, turn.length ? 'Turn ' + turn.join(' ') : 'Hold it as it is');
    }
    const { number, title, colour, picture } = named(fit.fit), moves = picture.moves.split(' '), all = { number, name: title, colour }, lines = [{ ok: true, text: `Case ${number} fits` }];
    const at = moves.reduce((l, m) => [...l, moved(l[l.length - 1], m)], [picture.tile]), orangeAt = k => [{ place: at[k], colour: 'orange' }];      // where the tile lies after each move
    if (slow()) moves.forEach((m, i) => step({ title: m, big: true, acts: [...(i ? [] : [SAY.moves]), { move: m, say: SAY.move(m) }], place: { ...all }, lines, sequence: moves, at: i, tile: at[i], marks: orangeAt(i + 1) }));
    else step({ title: moves.join(' '), big: true, acts: [SAY.moves, ...moves.map(m => ({ move: m, say: SAY.move(m) }))], together: true, place: { ...all }, lines, sequence: moves, tile: at[0], marks: orangeAt(moves.length) });
    round++;
  }
  const over = { lines: [{ ok: true, text: 'All 8 long tiles are up.' }] };
  if (!later) { step({ ends: true, title: 'Step 2 is done', acts: [SAY.done], ...over, end: true, done: true }); return steps; }
  if (round) step({ ends: true, title: 'Step 2 is done', acts: [SAY.done], ...over });
  else opening([SAY.start]);
  const to = later[6] ? 6 : later[5] ? 5 : 4;
  for (let n = partOf(cube, later); n <= to; n++) {
    if (!({ 5: part5, 6: part6 }[n] || ((...a) => part(n, ...a)))({ cube, step, next: () => { round++; }, slow, later, known })) return steps;
    step({ ends: true, title: `Step ${n} is done`, place: { part: n }, acts: [SAY.over[n]], lines: [{ ok: true, text: ['All 8 long tiles are home.', 'The yellow side is done.', 'Nine squares of each face are right.', 'Every face has one colour.'][n - 3] }], part: n, ...(n === 5 ? { pale: 'all' } : {}), ...(n === to ? { end: true, done: true } : {}) });
  }
  if (!steps[steps.length - 1].done) step({ ends: true, title: `Step ${to} is done`, place: { part: to }, acts: [SAY.over[to]], part: to, end: true, done: true });
  return steps;

  function named(f) { const c = cases.find(x => x.number === f.number); return { number: c.number, title: c.title, colour: c.colour, picture: f.picture }; }
  /** The cases of this step over those of the tiles before, the newest on top. Each case knows its lines: row, rows. */
  function list(tries, told) {
    const lines = [], out = [];
    for (const t of [...tries].reverse()) { const mine = t.line ? [t.line] : t.more; out.unshift({ ...t, row: lines.length, rows: mine.length }); lines.push(...mine); }
    return { tries: out, lines: [...lines, ...told] };
  }
  function show(s, acts, tries, place, title, told = []) {
    const c = named(s.fit), all = marks(c.picture, c.picture.red);
    const yes = { number: c.number, all, say: [SAY.yes(c.number), SAY.title(c.title)], more: [{ ok: true, text: `Case ${c.number} fits` }, ...checks(s.fit).map(x => ({ ...x, small: true }))] };
    step({ title, acts, place: { ...place, number: c.number, name: c.title }, ...list([...tries, yes], told), open: marks(c.picture), marks: all });
  }
}
