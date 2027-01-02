// The steps for the reader, for random Skewbs in both ways:   node test/script.mjs [N, 300 if left out]
// Do they lead to the solved Skewb? Are the outlines, the arrows and the grey pieces what the words say? Is every sentence one of the known ones, and does none come twice in a row?
import fs from 'node:fs';
import { packed } from '../src/bank.js';
import { CORNERS, Cube, FACES, SOLVED, movedTo, whole } from '../src/cube.js';
import { carried } from '../src/draw.js';
import { NAMES } from '../src/legal.js';
import { SAY, held, history, matters, names, script } from '../src/guide.js';
import { readPage } from '../src/page.js';
import { sentences } from '../build/sentences.mjs';
import { change, first, made, pending } from '../src/way.js';
const { cases } = readPage(fs.readFileSync(new URL('../../../guides/skewb/index.html', import.meta.url), 'utf8'));
let arrowed = 0; const N = +(process.argv[2] || 300), bad = {}, all = new Set(sentences()), used = new Set(), wrong = t => { bad[t] = (bad[t] || 0) + 1; };
let seed = 7; const rnd = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) % n; };
const mixed = () => new Cube(SOLVED).turn(Array.from({ length: 40 }, () => ['R', "R'", 'L', "L'", 'y', 'side'][rnd(6)]).join(' ')), same = (a, b) => JSON.stringify(a) === JSON.stringify(b), total = { beginner: [], advanced: [] };
const letter = Object.fromEntries(Object.entries(NAMES).map(([k, v]) => [v, k])), fits = (c, f) => CORNERS.filter(at => at.includes(f)).every(at => c.see(at, f) === c.see(f, f));

