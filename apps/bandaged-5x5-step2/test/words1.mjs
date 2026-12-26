// Is every sentence of step 1 true for the cube that the reader sees at that moment? Looks at the colours by itself, not at what the solution thinks. Also: the orange outline is on the piece, the cyan one on its place, also after every turn; and the yellow layer is done at the end.
//   python3 build/bank.py later SEED N 0 | node test/words1.mjs [broken] [-v]
//   broken: is the check strict? Says one sentence in the place of another, or puts an outline on another piece: each must be found
import fs from 'node:fs';
import { moved } from '../src/cube.js';
import { readLater, readPage } from '../src/page.js';
import { script } from '../src/guide.js';
import { ready } from '../src/bank.js';
import { SAY1 } from '../src/guide1.js';
import { SAY5, isPale } from '../src/guide5.js';
const read = f => fs.readFileSync(new URL('../../../guides/bandaged-5x5/' + f, import.meta.url), 'utf8'), { cases } = readPage(read('index.html')), later = readLater(read('index.html'), JSON.parse(read('algs.json')), read('../beginner-3x3/index.html'));
const cubes = fs.readFileSync(0, 'utf8').trim().split('\n').map(l => JSON.parse(l)), S = SAY1, HOME = 'Good, it is in its place.';
// the nine squares of each face by hand: an edge or a corner -> its squares, each with the face that it is on
const EDGE = { UF: ['U53', 'F13'], UR: ['U35', 'R13'], UB: ['U13', 'B13'], UL: ['U31', 'L13'], DF: ['D13', 'F53'], DR: ['D35', 'R53'], DB: ['D53', 'B53'], DL: ['D31', 'L53'], FR: ['F35', 'R31'], FL: ['F31', 'L35'], BR: ['B31', 'R35'], BL: ['B35', 'L31'] };
const CORNER = { UFR: ['U55', 'F15', 'R11'], UFL: ['U51', 'F11', 'L15'], UBR: ['U15', 'B11', 'R15'], UBL: ['U11', 'B15', 'L11'], DFR: ['D15', 'F55', 'R51'], DFL: ['D11', 'F51', 'L55'], DBR: ['D55', 'B51', 'R55'], DBL: ['D51', 'B55', 'L51'] };
const NAMES = { yellow: 'Y', blue: 'B', red: 'R', green: 'G', orange: 'O' }, ALL = { ...EDGE, ...CORNER };
const t = S.topBack, SWAPS = [[S.topWrong, S.topTurned], [S.inFront, S.atBack], [S.atBottom, S.inFront], ...['DF', 'FR', 'RL', 'LB', 'BD'].map(([a, b]) => [S.faces1[a], S.faces1[b]]), [S.comes, S.comesBack], [S.up1, S.upBack1.Bw], [S.upBack1.Bw, S.upBack1["Bw'"]], [S.fitsFront, S.straight], [t.none, t.one], [t.one, t.all], [t.it, t.none],
  [S.place1.cross, S.place1.corners], [S.under, S.toRight], [S.stuckFront1, S.takeOut], [S.some1(1, 'edge'), S.some1(2, 'edge')], [S.some1(1, 'corner'), S.some1(2, 'corner')], [S.toSide, S.down1], [S.known1, S.again1], ['orange'], ['cyan'], ['after']];
