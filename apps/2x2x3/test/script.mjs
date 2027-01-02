// The steps for the reader, for random cubes in both ways:   node test/script.mjs [N, 150 if left out]      one cube's steps as text: test/show.mjs
// Do they lead to the solved cube? Is every sentence true on the cube as it is then, are the outlines and arrows where the words say, does nothing follow twice, and is every sentence one that has a sound file?
import { CELLS, Cube, PLACE, PLACES, SOLVED, SPIN, quarters, spec, square } from '../src/cube.js';
import { carried, movedTo } from '../src/draw.js';
import { drawn } from '../src/arrows.js';
import { NAMES } from '../src/legal.js';
import { SAY, down, history, script } from '../src/guide.js';
import { change, first, made, starts } from '../src/way.js';
import { sentences } from '../build/voice_list.mjs';
import { ready } from '../src/bank.js';
import { readFileSync } from 'fs';
import { CASES, scramble } from './solve.mjs';
const N = +(process.argv[2] || 150), bad = {}, used = new Set(), all = new Set(sentences(CASES)), wrong = t => { bad[t] = (bad[t] || 0) + 1; }, WAYS = ['beginner', 'advanced'], LETTER = Object.fromEntries(Object.entries(NAMES).map(([k, v]) => [v, k]));
const cols = c => CELLS.map(id => c.colours[id]).join(''), text = a => (typeof a === 'string' ? a : a.say), TOP = ['UFL', 'UFR', 'UBR', 'UBL'], home = (c, at) => c.piece(at).replace('Y', '') === c.piece('D' + at.slice(1)).replace('W', '');
const near = (p, at) => [...at].some(f => Math.hypot(...PLACE[square(at, f)].map((v, i) => v + SPIN[square(at, f)][i] * .6 - p[i])) < .75);

