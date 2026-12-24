// Turns the solution (engine.js) into steps for the reader. Every step: what to turn, what to see, what is said.
// Two ways. "learn" walks the recipe stop by stop, also where nothing fits. "quick" goes straight to the case that fits.
import { search } from './engine.js';
import { UP } from './cube.js';
import { NAMES } from './assemble.js';

// Every sentence is one of a limited number, so that each can be a sound file (build/voice_list.mjs lists them all).
export const SAY = {
  down: n => (n === 1 ? 'One long tile is down.' : `${n} long tiles are down.`),
  start: 'Look for a green case first.',
  only: colour => `Now only the ${colour} cases.`,
  dw: 'Turn Dw: the bottom two layers.',
  dwBack: 'Turn Dw once more: the bottom is back where it was.',
  y: 'Then turn the whole cube, y: like U, so the right side comes to the front.',
  hold: name => `The ${name} side is in front now.`,
  empty: 'No long tile that is down shows in front.',
  source: 'A tile that is down shows in front: orange.',
  another: 'Another tile that is down shows in front.',
  no: n => `Case ${n} doesn't fit.`,
  cyanFull: 'A tile stands in the cyan slot.',
  purpleFull: 'A tile stands in the purple slot.',
  purpleEmpty: 'The purple slot is empty.',
  redFull: 'A tile lies in a red outline.',
  yes: n => `Case ${n} fits.`,
  title: t => t.replace(/\.?$/, '.'),
  turnTo: { y: 'Turn the whole cube, y: like U, so the right side comes to the front.', y2: 'Turn the whole cube twice, y2: the back comes to the front.', "y'": "Turn the whole cube back, y': the left side comes to the front.", Dw: 'Turn Dw: the bottom two layers.', Dw2: 'Turn Dw2: the bottom two layers, twice.', "Dw'": "Turn Dw': the bottom two layers, the other way." },
  stay: 'The cube is held right already.',
  moves: 'Now do the moves.',
  move: m => `${m}.`,
  again: 'Good. Start again with green.',
  done: 'All eight long tiles are up. Step 2 is done.',
  none: 'The guide has no case for this cube.',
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

/** All steps from this cube to the end of step 2. Each: {round, cube (before the turn), turn: [moves], title, lines, say, marks, wait, ...} */
export function script(start, cases, way) {
  const steps = [], cube = start.copy(), downOf = c => c.look().filter(t => !UP.includes(t));
  let round = 0;
  const step = s => { const before = cube.copy(); (s.turn || []).forEach(m => cube.turn(m)); steps.push({ round, turn: [], lines: [], marks: [], wait: true, ...s, cube: before, after: cube.copy() }); };
  while (downOf(cube).length) {
    const n = downOf(cube).length, here = cube.copy();
    const { stops, fit } = search(cases, (side, dw) => { const c = here.copy(); for (let i = 0; i < side; i++) c.turn('y'); for (let i = 0; i < dw; i++) c.turn('Dw'); return c.look(); });
    step({ title: n === 1 ? '1 tile is down' : `${n} tiles are down`, say: [...(round ? [SAY.again] : []), SAY.down(n), ...(round ? [] : [SAY.start])], marks: downOf(cube).map(place => ({ place, colour: 'orange' })), wait: !round, lines: [{ text: 'Orange: every long tile that is still down.' }] });
    if (!fit) { step({ title: 'No case fits', say: [SAY.none], lines: [{ text: 'Check the photos: is every long tile where it is on your cube?' }], end: true }); return steps; }
    if (way === 'learn') stops.forEach((s, i) => {
      const say = [], turn = [], place = { colour: s.colour, side: s.side, dw: s.dw };
      if (i && s.dw) { turn.push('Dw'); say.push(SAY.dw); }
      if (i && !s.dw) { turn.push('Dw', 'y'); say.push(SAY.dwBack, SAY.y); }
      if (i && !s.dw && !s.side) say.push(SAY.only(s.colour));
      if (!s.dw) say.push(SAY.hold(NAMES[cube.copy().turn(turn.join(' ')).colours.F33]));
      const title = turn.length ? 'Turn ' + turn.join(' ') : 'Look at the front';
      if (!s.sources.length) { step({ title, turn, say: [...say, SAY.empty], place, lines: [{ ok: false, text: SAY.empty }] }); return; }
      // one step for every tile that shows in front: its cases from the top, each with its own outlines
      const seen = [...new Set(s.tried.map(t => t.source))];
      seen.forEach((source, k) => {
        const mine = s.tried.filter(t => t.source === source), last = mine[mine.length - 1];
        const tries = mine.filter(t => !t.found.fits).map(t => ({ say: [SAY.no(t.number), reason(t)], marks: marks(t.picture, t.found.red), line: { ok: false, text: `Case ${t.number}: ${reason(t)}` } }));
        const first = k ? [] : turn, words = [...(k ? [] : say), k ? SAY.another : SAY.source], name = k ? 'Another tile in front' : title;
        if (last.found.fits) show({ fit: last }, first, words, tries, place, name);
        else step({ title: name, turn: first, say: words, tries, place, lines: tries.map(t => t.line), marks: marks(mine[0].picture) });
      });
    });
    else {
      const turn = [...short('y', fit.side), ...short('Dw', fit.dw)];
      show(fit, turn, turn.length ? turn.map(m => SAY.turnTo[m]) : [SAY.stay], [], { colour: fit.colour, side: fit.side, dw: fit.dw }, turn.length ? 'Turn ' + turn.join(' ') : 'Hold it as it is');
    }
    const { number, title, colour, picture } = named(fit.fit), moves = picture.moves.split(' '), all = { number, name: title, colour };
    if (way === 'learn') moves.forEach((m, i) => step({ title: m, big: true, turn: [m], say: i ? [SAY.move(m)] : [SAY.moves, SAY.move(m)], place: { ...all }, sequence: moves, at: i }));
    else step({ title: moves.join(' '), big: true, turn: moves, say: [SAY.moves, ...moves.map(SAY.move)], together: true, place: { ...all }, sequence: moves });
    round++;
  }
  step({ title: 'Step 2 is done', say: [SAY.done], lines: [{ ok: true, text: 'All 8 long tiles are up.' }], end: true, done: true });
  return steps;

  function named(f) { const c = cases.find(x => x.number === f.number); return { number: c.number, title: c.title, colour: c.colour, picture: f.picture }; }
  function show(s, turn, say, tries, place, title) {
    const c = named(s.fit), all = marks(c.picture, c.picture.red);
    if (way !== 'learn') say.push(SAY.source);
    const yes = { say: [SAY.yes(c.number), SAY.title(c.title)], marks: all };
    step({ title, turn, say, tries: [...tries, yes], place: { ...place, number: c.number, name: c.title }, lines: [...tries.map(t => t.line), { ok: true, text: `Case ${c.number} fits: ${c.title}` }, ...checks(s.fit).map(x => ({ ...x, small: true }))], marks: all });
  }
}