let swap = null, heard = new Set(), wrong = new Map(), sentences = 0;
const tell = x => (!swap || !swap[1] ? x : x === swap[0] ? swap[1] : x === swap[1] ? swap[0] : x), no = (what, where) => wrong.set(what, [...(wrong.get(what) || []), where]);
function check(cube, way, name) {
  const steps = script(cube, cases, way, 'bank', later), c = steps[0].cube.copy(), at = {}, seen = new Set(); let mine = null, start = null, told = new Set(), net = {};      // net: how far each side layer is from home
  const col = id => c.colours[id], ctr = f => col(f + '33'), of = l => l.map(col).sort().join(''), where = () => Object.keys(ALL).find(k => of(ALL[k]) === mine), fit = k => ALL[k].every(id => col(id) === ctr(id[0]));
  const goal = () => Object.keys(ALL).find(k => k[0] === 'U' && [...k].map(ctr).sort().join('') === mine), yellow = () => ALL[where()].find(id => col(id) === 'Y')[0], done = L => Object.keys(L).filter(k => k[0] === 'U' && fit(k)).length;
  for (const s of steps.filter(s => s.place?.part === 1 || s.first)) {
    if (s.mend) return no('a real cube is said to be wrong', `${name}, ${way}`);
    const turns = s.acts.filter(a => a.move).map(a => a.move); let k = 0;
    const marked = (marks, when) => {                                   // orange: the piece; cyan: its place on top, wherever the top has been turned to, or where a side layer that isn't home yet has taken it (#75)
      const o = marks.filter(m => m.colour === 'orange').map(m => m.place), y = marks.filter(m => m.colour === 'cyan').map(m => m.place); if (!o.length && !y.length) return;
      const squares = ALL[where()], good = [...ALL[place], ...Object.entries(net).filter(([, n]) => n).flatMap(([f, n]) => ALL[place].map(id => Array(n).fill(f + 'w').reduce((p, m) => moved(p, m), id)))]; if (swap?.[0] === 'orange') o[0] = Object.values(ALL).flat().find(id => !squares.includes(id)); if (swap?.[0] === 'cyan') y[0] = 'U33'; if (swap?.[0] === 'after' && when === 'after') o[0] = 'F33';
      sentences++; if (o.length !== 1 || !squares.includes(o[0])) no(`orange outline, ${when}`, `${name}, ${way}, ${s.title}`); if (y.length > 1 || y.length && !good.includes(y[0]) || !y.length && where() !== place && when === 'said') no(`cyan outline, ${when}`, `${name}, ${way}, ${s.title}`);
    };
    let place = start;
    for (const a of s.acts) {
      const say = tell(typeof a === 'string' ? a : a.say), next = turns[k], is = ok => { heard.add(say); sentences++; if (!ok) no(say, `${name}, ${way}, ${s.title}`); };
      const e = /^Now the yellow and (\w+) edge: orange\.$/.exec(say), v = /^Now the yellow, (\w+) and (\w+) corner: orange\.$/.exec(say);
      if (e || v) { mine = ['Y', ...(e || v).slice(1).map(w => NAMES[w])].sort().join(''); is(!!where() && where() !== undefined && !fit(where())); place = start = goal(); told = new Set(); net = {}; }
      if (a.marks) marked(a.marks, 'said'); if (a.move && a.along) marked(a.along, 'during a turn');
      if (say === SAY5.in3[1]) is(JSON.stringify((a.flash || []).map(m => m.place).sort()) === JSON.stringify([...'UDFRBL'].flatMap(f => ['11', '13', '15', '31', '33', '35', '51', '53', '55'].map(x => f + x)).sort()));
      for (const [part, L] of [['edges1', EDGE], ['corners1', CORNER], ['first', ALL]]) if (say === S.layer1[part]) { const want = [...new Set([...Object.keys(L).filter(x => x[0] === 'U').flatMap(x => L[x]), ...(part === 'corners1' ? [] : ['U33'])])].sort(), got = Object.keys(c.colours).filter(id => !isPale(c, id, a.lit)).sort(); is(ctr('U') === 'Y' && want.join() === got.join()); }
      if (say === S.first1) is(!(['UF', 'UR', 'UB', 'UL', 'UFR', 'UFL', 'UBR', 'UBL'].every(fit)));
      for (const L of [EDGE, CORNER]) for (const n of [1, 2, 3]) if (say === S.some1(n, L === EDGE ? 'edge' : 'corner')) is(done(L) === n);
      if (say === S.already1.cross) is(done(EDGE) === 4); if (say === S.already1.corners) is(done(CORNER) === 4 && done(EDGE) === 4); if (say === S.stage1.corners) is(done(EDGE) === 4); if (say === S.stage1.cross) is(ctr('U') === 'Y');
      if (say === S.place1.cross) is(goal() === 'UF' && where() !== 'UF'); if (say === S.place1.corners) is(goal() === 'UFR' && where() !== 'UFR');
      if (say === S.topWrong) is(where()[0] === 'U' && where() !== place); if (say === S.topTurned) is(where() === goal() && !fit(where()));
      if (say === S.stuckFront1) is(mine.length === 3 && where() !== 'UFR');
      if (say === S.inFront) is(['FR', 'FL'].includes(where())); if (say === S.atBack) is(['BR', 'BL'].includes(where())); if (say === S.atBottom) is(where()[0] === 'D');
      for (const f of 'DFRLB') if (say === S.faces1[f]) is(yellow() === f);
      if (say === S.fitsFront) is(/^Fw'?$/.test(next) && where()[0] === 'F' && ALL[where()].some(id => id[0] === 'F' && col(id) === ctr('F'))); if (say === S.straight) is(next === 'Fw2' && where() === 'DF');
      if (say === S.toSide) is(/^Fw'?$/.test(next)); if (say === S.toRight) is(/^Uw/.test(next)); if (say === S.down1) is(next === "Rw'" && where() === 'UR'); if (say === S.again1) is(where()[0] === 'U');
      if (say === S.under) is(/^Dw/.test(next)); if (say === S.takeOut) is(where()[0] === 'U'); if (say === S.roll1) is(yellow() === 'D');
      if (say === S.comes) is(/^Uw'?$/.test(next)); if (say === S.comesBack) is(next === 'Uw2' && where()[0] === 'B');
      if (say === S.up1) is(/^[RL]w/.test(next)); if (say === S.upBack1.Bw) is(next === 'Bw' && where() === 'BR'); if (say === S.upBack1["Bw'"]) is(next === "Bw'" && where() === 'BL');
      if (say === S.known1) { const key = s.place?.id; is(seen.has(key)); } if (s.place?.id && s.sequence?.length === 1) told.add(s.place.id);
      if (say === HOME) is(fit(where()));
      const back = Object.values(t).includes(say) && say;
      if (a.move) { if (a.move !== next) no('the turns are mixed up', name); if (/^U/.test(a.move)) place = turned(place, a.move); c.turn(a.move); if (/^[RLFB]/.test(a.move)) net[a.move[0]] = ((net[a.move[0]] || 0) + (a.move.endsWith('2') ? 2 : a.move.endsWith("'") ? 3 : 1)) % 4; if (/^y/.test(a.move)) place = goal(); k++; }
      // what a sentence says about the turn after it
      then.push([back, () => { const n = done(EDGE) - (fit(where()) ? 1 : 0); return back === t.none ? !n && !fit(where()) : back === t.it ? !n && fit(where()) : back === t.one ? n === 1 : n > 1; }], [say === S.under && say, () => where() === (mine.length === 2 ? 'DF' : 'DFR')], [say === S.toRight && say, () => where() === 'UR'], [say === S.toSide && say, () => where() === 'FR'], [say === S.down1 && say, () => where() === 'FR'],
        [(say === S.comes || say === S.comesBack) && say, () => { const w = where(); return place === 'U' + { FR: 'R', FL: 'L', BR: say === S.comesBack ? 'B' : 'R', BL: say === S.comesBack ? 'B' : 'L' }[w]; }], [say === S.up1 && say, () => where() === place && yellow() === 'U']);
      if (a.move) for (const [w, ok] of then.splice(0)) if (w) { heard.add(w); sentences++; if (!ok()) no(w + ' (after the turn)', `${name}, ${way}, ${s.title}`); }
    }
    for (const [w, ok] of then.splice(0)) if (w) { sentences++; if (!ok()) no(w + ' (at the end)', `${name}, ${way}, ${s.title}`); }
    start = place; told.forEach(x => seen.add(x)); if (mine) marked(s.marks, 'after');
    if (JSON.stringify(c.colours) !== JSON.stringify(s.after.colours)) return no('the turns are not those of the step', name);
    if (s.acts.includes('The yellow layer is done. Step 1 is done.')) { sentences++; if (!['UF', 'UR', 'UB', 'UL', 'UFR', 'UFL', 'UBR', 'UBL'].every(fit)) no('Step 1 is done', name); at.end = true; }
  }
  if (!at.end || !steps.at(-1).done) no('it does not come to its end', `${name}, ${way}: ${steps.at(-1).title}`);
}
const then = [], turned = (at, m) => { const ring = ['F', 'L', 'B', 'R'], n = { Uw: 1, Uw2: 2, "Uw'": 3 }[m], go = f => ring[(ring.indexOf(f) + n) % 4]; const l = [...at.slice(1)].map(go); return 'U' + l.sort((a, b) => 'FBRL'.indexOf(a) - 'FBRL'.indexOf(b)).join(''); };
// also from the middle: the cross done already (as a cube that the reader began)
const half = c => script(ready(c), cases, 'quick', 'bank', later).find(s => s.title === 'The yellow corners').cube;
const all = (list, ways) => { for (const way of ways) for (const c of list) { check(ready(c), way, c.name); check(half(c), way, c.name + ', the cross done'); } };
if (process.argv.includes('broken')) {
  const says = cubes.map(c => ['learn', 'quick'].flatMap(w => script(ready(c), cases, w, 'bank', later).filter(s => s.place?.part === 1).flatMap(s => s.acts.map(a => a.say || a)))), list = w => cubes.filter((c, i) => !w[1] || w.some(x => says[i].includes(x))).slice(0, 3);      // three cubes that say one of the two
  let missed = 0; for (swap of SWAPS) { wrong = new Map(); try { all(list(swap), ['learn', 'quick']); } catch { no('stopped', ''); } const n = [...wrong.values()].flat().length; if (!n) missed++; console.log(`${n ? 'found ' : 'MISSED'} ${swap.join(' <-> ')}: ${n} times`); }
  process.exit(missed ? 1 : 0);
}
all(cubes, ['learn', 'quick', 'learn.9.quick', 'quick.7.learn']);
const flat = o => Object.values(o).flatMap(v => (typeof v === 'string' ? [v] : typeof v === 'object' ? flat(v) : [])), silent = flat(S).filter(x => !heard.has(x));
for (const [w, l] of wrong) console.log(`WRONG ${l.length} times: ${w} (${l[0]})`);
if (process.argv.includes('-v')) console.log('not checked:\n  ' + silent.join('\n  '));
console.log(`${cubes.length} cubes, ${sentences} sentences and outlines of step 1 looked at, ${heard.size} different sentences, ${wrong.size} wrong`);
process.exit(wrong.size || heard.size < 40 ? 1 : 0);
