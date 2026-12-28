// Is every sentence of step 5 true for the cube that the reader sees at that moment? Looks at the colours by itself, not at what the solution thinks. Also: the outlines are on the squares that the sentence means.
//   node words5.mjs broken   is the check strict? Says one sentence in the place of another, or puts the outline on another piece: each must be found
//   node words5.mjs [N]     N mixed cubes (made by turning a cube at the start of step 5 backwards through the 3x3 with two-layer turns), and the ready cubes
import fs from 'node:fs';
import { readLater, readPage } from '../src/page.js';
import { script } from '../src/guide.js';
import { ready } from '../src/bank.js';
import { pieceOf } from '../src/cube.js';
import { isPale, SAY5, solved5 } from '../src/guide5.js';
const read = f => fs.readFileSync(new URL('../../../guides/bandaged-5x5/' + f, import.meta.url), 'utf8'), { cases } = readPage(read('index.html')), later = readLater(read('index.html'), JSON.parse(read('algs.json')), read('../beginner-3x3/index.html'));
const bank = JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url))), N = +(process.argv[2] || 60);
let seed = 5; const rnd = n => { seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) % n; };
// moves that keep the yellow layer (white on top): the guide's own cases, with any turn of the top and of the whole cube between them
const KEEP = ["Uw Rw Uw' Rw' Uw' Fw' Uw Fw", "Fw Rw Uw Rw' Uw' Fw'", "Rw Uw Rw' Uw Rw Uw2 Rw' Uw", "Uw Rw Uw' Lw' Uw Rw' Uw' Lw", "Rw' Dw' Rw Dw Rw' Dw' Rw Dw Uw' Rw' Dw' Rw Dw Rw' Dw' Rw Dw Rw' Dw' Rw Dw Rw' Dw' Rw Dw Uw"];
const mixed = () => { const c = ready(bank[18]).copy().turn('z2'); for (let k = 0; k < 14; k++) c.turn([KEEP[rnd(5)], ['Uw', 'Uw2', "Uw'"][rnd(3)], ['y', "y'"][rnd(2)]].join(' ')); return c.turn('z2'); };
// the nine squares of each face by hand: edge X of the top -> [its top square, its side square]; corner -> [top, side, side]
const EDGE = { F: ['U53', 'F13'], R: ['U35', 'R13'], B: ['U13', 'B13'], L: ['U31', 'L13'] }, SIDE = { FR: ['F35', 'R31'], FL: ['F31', 'L35'], BR: ['B31', 'R35'], BL: ['B35', 'L31'] };
const CORNER = { FR: ['U55', 'F15', 'R11'], FL: ['U51', 'F11', 'L15'], BR: ['U15', 'B11', 'R15'], BL: ['U11', 'B15', 'L11'] }, NAMES = { W: 'white', Y: 'yellow', R: 'red', O: 'orange', G: 'green', B: 'blue' };
const S5 = SAY5, SWAPS = [['goes', S5.goes.FR, S5.goes.FL], ['times', S5.times[2], S5.times[4]], ['shape', S5.shape.L, S5.shape.line], ['dot', S5.shape.dot, S5.shape.L], ['makes', S5.makes.L, S5.makes.line], ['the edge for the back', S5.backLeft, S5.backFront], ['the last two', S5.lastTwo, S5.backLeft],
  ['in place', S5.some(1), S5.some(2)], ['corners', S5.one, S5.none5], ['round', S5.roundAgain, S5.none5], ['stuck', S5.seek, S5.stuck], ['hold', S5.hold4.L, S5.hold4.line], ['already', S5.already.up, S5.already.sides], ['colours', S5.centre('blue'), S5.centre('green')], ['front', S5.noTurn('red'), S5.noTurn('orange')], ['find', S5.find1, S5.times[2]], ['the second layer', S5.second5.left, S5.second5.done], ['the cross', S5.cross5.left, S5.second5.left], ['the corners', S5.corners5.left, S5.first5], ['outline']];
