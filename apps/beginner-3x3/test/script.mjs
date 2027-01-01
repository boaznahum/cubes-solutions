// The steps for the reader, for random cubes in both ways:   node test/script.mjs [N, 60 if left out] [show]      show: prints one cube's steps
// Do they lead to the solved cube? Are the outlines where the words say, does nothing follow twice, and is every sentence one that has a sound file?
import fs from 'node:fs';
import { Cube, PLACE, PLACES, SOLVED, SPIN, quarters, spec, square } from '../src/cube.js';
import { carried, movedTo } from '../src/draw.js';
import { NAMES } from '../src/legal.js';
import { drawn } from '../src/arrows.js';
import { SAY, held, history, script } from '../src/guide.js';
import { readPage } from '../src/page.js';
import { simple } from '../src/simple.js';
import { real, startOf } from '../src/colours.js';
import { sentences } from '../build/voice_list.mjs';
import { broken } from './rules.mjs';
const { cases } = readPage(fs.readFileSync(new URL('../../../guides/beginner-3x3/index.html', import.meta.url), 'utf8')), WAYS = { beginner: simple(cases), advanced: cases };
const N = +(process.argv[2] || 60), show = process.argv[3], bad = {}, used = new Set(), all = new Set(sentences(cases)), sounds = all, wrong = t => { bad[t] = (bad[t] || 0) + 1; };
const crosses = []; let rows = 0;
// The arrows: does the algorithm do what they show? And has each algorithm of these cases its arrows, before its first turn?
const ARROWS = 'corner-in corner-out middle-in middle-out cross-up swap sides places places-none twist'.split(' '), arrowed = {};
const near = (p, at) => [...at].some(f => Math.hypot(...PLACE[square(at, f)].map((v, i) => v + SPIN[square(at, f)][i] * .6 - p[i])) < 1), centre = p => 'UFR'.split('').find(f => Math.hypot(...PLACE[f + 22].map((v, i) => v * 1.6 - p[i])) < .2);
function arrows(steps, way) {
  steps.forEach((s, i) => {
    const has = s.acts.filter(a => a.arrows), row = s.rule && ARROWS.includes(s.rule.case) && s.sequence && s.sequence.length > 1 && s.turn.length && !(s.at > 0), again = s.rule && s.rule.case === 'twist' && !/^1 of/.test(s.sum), whole = s.turn.filter(m => /[xyz]/.test(m)).length;
    const brings = 'cross corners middle up sides twist'.split(' ').includes(s.stage) && (s.turn.length === 1 || s.name === 'The next corner') && !whole && !(s.at >= 0) && s.name !== 'The last turn';      // one turn that brings something to where it must be
    if (has.length !== whole + (row && !again || brings ? 1 : 0)) return wrong(`${way}: ${has.length} acts with arrows in ${s.stage} ${s.rule && s.rule.case}: ${s.title}`);
    for (const act of has) {
      const k = s.acts.indexOf(act), next = s.acts.slice(k).find(a => a.move), was = s.cube.copy().turn(s.acts.slice(0, k).filter(a => a.move).map(a => a.move).join(' ')), now = was.copy(), layer = act.arrows[0][0] === 'layer', times = s.rule && s.rule.case === 'twist' ? s.rule.parts.length : 1;
      if (!layer && s.acts.slice(0, k).some(a => a.move)) wrong('the arrows come after the first turn');
      for (let n = 0; n < times; n++) now.turn(layer ? next.move : s.sequence.join(' '));
      const top = was.see('U', 'U'), goes = (a, b) => was.piece(a) === now.piece(b), outlines = s.acts.slice(0, k + 1).filter(a => a.marks).pop()?.marks || s.before;
      for (const [kind, a, ...b] of act.arrows) {
        const true_ = { swap: () => goes(a, b[0]) && goes(b[0], a), round: () => [a, ...b].every((x, k, l) => goes(x, l[(k + 1) % l.length])), in: () => goes('UF', a > 0 ? 'FR' : 'FL') && now.see(a > 0 ? 'FR' : 'FL', 'F') === was.see('UF', 'F'), pop: () => goes('FR', 'UB'),
          layer: () => { const l = drawn([['layer', a, ...b]])[0].pts, first = l[0], end = l[l.length - 1], double = a.endsWith('2');      // its two ends: is the end where the piece (or the face) goes, and the start where it was? (A row of D, L or B begins where it is first seen.)
            const turn = l.slice(1).reduce((t, p, k) => { const [x, y] = [0, 1, 2].filter(i => i !== spec(a)[0]), d = Math.atan2(p[y], p[x]) - Math.atan2(l[k][y], l[k][x]); return t + Math.atan2(Math.sin(d), Math.cos(d)); }, 0) * (spec(a)[0] === 1 ? -1 : 1);      // the way round is the way of the turn on the screen
            if (a !== next.move || b[0] && Math.sign(turn) !== Math.sign(quarters(a))) return false;
            if (!b[0]) { const [, face, to] = /(?:the (right|back|left) face|white|yellow|blue|green|red|orange) comes to the (front|top)/.exec(act.say) || [], t = { front: 'F', top: 'U' }[to];      // it ends where the sentence says that the face comes to, and that face really comes there
              const i = spec(a)[0], [x, y] = [[1, 2], [2, 0], [0, 1]][i], round = l.slice(1).reduce((s, p, k) => s + Math.sign(l[k][x] * p[y] - l[k][y] * p[x]), 0), up = end[x] + end[y] > 1;      // the ring (#260): about the axis of the turn, its way, its head where the reader looks
              return !!t && Math.sign(round) === Math.sign(quarters(a)) && Math.abs(end[i]) > 1.6 && up && now.see(t, t) === (face ? was.see(face[0].toUpperCase(), face[0].toUpperCase()) : was.see('D', 'D')); }
            let to = b[0]; for (let i = 0; i < (b[1] || 1); i++) to = movedTo(to, a); if (b[1]) { if (s.turn.length !== b[1] || s.turn.some(m => m !== a) || s.after.piece(to) !== was.piece(b[0])) return false; } else if (!goes(b[0], to)) return false; if (s.stage === 'twist' && to !== 'UFR') return false; return true && near(end, to) && (near(first, b[0]) || 'DLB'.includes(a[0])) && (outlines.some(m => m.at === b[0]) || s.stage === 'up' && !outlines.length || s.stage === 'cross' && a[0] === 'U'); },
          rise: () => goes('DFR', 'UFR') && was.see('DFR', a) === top && now.see('UFR', 'U') === top && near(drawn([['rise', a]])[0].pts[0], 'DFR') && near(drawn([['rise', a]])[0].pts.at(-1), 'UFR'), tip: () => goes('DFR', 'DFR') && was.see('DFR', 'D') === top && now.see('DFR', 'R') === top, down: () => goes(a, b[0]) && outlines.some(m => m.at === a) && a[0] === 'U' && b[0][0] === 'D',
          roll: () => was.see(a, b[0]) === top && now.see(a, 'U') === top, go: () => a !== b[1] && goes(a, b[1]) && was.see(a, b[0]) === top && now.see(b[1], b[2]) === top && !!drawn([['go', a, ...b]])[0].over === ((b[0] === 'U') !== (b[2] === 'U')) && outlines.some(m => m.at === a && m.colour === 'orange') }[kind]();
        if (!true_) wrong(`${way}: the arrow ${kind} ${a} ${b} is not what ${layer ? next.move : s.sequence.join(' ')} does`);
      }
      if (s.rule && s.rule.case === 'cross-up' && !layer && (act.arrows.length !== 3 || ['UF', 'UR', 'UB', 'UL'].filter(at => was.piece(at) !== now.piece(at)).some(at => !act.arrows.some(x => x[1] === at)))) wrong('the yellow cross: not an arrow for each of the three edges that move');
      if (way === 'beginner' && s.rule && s.rule.case === 'cross-up' && !layer && s.sequence.join(' ') !== "F U R U' R' F'") wrong('the yellow cross in Beginner: another row than F U R U\' R\' F\' (#278)');
      if (s.rule && s.rule.case === 'cross-up' && !layer && drawn(act.arrows).filter(a => a.over).length !== 2) wrong('the yellow cross: not two edges that turn over');
      const key = layer ? `${way} ${act.arrows[0][2] ? s.stage : 'the whole cube'} layer` : `${way} ${s.rule.case} ${act.arrows.map(a => a.join('-')).join(' ')}`; arrowed[key] = (arrowed[key] || 0) + 1;
    }
  });
}
// Boaz's own cube (2026-12-25): two opposite white edges swapped, the rest of the cross done. It must be his nine turns, with U' twice, not joined
{
  const cube = held(new Cube(SOLVED).turn('x2 U')).turn("U'").turn("R U R' U' R' F R2 U' R' U' R U R' F'");      // (it swaps two corners too)
  for (const way of Object.keys(WAYS)) {
    if (startOf(cube, way) !== (way === 'advanced' ? 'Y' : 'W')) wrong(`${way}: Boaz's own cube: from ${startOf(cube, way)}`);      // (its yellow layer is done)
    const steps = script(cube, WAYS[way], way, { base: 'W' }), got = steps.filter(s => s.stage === 'cross').flatMap(s => s.turn).filter(m => m[0] !== 'y').join(' ');
    if (got !== "U R' U' U' R U U L' U'") wrong(`${way}: Boaz's own cube: ${got}`);
    if (!steps[steps.length - 1].after.solved()) wrong(`${way}: Boaz's own cube is not solved`);
  }
}
let seed = 7; const rnd = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) % n; };
const total = { beginner: [0, 0, 0], advanced: [0, 0, 0] };
for (let n = 0; n < N; n++) {
  // also cubes that are partly solved: the last turns of a solution
  let cube = new Cube(SOLVED).turn(Array.from({ length: 30 }, () => 'UDFBRL'[rnd(6)] + ['', "'", '2'][rnd(3)]).join(' '));
  if (n % 3 === 2) { const s = script(held(cube), cases, 'advanced'), i = rnd(s.length); cube = s[i].cube; }
  for (const way of Object.keys(WAYS)) {
    const steps = script(held(cube), WAYS[way], way), end = steps[steps.length - 1];
    // all moves of a row on one page, and what they will do is said before the first of them (#259); only Step 1 goes turn by turn
    for (const s of steps) if (s.rule && ARROWS.includes(s.rule.case) && s.sequence?.length > 1 && s.turn.length) {
      rows++; const first = s.acts.findIndex(a => a.move), last = s.acts.findLastIndex(a => a.move), own = s.turn.filter(m => !/^[xyz]/.test(m)).join(' ');
      if (!s.together || !own.endsWith(s.sequence.join(' '))) wrong(`${way}: a row in pieces in ${s.stage} ${s.rule.case}: ${s.turn.join(' ')} of ${s.sequence.join(' ')}`);
      if (s.acts.slice(first, last).some(a => typeof a === 'string' || a.marks || a.say && !a.move)) wrong(`${way}: words between the moves of a row in ${s.stage} ${s.rule.case}`);
    }
    for (const t of broken(steps)) wrong(`${way}: ${t}`);
    arrows(steps, way);
    if (n % 3 !== 2) crosses.push(steps.filter(s => s.stage === 'cross').flatMap(s => s.turn).filter(m => m[0] !== 'y').length);
    if (!end.after.solved() || !end.end) wrong(`${way}: not solved at the end`);
    steps.forEach((s, i) => {
      if (i && JSON.stringify(steps[i - 1].after.colours) !== JSON.stringify(s.cube.colours)) wrong('a step does not begin where the last one ended');
      const says = s.acts.map(a => a.say || a).filter(t => typeof t === 'string');
      says.forEach(t => { used.add(t); if (!all.has(t)) wrong('no sound file for: ' + t); });
      if (!says.length && !s.turn.length) wrong(`an empty step: ${s.title}`);
      for (const m of [...s.before, ...s.marks, ...s.acts.flatMap(a => a.marks || [])]) if (!PLACES.includes(m.at)) wrong('an outline at ' + m.at);
      if (says.some(t => /orange\.$/.test(t)) && !s.acts.some(a => a.marks && a.marks.some(m => m.colour === 'orange'))) wrong('"orange" is said, nothing is orange: ' + says.join(' '));
      if (says.includes(SAY.good) && s.marks.some(m => m.colour === 'cyan' && !s.marks.some(o => o.colour === 'orange' && o.at === m.at))) wrong('"in its place" is said, but it is not');
      if (says.includes(SAY.place.cross) && !s.marks.some(m => m.colour === 'cyan' && m.at === 'UF')) wrong('the place is not at the top in front');
      if (says.includes(SAY.place.corners) && !s.marks.some(m => m.colour === 'cyan' && m.at === 'UFR')) wrong('the place is not at the front right');
    });
    // a cyan place that goes away with a turn comes back with the turn that really brings it back, and at the end of the row it is where it was
    steps.forEach(s => { let l = s.before; for (const a of s.acts) { if (a.marks) l = a.marks; if (!a.move) continue; for (const m of l) if (m.away === a.move[0] && movedTo(m.at, a.move) !== m.home) wrong(`${way}: ${s.title}: ${a.move} does not bring the place back to ${m.home}`); l = carried(l, a.move); } if (s.sequence?.length > 1 && (s.at === undefined || s.at === s.sequence.length - 1) && l.some(m => m.away)) wrong(`${way}: ${s.title}: the place is still away at the end`); });
    // the outlines: the pieces that change places are orange from the first turn to the last, and each outline stays on its own piece
    steps.forEach(s => {
      const want = { swap: 2, places: 3, 'places-none': 3 }[s.rule && s.rule.case]; if (!want || !s.sequence || s.sequence.length < 2) return;
      const first = s.acts.filter(a => a.marks).pop()?.marks || s.before, l = first.filter(m => m.colour === 'orange').map(m => s.cube.piece(m.at)).sort().join(), end = s.marks.filter(m => m.colour === 'orange').map(m => s.after.piece(m.at)).sort().join();
      if (l !== end || l.split(',').length !== want) wrong(`${way}: ${s.rule.case}: ${want} orange pieces, not ${l} and then ${end}`);
      if (s.rule.case !== 'swap') { const c = s.cube.copy().turn(s.sequence.join(' ')); if (!(s.at > 0) && first.filter(m => m.colour === 'orange').some(m => s.cube.piece(m.at) === c.piece(m.at))) wrong(`${way}: a corner that stays is orange`); }
    });
    // "I'm lost": from every look that is offered the rest leads to the end
    if (n < 6) for (const { step, done, cube: c } of history(steps, steps.length - 1)) if (!c.copy().turn([...steps[step].turn.slice(done), ...steps.slice(step + 1).flatMap(s => s.turn)].join(' ')).solved()) wrong('lost: the rest does not lead to the end');
    // the other way, from the start of any round
    const k = rnd(steps.length), at = steps.findIndex(s => s.round === steps[k].round), other = way === 'beginner' ? 'advanced' : 'beginner';
    if (steps[at].stage !== 'start') { const s = script(steps[at].cube, WAYS[other], other, { base: steps[at].base, open: { stage: steps[at].stage, intro: !!steps[at].intro } }); if (!s[s.length - 1].after.solved()) wrong('changing the way: not solved'); }
    const t = total[way]; t[0] += steps.length; t[1] += steps.filter(s => s.wait).length; t[2] += steps.flatMap(s => s.turn).length;
    if (show && !n && way === show) for (const s of steps) console.log(`${s.stage} ${s.round} ${s.count ?? ''} [${s.title}] ${s.sum || ''} ${s.acts.map(a => (a.move ? `«${a.say}» ${a.move}` : (a.say || (a.rest ? '(rest)' : a)) + (a.marks ? ' ' + a.marks.map(m => m.colour + m.at) : ''))).join(' | ')} → ${s.marks.map(m => m.colour + m.at)}${s.wait ? ' WAIT' : ''}`);
  }
}
// Advanced starts from what is done already, in every colour; Beginner from white. A change of the mode in the middle keeps the start colour
let begun = 0;
for (const base of 'WYBRGO') for (const [stage, what] of [['corners', 'cross'], ['middle', 'layer']]) for (let k = 0; k < 4; k++) {
  const all = script(held(new Cube(SOLVED).turn(Array.from({ length: 30 }, () => 'UDFBRL'[rnd(6)] + ['', "'", '2'][rnd(3)]).join(' '))), cases, 'advanced', { base: 'W' }), cube = real(all.find(s => s.stage === stage).cube, base), name = `${what} of ${base}`;
  if (startOf(cube, 'beginner') !== 'W') wrong('Beginner does not start from white');
  if (startOf(cube, 'advanced') !== base) { if (!(what === 'cross')) wrong(`${name}: starts from ${startOf(cube, 'advanced')}`); continue; }      // (two crosses can be done)
  const steps = script(cube, cases, 'advanced'), first = steps.find(s => s.turn.some(m => !/[xyz]/.test(m))), says = steps[0].acts.map(a => a.say || a).join(' '); begun++;
  if (!steps[steps.length - 1].after.solved() || steps.some(s => s.base !== base)) wrong(`${name}: not solved, or another start colour in the middle`);
  if (steps.some(s => s.stage === 'cross')) wrong(`${name}: step 1 is there`);
  if (!says.includes(`The ${what === 'cross' ? 'cross of the first layer' : 'first layer'}, the ${NAMES[base]} one, is done already. We start from it.`)) wrong(`${name}: it does not say why: ${says}`);
  if (first && steps[0].after.see('U', 'U') !== (what === 'cross' ? base : { W: 'Y', Y: 'W', B: 'G', G: 'B', R: 'O', O: 'R' }[base])) wrong(`${name}: held wrong`);
  for (const t of steps.flatMap(s => s.acts.map(a => a.say || a)).filter(t => typeof t === 'string')) { used.add(t); if (!sounds.has(t)) wrong('no sound file for: ' + t); }
  const at = steps.findIndex((s, i) => i > steps.length / 3 && s.round !== steps[i - 1].round), s = steps[at], rest = script(s.cube, WAYS.beginner, 'beginner', { base: s.base, open: { stage: s.stage, intro: !!s.intro } });
  if (!rest[rest.length - 1].after.solved() || rest.some(x => x.base !== base) || JSON.stringify(rest[0].cube.colours) !== JSON.stringify(s.cube.colours)) wrong(`${name}: changing the mode does not keep the start colour`);
  for (const t of rest.flatMap(s => s.acts.map(a => a.say || a)).filter(t => typeof t === 'string')) { used.add(t); if (!sounds.has(t)) wrong('no sound file for: ' + t); }
}
console.log(`${begun} cubes with a cross or a layer done already, in every colour`); if (begun < 36) wrong('too few of them');
for (const w of Object.keys(WAYS)) console.log(`${w}: for one cube ${total[w].map(v => Math.round(v / N)).join(' / ')} steps / times Next / turns`);
console.log(`the white cross of a random cube: ${(crosses.reduce((a, b) => a + b) / crosses.length).toFixed(1)} turns, at most ${Math.max(...crosses)}`);
if (Math.max(...crosses) > 25) wrong('the white cross needs too many turns');
console.log(`${rows} rows of moves, each on one page`); if (!rows) wrong('no row of moves was looked at');
console.log(`arrows, all true: ${Object.entries(arrowed).map(([k, v]) => `${k}: ${v}`).join(', ')}`);
console.log(`${all.size} sentences with a sound file, ${[...all].filter(t => !used.has(t)).length} not used by these cubes: ${[...all].filter(t => !used.has(t)).slice(0, 12).join(' ')}`);
console.log(Object.keys(bad).length ? Object.entries(bad).map(([t, n]) => `WRONG ${n} times: ${t}`).join('\n') : 'all right');
process.exit(Object.keys(bad).length ? 1 : 0);
