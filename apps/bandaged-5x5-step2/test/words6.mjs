// Is every sentence of step 6 true for the cube that the reader sees at that moment? Like words5.mjs: it looks at the colours by itself, not at what the solution thinks. Also: the outlines are on the pieces that the sentence means.
//   node words6.mjs broken   is the check strict? Says one sentence in the place of another, or puts the outline on another square: each must be found
//   node words6.mjs [N]      N mixed cubes (the small pieces of a solved cube, mixed by the guide's own cases of step 6, with U, u and y between them), and the ready cubes
import fs from 'node:fs';
import { readLater, readPage } from '../src/page.js';
import { script } from '../src/guide.js';
import { ready } from '../src/bank.js';
import { kind, pieceOf } from '../src/cube.js';
import { SAY6, solved } from '../src/guide6.js';
import { SAY5 } from '../src/guide5.js';
const read = f => fs.readFileSync(new URL('../../../guides/bandaged-5x5/' + f, import.meta.url), 'utf8'), { cases } = readPage(read('index.html')), later = readLater(read('index.html'), JSON.parse(read('algs.json')), read('../beginner-3x3/index.html'));
const bank = JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url))), N = +(process.argv[2] || 60), C = { F: 'B', R: 'R', B: 'G', L: 'O', U: 'Y', D: 'W' };
let seed = 6; const rnd = n => { seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) % n; };
const MOVES = Object.values(later[6]).filter(Array.isArray).flat().map(c => c.moves).filter(m => m && m !== 'u');
if (MOVES.length < 10) throw new Error('too few cases of step 6: ' + MOVES.length);
const BASE = script(ready(bank[20]), cases, 'quick', 'bank', later).at(-1).after;      // solved, by the app
const mixed = (few = 0) => { const c = BASE.copy(); if (c.colours.U33 !== 'W') c.turn('z2'); for (let k = 0; k < (few || 25); k++) c.turn([MOVES[rnd(MOVES.length)], ['U', 'U2', "U'"][rnd(3)], ['y', "y'", 'y2'][rnd(3)], ...(rnd(6) ? [] : ['u'])].join(' '));
  for (let k = 0; k < 4 && c.colours.F13 !== c.colours.F33; k++) c.turn('U'); return c.turn('z2'); };
// by hand: the edge halves [square on top or on the left/front, square on the side], and the five places of a side face that aren't part of a long tile
const TOP = { F: [['U54', 'F14'], ['U52', 'F12']], B: [['U14', 'B12'], ['U12', 'B14']], L: [['U41', 'L14'], ['U21', 'L12']], R: [['U45', 'R12'], ['U25', 'R14']] }, SIDES = [['F25', 'R21'], ['R25', 'B21'], ['B25', 'L21'], ['L25', 'F21']], FREE = ['22', '23', '24', '32', '34'];
const NAMES = { W: 'white', Y: 'yellow', R: 'red', O: 'orange', G: 'green', B: 'blue' }, S = SAY6, all = Object.values(TOP).flat();
const SWAPS = [['goes', S.goes6.F25, S.goes6.F21], ['colours of a half', S.half('red', 'blue'), S.half('red', 'green')], ['which edge', S.from.L, S.from.R], ['on top or on the side', S.way6.U, S.way6.side], ['stuck or not', S.seekHalf, S.stuck6], ['the back edge', S.inBack, S.empty6], ['wrong ones', S.missing(1), S.missing(2)], ['wrong ones, more', S.missing(4), S.missing(5)],
  ['colour of a centre', S.piece6('red'), S.piece6('blue')], ['face', S.face6('orange'), S.face6('green')], ['none on top', S.bring6, S.noneTop('red')], ['line', S.line6, S.front6], ['parity', S.parity, S.lastEdges], ['a good half', S.goodBack, S.now2], ['the two parts', S.half1, S.half2], ['part 1 is done', S.done1, S.half1], ['the edges are done', S.line6, S.end6], ['outline']];