/** What a sentence says, against the cube at that moment. true: it is so, or it is a sentence that says nothing about the cube. */
function holds(t, c, marks, s, coming) {
  const orange = marks.filter(m => m.colour === 'orange' && m.at).map(m => m.at), cyan = marks.filter(m => m.colour === 'cyan' && m.at).map(m => m.at), at = orange[0], list = l => l.map(w => LETTER[w]).sort().join(''), fitsUp = p => c.see(p, 'U') === 'W';
  const m = (() => { for (const k of ['which', 'above', 'below']) { const r = new RegExp('^' + (k === 'which' ? SAY.which('(\\w+)') : SAY[k]('(\\w+)', '(\\w+)')).replace(/\./g, '\\.') + '$').exec(t); if (r) return [k, ...r.slice(1)]; } })();
  if (m) { if (m[0] === 'which') return m[1] === m[2] && c.see('UFL', 'F') === LETTER[m[1]] && fitsUp('UFL'); return list(m.slice(1)) === c.piece(m[0] === 'above' ? 'UFR' : 'DFR').replace(m[0] === 'above' ? 'Y' : 'W', ''); }
  const now = /^Now the (\w+), (\w+) and (\w+) corner, highlighted in pink\.$/.exec(t); if (now) return orange.length === 1 && c.piece(at) === list(now.slice(1)) && c.piece(at).includes('W') && c.piece(at).includes(c.see('UFL', 'F'));
  const white = Object.entries(SAY.white).find(([, x]) => x === t); if (white) return at === 'DFR' && c.see(at, white[0]) === 'W';
  const row = Object.entries(SAY.take).find(([, x]) => x === t); if (row && s.stage === 'places') return orange.length === 1 && home(c, at); if (row) return orange.length === +row[0] && orange.every(p => c.piece(p).includes('W'));
  const rights = TOP.filter(p => home(c, p)), others = TOP.filter(p => !home(c, p)).sort().join(), across = ['UBL,UFR', 'UBR,UFL'].includes([...rights].sort().join()), after = m => c.copy().turn(m), all = x => TOP.every(p => home(x, p));
  const count = Object.entries(SAY.count).find(([, x]) => x === t); if (count) { const n = +count[0] ? +count[0] : count[0] === '0' ? 0 : 2; return rights.length === n && orange.length === n && orange.every(p => home(c, p)) && (n !== 2 || across === (count[0] === 'across')); }
  const three = Object.entries(SAY.rest).find(([, x]) => x === t); if (three) return home(c, 'UFR') && rights.length === 1 + +three[0] && orange.length === +three[0] && orange.every(p => p !== 'UFR' && home(c, p));
  const T = { [SAY.here]: () => at === 'UFL' && fitsUp(at), [SAY.hereRow]: () => orange.includes('UFL') && orange.every(fitsUp), [SAY.fit]: () => fitsUp('UFL') && fitsUp('UFR') && c.see('UFL', 'F') === c.see('UFR', 'F'), [SAY.place]: () => cyan.length === 1 && cyan[0] === 'UFR' && !(fitsUp('UFR') && c.see('UFR', 'F') === c.see('UFL', 'F')),
    [SAY.fits]: () => at === 'UFR' && fitsUp(at) && c.see(at, 'F') === c.see('UFL', 'F'), [SAY.pass]: () => at === 'UFR' && coming === 'y', [SAY.good]: () => at === 'UFR' && fitsUp(at) && c.see(at, 'F') === c.see('UFL', 'F'), [SAY.topWrong]: () => at[0] === 'U' && at !== cyan[0] && cyan.length === 1, [SAY.topTurned]: () => at === 'UFR' && !cyan.length && !(fitsUp(at) && c.see(at, 'F') === c.see('UFL', 'F')),
    [SAY.atBottom]: () => at[0] === 'D', [SAY.under]: () => at[0] === 'D' && s.after.piece('DFR') === c.piece(at), [SAY.takeOut]: () => at === 'UFR', [SAY.roll]: () => c.see('DFR', 'D') === 'W', [SAY.sameTwo]: () => home(c, 'UFR'), [SAY.notSame]: () => !home(c, 'UFR'),
    [SAY.stays]: () => orange.length === 1 && home(c, at), [SAY.round]: () => home(c, 'UFR') && !orange.includes('UFR'), [SAY.roundAgain]: () => home(c, 'UFR') && TOP.filter(p => home(c, p)).length === 1, 
    [SAY.turnOn]: () => rights.length === 1, [SAY.none1]: () => !rights.length, [SAY.untilOne]: () => !rights.length && s.turn.length === 1 && /^U['2]?$/.test(s.turn[0]) && TOP.some(p => home(s.after, p)), [SAY.one]: () => rights.length >= 1, [SAY.noTurnYet]: () => home(c, 'UFR') && orange.join() === 'UFR', [SAY.others]: () => home(c, 'UFR'), [SAY.othersAgain]: () => home(c, 'UFR') && rights.length === 1, [SAY.atLeft]: () => home(c, 'UFR') && rights.length === 2, [SAY.hold]: () => rights.length === 2 && !across && ['UFL', 'UFR'].every(p => !home(s.after, p) || all(s.after)),
    [SAY.parity]: () => rights.length === 2, [SAY.parityWhy]: () => rights.length === 2,
    [SAY.twice]: () => home(c, 'UFR') && rights.length === 2 && home(after("U R U' L' U R' U' L U2 U R U' L' U R' U' L U'"), 'UFR'), [SAY.noNew]: () => home(c, 'UFR') && rights.length === 2, [SAY.alsoNext]: () => home(c, 'UFR') && rights.length === 2, [SAY.nothingNew]: () => home(c, 'UFR') && rights.length === 2, [SAY.swap]: () => others === 'UFL,UFR' && all(after("R' F R' B2 R F' R' B2 R2 U'")), [SAY.swapAcross]: () => across,
    [SAY.over.next]: () => TOP.every(fitsUp) && down(c) === 'x2', [SAY.over.places]: () => TOP.every(p => home(c, p)), [SAY.already.first]: () => down(c) !== null, [SAY.from]: () => down(c) !== null, [SAY.already.places]: () => TOP.every(p => home(c, p)) && down(c) === '',
    [SAY.already.twist]: () => c.solved(), [SAY.yellowUp]: () => down(c) === 'x2', [SAY.find]: () => TOP.some(p => c.see(p, 'U') !== 'Y') && c.see('UFR', 'U') === 'Y', [SAY.following]: () => c.see('UFR', 'U') === 'Y', [SAY.times[2]]: () => c.see('UFR', 'R') === 'Y', [SAY.times[4]]: () => c.see('UFR', 'F') === 'Y', [SAY.sides]: () => TOP.every(p => c.see(p, 'U') === 'Y') && s.after.solved(), [SAY.solved]: () => c.solved(), [SAY.ready]: () => c.solved() }[t];
  return T ? T() : true;
}
/** Does the arrow show what the turn, or the row of moves, does? */
function arrowTrue([kind, a, ...b], act, next, s, c, k) {
  if (kind === 'layer') {
    const one = drawn([['layer', a, ...b]])[0], l = one.pts, end = l[l.length - 1], ax = spec(a)[0], way = l.slice(1).reduce((t, p, k) => { const [x, y] = [0, 1, 2].filter(i => i !== ax), d = Math.atan2(p[y], p[x]) - Math.atan2(l[k][y], l[k][x]); return t + Math.atan2(Math.sin(d), Math.cos(d)); }, 0) * (ax === 1 ? -1 : 1);
    if (a !== next || Math.sign(way) !== Math.sign(quarters(a))) return false;
    if (b[0]) { const turns = b[1] || 1, to = Array.from({ length: turns }).reduce(at => movedTo(at, a), b[0]); if (s.sequence && (s.sequence.length !== turns || s.sequence.some(m => m !== a))) return false; return near(end, to) && (near(l[0], b[0]) || 'DLB'.includes(a[0])); }
    const [, face, to] = /(?:the (right|back|left|front|bottom) face|yellow) comes to the (front|top)/.exec(act.say) || [], F = { right: 'R', back: 'B', left: 'L', front: 'F', bottom: 'D' }, t = { front: 'F', top: 'U' }[to], after = c.copy().turn(a), all = (x, f) => PLACES.filter(p => p.includes(f)).map(p => x.see(p, f)).sort().join();
    // the whole cube (#260): a ring round the axis of the turn, which comes out of the side that is seen
    return !!t && !!one.axis && one.far > 1 && one.axis.every((v, i) => (i === ax ? v > 0 : v === 0)) && all(after, t) === all(c, face ? F[face] : 'D') && (face || !all(after, 'U').includes('W'));
  }
  if (kind === 'swap') {                                               // the whole case, and for two across the top after it: these two have changed places, the others not
    const end = c.copy().turn(s.rule.moves.join(' '));
    return ['', 'U', 'U2', "U'"].some(m => { const x = end.copy().turn(m); return x.piece(a) === c.piece(b[0]) && x.piece(b[0]) === c.piece(a) && TOP.every(p => p === a || p === b[0] || x.piece(p) === c.piece(p)); });
  }
  if (['rise', 'tip', 'down'].includes(kind)) {                         // one corner, and where its white goes
    const end = c.copy().turn(s.sequence.join(' ')), l = drawn([[kind, a, ...b]])[0].pts, at = (p, x) => near(p, x);
    if (kind === 'down') return end.piece(b[0]) === c.piece(a) && a.includes('F') && b[0].includes('F') && at(l[0], a) && at(l[l.length - 1], b[0]);
    return kind === 'rise' ? c.see('DFR', a) === 'W' && end.see('UFR', 'U') === 'W' && end.piece('UFR') === c.piece('DFR') && at(l[0], 'DFR') && at(l[l.length - 1], 'UFR') : c.see('DFR', 'D') === 'W' && end.piece('DFR') === c.piece('DFR') && end.see('DFR', 'R') === 'W';
  }
  const now = c.copy(); for (let n = 0; n < (kind === 'roll' ? s.rule.parts.length : 1); n++) now.turn(s.sequence.join(' '));
  if (kind === 'round') return !(s.at > 0) && [a, ...b].every((x, i, l) => c.piece(x) === now.piece(l[(i + 1) % l.length])) && c.piece('UFR') === now.piece('UFR');
  return kind === 'roll' && c.see(a, b[0]) === 'Y' && now.see(a, 'U') === 'Y' && now.piece(a) === c.piece(a);
}
const total = { beginner: [0, 0, 0], advanced: [0, 0, 0] }, kinds = {};
function check(steps, way, start) {
  const told = steps.flatMap(s => s.acts.map(text)), swapped = told.findIndex(t => /the other two are swapped\.$/.test(t || ''));                       // two swapped corners: the name, right after it, once (#187)
  if (way in total && (told.filter(t => t === SAY.parity).length !== (swapped < 0 ? 0 : 1) || swapped >= 0 && told[swapped + 1] !== SAY.parity)) wrong(`${way}: parity is not said once, right after the two swapped corners`);
  const end = steps[steps.length - 1];
  if (!end.after.solved() || !end.end) wrong(`${way}: not solved at the end`);
  steps.forEach((s, i) => {
    if (cols(i ? steps[i - 1].after : start) !== cols(s.cube)) wrong(`${way}: a step does not begin where the last one ended`);
    let c = s.cube.copy(), marks = s.before, n = 0; const says = s.acts.map(text).filter(Boolean);
    says.forEach(t => { used.add(t); if (!all.has(t)) wrong('no sound file for: ' + t); });
    if (!says.length) wrong(`an empty step: ${s.title}`);
    if (new Set(says.filter(t => t.length > 4 && !/^Turn the whole/.test(t))).size !== says.filter(t => t.length > 4 && !/^Turn the whole/.test(t)).length) wrong('one sentence twice on one page: ' + says.join(' '));
    s.acts.forEach((a, k) => {
      if (a.marks) marks = a.marks;
      const next = s.acts.slice(k).find(x => x.move)?.move, t = text(a);
      if (t && !holds(t, c, marks, s, next)) wrong(`${way}: not true: ${t} (${s.title})`);
      if (/highlighted in pink/.test(t || '') && !marks.some(m => m.colour === 'orange') || /highlighted in cyan/.test(t || '') && !marks.some(m => m.colour === 'cyan')) wrong(`an outline is named that is not there: ${t}`);
      if (/: (pink|cyan)\./.test(t || '')) wrong(`a sentence ends in the colour of the outline (#202): ${t}`);
      for (const arrow of a.arrows || []) { kinds[arrow[0]] = (kinds[arrow[0]] || 0) + 1; if (n && !/[xyz]/.test(next)) wrong('an arrow after the first turn'); if (!arrowTrue(arrow, a, next, s, c, k)) wrong(`${way}: the arrow ${arrow} is not what happens (${s.title})`); }
      if (a.move) { n++; c = c.copy().turn(a.move); marks = carried(marks, a.move); }
    });
    if (cols(c) !== cols(s.after)) wrong('the turns do not lead to the end of the step');
    // the outlines: orange stays on its own pieces from the first turn to the last; at the end they are where the page says; a cyan place is where it was, seen from the pieces that don't move
    if (s.marks.length && JSON.stringify(marks.map(m => [m.at, m.ids, m.colour])) !== JSON.stringify(s.marks.map(m => [m.at, m.ids, m.colour]))) wrong(`${way}: other outlines at the end: ${s.title}`);
    if (s.turn.length && !s.acts.some(a => a.arrows) && !(s.stage === 'twist' && /^[2-4] of/.test(s.sum || ''))) wrong(`${way}: a turn without an arrow: ${s.title}`);      // (#265; Step 3: one arrow for all four or all two times)
    if (s.sequence && (!s.together || s.sequence.join() !== s.turn.join())) wrong(`${way}: a row of moves that is not on one page: ${s.title}`);      // (#259)
    if (s.stage === 'twist' && !s.done && s.count !== (i && steps[i - 1].round === s.round && steps[i - 1].stage === s.stage ? steps[i - 1].count : TOP.filter(p => s.cube.see(p, 'U') === 'Y').length)) wrong(`${way}: Step 3 counts wrong: ${s.title}`);      // (#286)
    if (s.stage === 'twist' && s.turn.some(m => /[xyz]/.test(m))) wrong('the whole cube turns in step 3');
    if (s.sequence && s.sequence.length > 1 && (s.at === undefined || s.at === s.sequence.length - 1) && s.marks.some(m => m.away)) wrong('the place is still away at the end of the row');
    if (way === 'beginner' && s.turn.length && !(s.at > 0) && !/^[2-4] of/.test(s.sum || '') && !says.some(t => t.length > 4)) wrong('a turn without its reason: ' + s.title);
  });
}
const mine = Object.fromEntries(WAYS.map(w => [w, 0]));
for (let k = 0; k < N; k++) {
  let cube = new Cube(SOLVED).turn(scramble(k + 1)); const turnAll = ['', 'x', "x'", 'z', "z'", 'x2', 'y', 'x y'][k % 8];
  if (k % 3 === 2) { const s = script(cube, CASES, 'advanced'), i = k % s.length; cube = s[i].cube.copy().turn(turnAll); }      // partly solved, and held in every way
  for (const way of WAYS) {
    const from = ['photos', 'bank', 'scramble'][k % 3], steps = script(cube, CASES, way, { from }), parts = [first(cube.colours, way)], t = total[way]; check(steps, way, cube);
    t[0] += steps.length; t[1] += steps.filter(s => s.wait).length; t[2] += steps.flatMap(s => s.turn).length;
    if (way === 'advanced' && down(cube) !== null && !cube.solved()) { mine[way]++; if (steps.some(s => s.stage === 'first') || !steps[0].acts.includes(SAY.from)) wrong('Advanced does not start from the layer that is done'); }
    // "I'm lost": from every look that is offered the rest leads to the end
    if (k < 12) for (const { step, done, cube: c } of history(steps, steps.length - 1)) if (!c.copy().turn([...steps[step].turn.slice(done), ...steps.slice(step + 1).flatMap(s => s.turn)].join(' ')).solved()) wrong('lost: the rest does not lead to the end');
    // the other way, tapped at every step, before a turn and after the first one
    if (k < 25) steps.forEach((s, at) => { for (const n of [0, 1]) { if (n > s.turn.length) continue; const hand = s.cube.copy().turn(s.turn.slice(0, n).join(' ')), to = change(parts, CASES, from, at, hand, way === 'beginner' ? 'advanced' : 'beginner'), l = made(to.parts, CASES, from); check(l, to.parts.length > 1 ? 'the way changed' : 'the other way', cube);
      if (to.go !== null && !s.end && cols(l[to.go].cube) !== cols(hand)) wrong('the change of the way shows another cube than the one in the hand'); if (to.go === null && cols(l[at].cube) !== cols(s.cube)) wrong('the change of the way moves the page');
      const a = l.findIndex((x, i) => i >= (to.parts[to.parts.length - 1].cut || 0) && x.stage === 'next'); if (a >= 0 && l[a].count !== null && l[a].count !== 1 + l.slice(0, a).filter((x, i) => x.stage === 'next' && x.round !== l[i + 1]?.round && l[i + 1] && !x.over).length && to.parts.length === 1) wrong('the count is not right'); } });
    if (!starts(parts, steps, 0)) wrong('the first step does not begin a sub-step');
  }
}
for (const c of JSON.parse(readFileSync(new URL('../cubes.json', import.meta.url)))) for (const way of WAYS) { const cube = ready(c); check(script(cube, CASES, way, { from: 'bank' }), way, cube); }      // and every ready cube
for (const w of WAYS) console.log(`${w}: for one cube ${total[w].map(v => Math.round(v / N)).join(' / ')} steps / times Next / turns`);
console.log(`arrows, all true: ${Object.entries(kinds).map(([k, v]) => `${k} ${v}`).join(', ')}; Advanced started from a layer that was done: ${mine.advanced}`); if (mine.advanced < N / 30) wrong('too few cubes with the layer done');
const not = [...all].filter(t => !used.has(t)); console.log(`${all.size} sentences, ${not.length} not used by these cubes: ${not.join(' ')}`);
console.log(Object.keys(bad).length ? Object.entries(bad).slice(0, 30).map(([t, n]) => `WRONG ${n} times: ${t}`).join('\n') : 'all right'); process.exit(Object.keys(bad).length ? 1 : 0);