let swap = null; const tell = t => (!swap || !swap[1] ? t : t === swap[1] ? swap[2] : t === swap[2] ? swap[1] : t);
const heard = new Set(), wrong = new Map(); let sentences = 0;
function check(cube, way, name) {
  const steps = script(cube, cases, way, 'bank', later); if (steps.at(-1).end !== true || !solved5(steps.at(-1).after)) return no('the cube is not solved', name);
  let c = steps[0].cube.copy(), known = null;
  for (const s of steps) {
    const acts = s.acts || []; let edge = null;
    for (const [i, a] of acts.entries()) {
      const say = tell(typeof a === 'string' ? a : a.say), move = a.move, col = id => c.colours[id], ctr = f => col(f + '33'), top = f => EDGE[f].map(col), marks = (a.marks || a.along || []).filter(m => m.colour === 'orange' && swap?.[0] !== 'outline').flatMap(m => (m.only ? [m.place] : m.place.split(' ').flatMap(pieceOf)));      // an outline goes round the whole piece
      if (s.place?.part === 5 || s.part === 5) {
        const fit = f => top(f)[0] === 'W' && top(f)[1] === ctr(f), white = 'FRBL'.split('').filter(f => top(f)[0] === 'W').length, home = k => { const [x, y, z] = CORNER[k].map(col); return [x, y, z].sort().join('') === ['W', ctr(k[0]), ctr(k[1])].sort().join(''); };
        const mid = Object.entries(SIDE).filter(([k, [x, y]]) => col(x) === ctr(k[0]) && col(y) === ctr(k[1])).length, noWhite = 'FRBL'.split('').filter(f => !top(f).includes('W')).length, homes = Object.keys(CORNER).filter(home).length, fr = CORNER.FR.map(col);
        const S = SAY5, is = ok => { heard.add(say); sentences++; if (!ok) no(say, `${name}, ${way}`); };
        for (const [k, t] of Object.entries(NAMES)) if (say === S.centre(t)) known = k;
        const m = say?.match(/^Now the (\w+) and (\w+) edge, highlighted in pink\.$/); if (m) { is(marks.map(id => NAMES[col(id)]).sort().join() === [m[1], m[2]].sort().join()); }
        // the opening (#80): what is done, what is left, and the places that are lit. Here the yellow face is on top
        const nine = [...'UDFRBL'].flatMap(f => ['11', '13', '15', '31', '33', '35', '51', '53', '55'].map(k => f + k)), lit = nine.filter(id => a.lit && !isPale(c, id, a.lit)), flat = id => id[0] === 'U' || id[0] === 'D', row = r => id => !flat(id) && id[1] === r, right = l => l.every(id => col(id) === ctr(id[0]));
        const at = (...l) => l.length === lit.length && l.every(id => lit.includes(id)), one = nine.filter(id => id[0] === 'U' || row('1')(id)), two = nine.filter(id => row('3')(id) && id[2] !== '3'), cross = nine.filter(id => id[0] === 'D' && id.includes('3') || row('5')(id) && id[2] === '3'), four = nine.filter(id => id[0] === 'D' && !id.includes('3') || row('5')(id) && id[2] !== '3');
        if (say === S.first5) is(ctr('U') === 'Y' && right(one) && at(...one)); if (say === S.second5.left) is(!right(two) && at(...two)); if (say === S.second5.done) is(right(two) && at(...two));
        if (say === S.cross5.left) is(ctr('D') === 'W' && !(right(two) && right(cross)) && at(...cross)); if (say === S.cross5.done) is(right(two) && right(cross) && at(...cross));
        if (say === S.corners5.left) is(!(right(two) && right(cross) && right(four)) && at(...four)); if (say === S.corners5.only) is(right(two) && right(cross) && !right(four) && at(...four));
        if (say === S.in3[5]) is(JSON.stringify((a.flash || []).map(m => m.place).sort()) === JSON.stringify([...nine].sort()) && a.flash.every(m => m.colour === 'cyan' && m.only)); if (say === S.wide) is(true);
        if (a.lit && say === undefined) no('a part is lit without a word', name);
        if (say === S.white) is(ctr('U') === 'W');
        if (say === S.already.middle) is(mid === 4); if (say === S.already.up) is(white === 4); if (say === S.already.sides) is([...'FRBL'].every(fit)); if (say === S.already.places) is(homes === 4); if (say === S.already.twist) is([...'FRBL'].every(f => Object.values(CORNER).every(k => col(k[0]) === 'W')));
        [1, 2, 3].forEach(n => { if (say === S.some(n)) is(mid === n); });
        if (say === S.seek) is(noWhite > 0); if (say === S.stuck) is(noWhite === 0 && mid < 4);
        if (say === S.goes.FR || say === S.goes.FL) is(top('F')[1] === ctr('F') && top('F')[0] === ctr(say === S.goes.FR ? 'R' : 'L'));
        if (say === S.home) is(mid > 0);
        if (say === S.shape.dot || say === S.makes.dot || say === S.makesFirst.dot) is(white === 0); if (say === S.shape.L || say === S.makes.L || say === S.makesFirst.L) is(white === 2 && (top('F')[0] === 'W') !== (top('B')[0] === 'W'));
        if (say === S.shape.line || say === S.makes.line || say === S.makesFirst.line) is(white === 2 && (top('F')[0] === 'W') === (top('B')[0] === 'W')); if (say === S.cross) is(white < 4);
        if ((say === S.makes.L || say === S.makesFirst.L) && !(top('B')[0] === 'W' && top('L')[0] === 'W')) no(say + ' (the L is not at the back and the left)', name);
        if ((say === S.makes.line || say === S.makesFirst.line) && !(top('R')[0] === 'W' && top('L')[0] === 'W')) no(say + ' (the line is not from left to right)', name);
        if (say === S.backLeft) is(top('L')[1] === ctr('B')); if (say === S.backFront) is(top('F')[1] === ctr('B')); if (say === S.lastTwo) is(fit('R') && fit('B') && !fit('L') && !fit('F'));
        if (say === S.one) is(homes === 1 && Object.entries(CORNER).some(([k, l]) => home(k) && l.every(id => marks.includes(id)))); if (say === S.none5) is(homes === 0); if (say === S.round || say === S.roundAgain) is(homes === 1 && home('FR'));
        if (say === S.find1) is(fr[0] === 'W'); if (say === S.times[2]) is(fr[2] === 'W'); if (say === S.times[4]) is(fr[1] === 'W');
        if (say === S.faces) is(Object.values(CORNER).every(k => col(k[0]) === 'W'));
        for (const t of Object.values(NAMES)) if (say === S.noTurn(t)) is(NAMES[ctr('F')] === t);
      }
      if (move) { c.turn(move); if (known && s.part === 5 && /^y/.test(move) && !acts.slice(i + 1).some(x => /^y/.test(x.move || ''))) { sentences++; if (c.colours.F33 !== known) no('the centre that must be in front', name); known = null; } }
    }
    if (s.part === 5) {
      const says = acts.map(a => tell(typeof a === 'string' ? a : a.say)), col = id => c.colours[id], top = f => EDGE[f].map(col), ctr = f => col(f + '33'), then = (say, ok) => { if (!says.includes(say)) return; heard.add(say); sentences++; if (!ok()) no(say + ' (after the turn)', `${name}, ${way}`); }, up = f => top(f)[0] === 'W';
      then(SAY5.above, () => top('F')[1] === ctr('F') && !top('F').includes('W')); then(SAY5.hold4.L, () => up('L') && up('B')); then(SAY5.hold4.line, () => up('L') && up('R')); then(SAY5.right4, () => up('R') && top('R')[1] === ctr('R'));
      then(SAY5.stay5, () => CORNER.FR.map(col).sort().join('') === ['W', ctr('F'), ctr('R')].sort().join('')); for (const t of [SAY5.find, SAY5.find1]) then(t, () => col('U55') !== 'W'); then(SAY5.faces, () => solved5(c));
    }
    if (known && s.part === 5) { if (c.colours.F33 !== known) no('the centre that must be in front', name); known = null; }
    if (s.after && JSON.stringify(c.colours) !== JSON.stringify(s.after.colours)) { no('the turns are not those of the step', name); c = s.after.copy(); }
  }
}
const no = (what, where) => wrong.set(what, [...(wrong.get(what) || []), where]);
if (process.argv[2] === 'broken') {
  let missed = 0; for (swap of SWAPS) { wrong.clear(); for (const way of ['learn', 'quick']) for (let k = 0; k < 12; k++) check(mixed(), way, `mixed ${k}`); const n = [...wrong.values()].flat().length; if (!n) missed++; console.log(`${n ? 'found ' : 'MISSED'} ${swap[0]}: ${n} times`); }
  process.exit(missed ? 1 : 0);
}
for (const way of ['learn', 'quick']) { for (const b of bank) check(ready(b), way, b.name); for (let k = 0; k < N; k++) check(mixed(), way, `mixed ${k}`); }
const flat = o => Object.values(o).flatMap(v => (typeof v === 'string' ? [v] : typeof v === 'object' ? flat(v) : [])), silent = flat(SAY5).filter(t => !heard.has(t));
for (const [w, l] of wrong) console.log(`WRONG ${l.length} times: ${w} (${l[0]})`);
if (process.argv.includes('-v')) console.log('not checked:\n  ' + silent.join('\n  '));
console.log(`${sentences} sentences of step 5 looked at, ${heard.size} different ones, ${wrong.size} wrong`);
process.exit(wrong.size || heard.size < 40 ? 1 : 0);