let swap = null; const tell = t => (!swap || !swap[1] ? t : t === swap[1] ? swap[2] : t === swap[2] ? swap[1] : t);
/** The step that ends the row of moves that begins with s. */
const rowEnd = (steps, s) => { let e = s; for (let i = steps.indexOf(s) + 1; !s.together && steps[i]?.sequence === s.sequence && steps[i].at; i++) e = steps[i]; return e; };
/** The next step says that no piece is on top: so one is fetched from another side first, and the named face waits. */
const acts6 = (steps, s) => (steps[steps.indexOf(s) + 1]?.acts || []).some(a => Object.values(NAMES).some(n => (a.say || a) === S.noneTop(n)));
const heard = new Set(), wrong = new Map(), no = (what, where) => wrong.set(what, [...(wrong.get(what) || []), where]); let sentences = 0;
function check(cube, way, name) {
  const steps = script(cube, cases, way, 'bank', later); if (steps.at(-1).end !== true || !solved(steps.at(-1).after)) return no('the cube is not solved', name);
  let c = steps[0].cube.copy();
  const col = id => c.colours[id], ctr = f => col(f + '33'), good = p => p.every(id => col(id) === ctr(id[0])), at = f => TOP[f].filter(good).length, side = p => p.find(id => id[0] !== 'U');
  for (const s of steps) {
    const six = s.part === 6 || s.place?.part === 6, acts = s.acts || [], where = `${name}, ${way}, "${s.title}"`, true6 = (say, ok, when = '') => { heard.add(say); sentences++; if (!ok) no(say + when, where); };
    // cyan: the same way for both kinds. An outline goes round the whole piece
    const pick = (l, colour) => (l || []).filter(m => m.colour === colour).flatMap(m => m.place.split(' ').flatMap(id => (m.only ? [id] : pieceOf(id)))), off = l => (swap?.[0] === 'outline' ? l.map(id => ({ U: 'F', F: 'R', R: 'B', B: 'L', L: 'U', D: 'D' })[id[0]] + id.slice(1)) : l);
    let late = [];
    for (const [i, a] of acts.entries()) {
      const plain = typeof a === 'string', say = tell(plain ? a : a.say), next = acts.slice(i).find(x => x.along || x.marks), l = a.marks || a.along || (acts.slice(i).some(x => x.move) ? s.before || next?.along || next?.marks : s.marks), orange = off(pick(l, 'orange')), cyan = pick(l, 'cyan'), wing = orange.length === 2 ? orange : null;
      if (six && say) {
        const m = say.match(/^Now the (\w+) and (\w+) half, highlighted in pink\.$/); if (m) true6(say, wing && wing.map(id => NAMES[col(id)]).sort().join() === [m[1], m[2]].sort().join());
        const white = all.filter(p => !p.some(id => col(id) === 'W')).length, sides = SIDES.filter(good).length;
        if (say === S.seekHalf) true6(say, white > 0); if (say === S.stuck6) true6(say, white === 0 && sides < 4);
        if (say === S.goes6.F25 || say === S.goes6.F21) true6(say, wing && wing.every(id => 'UF'.includes(id[0])) && col(side(wing)) === ctr('F') && col(wing.find(id => id[0] === 'U')) === ctr(say === S.goes6.F25 ? 'R' : 'L'));
        if (say === SAY5.home) true6(say, orange.length && orange.every(id => col(id) === ctr(id[0])));
        for (const [f, t] of Object.entries(S.from)) if (say === t) true6(say, wing && wing.some(id => id[0] === f) && wing.some(id => id[0] === 'U'));
        if (say === S.way6.U || say === S.way6.side) true6(say, wing && (col(wing.find(id => id[0] === 'U')) === 'W') === (say === S.way6.U) && wing.some(id => col(id) === 'W'));
        if (say === S.inBack) true6(say, wing && wing.some(id => col(id) === ctr('B')));
        if (say === S.empty6) true6(say, ![...TOP.L, ...TOP.R].some(p => p.some(id => col(id) === ctr('F') || col(id) === ctr('B'))) && at('F') + at('B') < 4);
        if (say === S.push) true6(say, wing && !good(wing)); if (say === S.lastEdges) true6(say, at('L') === 2 && at('R') === 2 && at('F') + at('B') < 4); if (say === S.four) true6(say, at('F') + at('B') === 0);
        if (say === S.parity) { const bad = all.filter(p => !good(p)); true6(say, bad.length === 2 && sides === 4 && bad.flat().every(id => orange.includes(id)) && orange.length === 4); }
        const face = Object.entries(NAMES).find(([, n]) => say === S.piece6(n) || say === S.noneTop(n) || say === S.back6(n) || say === S.face6(n));
        for (let n = 1; n <= 5; n++) if (say === S.missing(n)) { /* the face that is named; it can wait on another side while a piece is fetched */ const f = [...'FRBL'].find(x => s.title === `The ${NAMES[ctr(x)]} face`); true6(say, f && FREE.filter(k => col(f + k) !== ctr(f)).length === n && cyan.length === n && cyan.every(id => id[0] === f && col(id) !== ctr(f))); }
        if (face && say === S.piece6(face[1])) true6(say, orange.length === 1 && cyan.length === 1 && orange[0][0] === 'U' && col(orange[0]) === face[0] && ctr('F') === face[0] && cyan[0][0] === 'F' && col(cyan[0]) !== face[0] && kind(orange[0]) === kind(cyan[0]));
        if (face && say === S.noneTop(face[1])) { const k = pick(acts[i + 1]?.marks, 'orange')[0]; true6(say, k && !['22', '23', '24', '32', '34', '42', '43', '44'].some(x => kind('U' + x) === kind(k) && col('U' + x) === face[0])); }
        if (say === S.elsewhere) true6(say, orange.length === 1 && orange[0][0] !== 'U' && col(orange[0]) !== ctr(orange[0][0]) && steps.length > 0);
        if (face && say === S.back6(face[1])) late.push([say, () => ctr('F') === face[0]]); if (face && say === S.face6(face[1])) late.push([say, () => { const o = pick(s.marks, 'cyan'); return o.length > 0 && o.every(id => ctr(id[0]) === face[0]) && (ctr('F') === face[0] || acts6(steps, s)); }]);
        if (say === S.end6) { true6(say, 'FRBL'.split('').every(f => FREE.every(k => col(f + k) === ctr(f)))); late.push([say, () => solved(c)]); }
        if (say === S.line6) late.push([say, () => [...'FRBL'].every(f => col(f + '13') === ctr(f) && col(f + '11') === ctr(f))]);
        if (say === S.above6) late.push([say, () => { const p = pick(s.marks, 'orange'), k = side(p); return p.length === 2 && col(k) === ctr(k[0]); }]);
        if (say === S.front6) late.push([say, () => { const p = pick(s.marks, 'orange'); return p.length === 2 && side(p)[0] === 'F' && col(side(p)) === ctr('F'); }]);
        if (say === S.up6) late.push([say, () => pick(rowEnd(steps, s).marks, 'orange').every(id => id[0] === 'U')]);
        if (say === S.half1) true6(say, at('F') + at('B') < 4 && at('L') + at('R') < 4 && s.place.half === 1); if (say === S.half2) true6(say, at('F') + at('B') === 4 && at('L') + at('R') < 4 && s.place.half === 2); if (say === S.done1) true6(say, at('F') + at('B') === 4 || at('L') + at('R') === 4);
        if (say === S.now2) late.push([say, () => at('L') === 2 && at('R') === 2 && at('F') + at('B') < 4]); if (say === S.goodBack) late.push([say, () => at('B') > 0]);
        if (say === S.bring6) late.push([say, () => { const o = pick(s.marks, 'orange')[0], x = pick(s.marks, 'cyan')[0]; return o[0] === 'U' && x[0] === 'F' && kind(o) === kind(x) && col(o) === ctr('F'); }]);
      }
      if (a.move) c.turn(a.move);
    }
    if (six) for (const l of s.lines || []) { const m = /^(\w+) of (four|eight) in place already$/.exec(l.text); if (m) true6('... in place already', ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight'].indexOf(m[1]) === (m[2] === 'four' ? SIDES : all).filter(good).length); }
    for (const [say, ok] of late) true6(say, ok(), ' (when the step is over)');
    if (s.after && JSON.stringify(c.colours) !== JSON.stringify(s.after.colours)) { no('the turns are not those of the step', where); c = s.after.copy(); }
  }
}
if (process.argv[2] === 'broken') {
  let missed = 0; for (swap of SWAPS) { wrong.clear(); for (const way of ['learn', 'quick']) for (let k = 0; k < 10; k++) check(mixed(), way, `mixed ${k}`); const n = [...wrong.values()].flat().length; if (!n) missed++; console.log(`${n ? 'found ' : 'MISSED'} ${swap[0]}: ${n} times`); }
  process.exit(missed ? 1 : 0);
}
for (const way of ['learn', 'quick']) { for (const b of bank) check(ready(b), way, b.name); for (let k = 0; k < N; k++) check(mixed(k % 3 ? 0 : 3), way, `mixed ${k}`); }
const flat = (o, k) => Object.entries(o).flatMap(([n, v]) => (typeof v === 'string' ? [`${n}: ${v}`] : typeof v === 'object' ? flat(v) : [n]));
for (const [w, l] of wrong) console.log(`WRONG ${l.length} times: ${w} (${l[0]})`);
if (process.argv.includes('-v')) console.log('not checked:\n  ' + flat(S).filter(t => ![...heard].some(h => t.endsWith(h))).join('\n  '));
console.log(`${sentences} sentences of step 6 looked at, ${heard.size} different ones, ${wrong.size} wrong`);
process.exit(wrong.size || heard.size < 40 ? 1 : 0);