function look(steps, way) {
  let last = null;
  steps.forEach((s, i) => {
    const c = s.cube.copy(), here = [], say = a => (typeof a === 'string' ? a : a.say); let marks = s.before;
    if (i && !same(steps[i - 1].after.colours, s.cube.colours)) wrong('a step begins with another Skewb');
    for (const a of s.acts) {
      const t = say(a); if (a.marks) marks = a.marks;
      if (t) { used.add(t); if (!all.has(t)) wrong('no known sentence: ' + t); if (t === last && !a.move) wrong('twice in a row: ' + t); last = t; here.push(t); }
      const orange = marks.filter(m => m.colour === 'orange').map(m => m.at), cyan = marks.filter(m => m.colour === 'cyan').map(m => m.at), is = x => t === x;
      // what the sentence says, on the Skewb as it is then
      const named = /(?:This one, highlighted in pink, is (?=.*\.$)|Now the (?=.* corner, highlighted in pink\.$))(.*?)(?: corner, highlighted in pink)?\.$/.exec(t || ''); if (/: (pink|cyan)\.|pink outline/.test(t || '')) wrong('a colour after a pause (#202): ' + t); if (/highlighted in pink/.test(t || '') && !orange.length || /highlighted in cyan/.test(t || '') && !cyan.length) wrong('an outline is named that is not there: ' + t); if (named && !same(names(c.piece(orange[0])).sort(), named[1].split(/, | and /).sort())) wrong('the outline is on another corner');
      if (is(SAY.place) && (cyan[0] !== 'DRF' || orange.length !== 1)) wrong('the place is not outlined');
      for (const [k, f] of [['F', 'F'], ['R', 'R']]) if (is(SAY.white[k]) && c.see('DRF', f) !== 'W') wrong('white faces another way');
      if (is(SAY.good) && c.see('DRF', 'D') !== 'W') wrong('white is not down');
      if (is(SAY.bring.ULF) && orange[0] !== 'ULF' || is(SAY.bring.URB) && orange[0] !== 'URB' || is(SAY.back) && orange[0] !== 'DLB' || is(SAY.there) && orange[0] !== 'DRF') wrong('the corner is not where the words say');
      if (is(SAY.too) && !(c.see(orange[0], 'D') === 'W' && s.count > 2)) wrong('no second corner is done');
      const goes = /has white and (\w+), the front/.exec(t || ''); if (goes && c.see('DLF', 'F') !== letter[goes[1]]) wrong('the front colour is another one');
      const up = CORNERS.filter(at => at[0] === 'U' && c.see(at, 'U') === 'Y').length; if (is(SAY.up[0]) && up || is(SAY.up[2]) && up !== 2 || is(SAY.none) && up || is(SAY.all) && up !== 4) wrong('yellow on top');
      if (is(SAY.pair) && !['F', 'B', 'L', 'R'].some(f => orange.length === 2 && orange.every(at => at.includes(f) && c.see(at, f) === 'Y'))) wrong('the pair does not show yellow on the same side');
      if (is(SAY.here) && c.see(orange[0], orange[0]) !== 'Y' || is(SAY.onTop) && c.see('U', 'U') !== 'Y') wrong('the yellow centre is not there');
      const match = 'FRBL'.split('').filter(f => fits(c, f)); if (is(SAY.fits[0]) && match.length || is(SAY.fits[1]) && !same(match, orange)) wrong('which centre matches');
      if (is(SAY.down) && (orange[0] !== 'D' || !fits(c, 'D'))) wrong('the centre that matches is not at the bottom');
      if (is(SAY.rest) && !(c.see('L', 'L') === 'W' && c.see('R', 'R') === 'Y')) wrong('white and yellow are not at the sides');
      if (is(SAY.front) && c.see('U', 'U') !== c.see('DRF', 'F') || is(SAY.behind) && c.see('U', 'U') !== c.see('DRB', 'B')) wrong('the colour of the top centre');
      const f = /with the (\w+) centre at the bottom and the (\w+) centre in front/.exec(t || ''); if (f && !same([c.see('D', 'D'), c.see('F', 'F')], [letter[f[1]], letter[f[2]]])) wrong('held in another way');
      if (is(SAY.solved) && !c.solved()) wrong('not solved');
      for (const [kind, x, y] of a.arrows || []) {
        if (kind === 'centre' || kind === 'corner') continue;      // below: homeward
        if (x !== a.move || (kind === 'hands') !== whole(a.move)) wrong('an arrow of another move');
      }
      if (a.show && packed(c.copy().turn(a.show.join(' '))) !== packed(c)) wrong('what is only shown does not end as it began');
      if (a.move) {
        const was = c.copy(); c.turn(a.move);
        const to = { y: ['R', 'F'], "y'": ['L', 'F'], y2: ['B', 'F'], side: ['U', 'R'], "R'": ['U', 'F'], R: ['F', 'U'], L: ['U', 'F'], "L'": ['F', 'U'] }[a.move]; if (was.see(to[0], to[0]) !== c.see(to[1], to[1])) wrong(`${a.move} does not do what its words say`);
        const next = carried(marks, a.move); for (const [k, m] of marks.entries()) if (m.colour === 'orange' && was.piece(m.at) !== c.piece(next[k].at)) wrong('an outline left its piece'); marks = next;
      }
    }
    if (new Set(here.filter(t => !Object.values(SAY.move).includes(t))).size !== here.filter(t => !Object.values(SAY.move).includes(t)).length) wrong('the same sentence twice on a page: ' + here.join(' / '));
    if (!same(marks, s.marks)) wrong(`${way}: the outlines at the end of "${s.title}" (${s.stage})`);
    if (!same(c.colours, s.after.colours)) wrong('the end of a step');
    if (!i && s.stage === 'start' && !s.end && s.acts.findIndex(a => a.show) !== 1) wrong('the first page must move by itself, after one sentence');
    if (s.turn.length && !s.acts.some(a => a.arrows)) wrong('a turn without an arrow');
    // homeward (#265): a row that moves an outlined piece to another place has its arrow, and each arrow is what the model does. The star algorithm is one thing, its half round taken back
    const ways = s.acts.flatMap(a => a.arrows || []).filter(a => a[0] === 'centre' || a[0] === 'corner').map(a => a.join(' ')).sort(), star = s.sequence && s.before.some(x => x.colour === 'orange' && x.at.length === 1);
    const moves = star ? (/^1/.test(s.sum) ? [...steps.slice(i, i + 3).flatMap(x => x.turn), 'y2'] : []) : s.turn, due = s.sequence ? s.before.filter(x => x.colour === 'orange').map(x => [x.at.length === 1 ? 'centre' : 'corner', x.at, moves.reduce((at, m) => movedTo(at, m), x.at)]).filter(([, a, b]) => a !== b).map(a => a.join(' ')).sort() : [];
    if (!same(ways, due)) wrong(`the arrows home: ${ways.join(', ') || 'none'}, and the model: ${due.join(', ') || 'none'}`); arrowed += due.length;
    const m = matters(s); if (m) for (const o of s.marks.filter(x => x.colour === 'orange' && !x.along)) if (!m(s.after.piece(o.at))) wrong(`an orange piece is grey: ${s.title}`);
  });
  // the star algorithm: orange are, on each of its pages, the centres that it really moves, and no other piece
  let row = []; for (const s of steps) if (['top', 'sides'].includes(s.stage) && / of 3$/.test(s.sum || '')) {
    row.push(s); const next = steps[steps.indexOf(s) + 1]; if (s.sum[0] !== '3' || next && next.sum === s.sum) continue;
    const was = row[0].cube.copy().turn('y2'), moved = 'UDFBRL'.split('').filter(f => was.piece(f) !== s.after.piece(f)).map(f => s.after.piece(f)).sort(); if (moved.length !== 3) wrong('the star algorithm moves ' + moved.length + ' centres');
    for (const r of row) if (!same(r.marks.filter(m => m.colour === 'orange').map(m => r.after.piece(m.at)).sort(), moved)) wrong('another outline than the three centres: ' + r.title);
    row = [];
  }
  if (row.length) wrong('a star algorithm without its end');
  // the centres' arrows: what the star algorithm does, named as it is held at the start
  steps.forEach((s, i) => { if (s.acts.some(a => a.arrows && a.arrows[0][0] === 'centre')) { const e = steps[i].cube.copy().turn("R' L R L' y2 R' L R L' y2"); for (const [x, y] of ['BU', 'UF', 'FB']) if (e.see(y, y) !== s.cube.see(x, x)) wrong('the star does something else'); } });
}
for (let n = 0; n < N; n++) {
  let cube = mixed(); if (n % 3 === 1) { const s = script(cube, cases, 'beginner'), k = rnd(s.length); cube = s[k].cube; }
  const rules = { beginner: cases, advanced: cases };
  for (const way of ['beginner', 'advanced']) {
    const steps = script(cube, cases, way, { from: ['photos', 'bank', 'scramble', 'hand'][n % 4] }); look(steps, way);
    if (!steps[steps.length - 1].after.solved()) wrong(`${way}: not solved`);
    total[way].push([steps.length, steps.filter(s => s.wait).length, steps.flatMap(s => s.turn).filter(m => !whole(m)).length]);
    // the other way in the middle: it never goes back to an older Skewb, and it is solved at the end
    const parts = [first(cube.colours, way)], at = rnd(steps.length), s = steps[at], done = rnd(s.turn.length + 1), hand = s.cube.copy().turn(s.turn.slice(0, done).join(' ')), to = change(parts, rules, 'photos', at, hand, way === 'beginner' ? 'advanced' : 'beginner'), now = made(to.parts, rules, 'photos');
    if (!now[now.length - 1].after.solved()) wrong('the other way: not solved'); now.forEach((x, i) => { if (i && !same(now[i - 1].after.colours, x.cube.colours)) wrong('the other way: a jump'); });
    if (to.go === null ? !same(now[at].cube.colours, s.cube.colours) || !same(now[at].turn, s.turn) : !same(now[to.go].cube.colours, hand.colours)) wrong(`the other way: another Skewb than in the hand (${s.stage} ${s.title})`);
    pending(to.parts, now, to.go ?? at);
    const back = history(steps, at); if (!same(back[back.length - 1].cube.colours, steps[0].cube.colours)) wrong('lost: the way back does not end at the start');
  }
}
if (!same(new Cube(SOLVED).turn('side side y').colours, held(new Cube(SOLVED).turn('side side y')).colours) && held(new Cube(SOLVED).turn('side side y')).see('D', 'D') !== 'W') wrong('held');
const never = [...all].filter(t => !used.has(t) && t !== SAY.no), mean = (l, k) => Math.round(l.reduce((s, x) => s + x[k], 0) / l.length);
for (const w of Object.keys(total)) console.log(`${w}: ${total[w].length} Skewbs | pages ${mean(total[w], 0)}, taps on Next ${mean(total[w], 1)}, turns ${mean(total[w], 2)}`);
console.log(`${all.size} sentences, never said: ${never.join(' | ') || 'none'}`);
for (const [t, n] of Object.entries(bad)) console.log(`WRONG ${n} times: ${t}`);
process.exit(Object.keys(bad).length || N >= 1000 && never.length ? 1 : 0);
