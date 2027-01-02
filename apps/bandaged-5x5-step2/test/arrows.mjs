// The purple arrows tell the truth (#14), and a piece "elsewhere on the front" of step 4 gets its setup, the case and the undo (#63), in all ready cubes, both ways.
//   node test/arrows.mjs [broken]      broken: mistakes are put in, one at a time; the test must find each. broken 2/4: only the second quarter of them, to run four at once
import fs from 'node:fs';
import { drawn } from '../src/arrows.js';
import { apart } from '../src/apart.js';
import { packed, ready } from '../src/bank.js';
import { carry, moved, pieceOf, spot } from '../src/cube.js';
import { script } from '../src/guide.js';
import { readLater, readPage } from '../src/page.js';
const read = f => fs.readFileSync(new URL('../../../guides/' + f, import.meta.url), 'utf8'), page = read('bandaged-5x5/index.html'), { cases } = readPage(page), later = readLater(page, JSON.parse(read('bandaged-5x5/algs.json')), read('beginner-3x3/index.html'));
const MISTAKES = {
  'the arrow of a setup starts elsewhere': s => ({ ...s, acts: s.acts.map(a => (a.arrows?.[0]?.[0] === 'turn' ? { ...a, arrows: [['turn', a.arrows[0][1], 'F22']] } : a)) }),
  'the arrow of a case ends elsewhere': s => ({ ...s, acts: s.acts.map(a => (a.arrows ? { ...a, arrows: a.arrows.map(l => (l[0] === 'to' ? ['to', l[1], 'U22'] : l)) } : a)) }),
  'no arrow before the case': s => ({ ...s, acts: s.acts.map(a => (a.arrows?.[0]?.[0] === 'to' ? a.say : a)) }),
  'the arrow of a long tile ends elsewhere': s => ({ ...s, acts: s.acts.map(a => (a.arrows?.[0]?.[0] === 'tile' ? { ...a, arrows: [['tile', a.arrows[0][1], 'F12 F22']] } : a)) }),
  'no arrow for a long tile': s => ({ ...s, acts: s.acts.map(a => (a.arrows?.[0]?.[0] === 'tile' ? a.say : a)) }),
  'step 5: the round arrow of a turn starts elsewhere': s => five(s, 'turn', l => ['turn', l[1], 'B13']),
  'step 5: the round goes the other way': s => five(s, 'round', ([k, a, b, c]) => [k, c, b, a]), 'step 5: another swap': s => five(s, 'swap', l => ['swap', l[1], 'U35']), 'step 5: down on the other side': s => five(s, 'in', l => ['in', -l[1]]),
  'step 5: a white edge goes the other way': s => five(s, 'go', l => ['go', l[2], l[1]]), 'step 5: another corner turns': s => (s.place?.stage === 'twist' ? five(s, 'roll', () => ['roll', 'F11', 'U51']) : s), 'step 5: a white edge goes elsewhere': s => five(s, 'go', l => ['go', l[1], l[1] === 'U31' ? 'U35' : 'U31']), 'step 1: no arrow for a corner that turns': s => ({ ...s, acts: s.acts.map(a => (a.arrows?.[0]?.[0] === 'tip' ? { ...a, arrows: [] } : a)) }), 'step 6: no arrow for a setup': s => (s.place?.part === 6 && s.sequence ? { ...s, acts: s.acts.map(a => (a.arrows?.[0]?.[0] === 'turn' ? { ...a, arrows: [] } : a)) } : s),
  'step 5: no arrow': s => (s.place?.part === 5 ? { ...s, acts: s.acts.map(a => (a.arrows ? { ...a, arrows: [] } : a)) } : s),
  'merged in step by step': s => (s.gaps ? { ...s, sequence: [...s.sequence.slice(0, -2), 'Fw'] } : s),
  'not said how it was merged': s => ({ ...s, sum: undefined }),
};
function five(s, kind, change) { return s.place?.part === 5 ? { ...s, acts: s.acts.map(a => (a.arrows?.some(l => l[0] === kind) ? { ...a, arrows: a.arrows.map(l => (l[0] === kind ? change(l) : l)) } : a)) } : s; }
/** The arrows of step 5 (as in the 3x3 app, test/like3.mjs), against what the row does to the cube. rest: all moves from here to the end of the case. */
function step5(s, rest, no) {
  const list = s.acts.flatMap(a => a.arrows || []), stage = s.place.stage, end = (id, moves = s.sequence) => moves.reduce(moved, id), on = (id, to) => pieceOf(to).includes(end(id)), white = (c, id) => c.colours[id] === 'W', orange = s.before.filter(m => m.colour === 'orange').flatMap(m => pieceOf(m.place)), after = s.cube.copy().turn(s.sequence.join(' '));
  const none = stage === 'twist' && s.place.id !== 'set' && s.more; if (!list.length !== none) no(none ? 'an arrow too many' : 'no arrow in step 5');
  for (const [kind, a, b, c] of list) {
    if (kind === 'go') { if (stage !== 'up' || !white(s.cube, a) || end(a) !== b || !pieceOf(a).some(id => id[0] === 'U') || pieceOf(a).includes(b)) no(`step 5: the arrow go ${a} ${b} isn't the way of a white square`); continue; }
    const ok = kind === 'turn' ? a === s.sequence[0] && (c || 1) === s.sequence.length && (orange.includes(b) || stage === 'twist' && !orange.length && pieceOf(b).includes('F15') || stage === 'up' && s.more && pieceOf(b).some(id => id[0] === 'U' && white(s.cube, id))) : kind === 'swap' ? on(a, b) && on(b, a) : kind === 'round' ? on(a, b) && on(b, c) && on(c, a) : kind === 'in' ? on('U53', a > 0 ? 'F35' : 'F31') : kind === 'pop' ? end('F35')[0] === 'U' || pieceOf(end('F35')).some(id => id[0] === 'U')
      : kind === 'roll' && stage === 'twist' ? white(s.cube, a) && orange.includes(a) && white(s.cube.copy().turn(rest.join(' ')), b) : kind === 'roll' ? !white(s.cube, b) && white(after, b) : false;
    if (!ok || kind === 'roll' && !pieceOf(a).includes(b)) no(`step 5: the arrow ${[kind, a, b, c].filter(x => x).join(' ')} isn't what the moves do`);
  }
  if (stage === 'up' && s.sequence.length > 1) { const change = ['UF', 'UR', 'UB', 'UL'].map(at => spot(at, 'U')).filter(id => !pieceOf(id).includes(end(id))).length; if (change !== 3 || list.length !== 3) no(`${list.length} arrows in the cross, ${change} edges go to another place`); }
}
/** Which way the squares of the front go, on the picture: 1 to the right, -1 to the left; for a piece on the front, where it goes. */
function goes(l) {
  const [pts] = drawn([l]), a = pts[0], b = pts[pts.length - 1];
  if (l[0] !== 'turn' || l[2]) return null;
  const to = carry(l[1]), row = ['F13', 'F23', 'F33', 'F43', 'F53'].find(id => to[id][0] !== 'F'); if (!row) return true;      // (z2)
  return Math.sign((b[0] - b[2]) - (a[0] - a[2])) === (to[row][0] === 'R' || to[row][0] === 'B' ? 1 : -1);
}
function check(spoil) {
  const bad = [], no = t => { if (!bad.includes(t)) bad.push(t); }; let arrows = 0, setups = 0; const rows = {};
  const known = later[4].filter(c => apart(c, later[4])).map(c => c.id).sort().join(); if (known !== 's4-t-row3-L,s4-t-row3-R,s4-x-row4-L') no(`taken apart: ${known}`);
  for (const c of JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url)))) for (const way of ['learn', 'quick']) {
    const all = script(ready(c), cases, way, 'bank', later).map(s => (spoil ? spoil(s) : s)), where = s => `${c.name}, ${way}, "${s.title}"`; let told = new Set();
    all.forEach((s, i) => {
      // each orange piece that a row takes to another place has its arrow, and no other has one
      if (s.sequence && !s.at && s.place?.part === 5) { rows[5] = (rows[5] || 0) + 1; const rest = []; for (let k = i, n = 0; all[k]?.sequence && (k === i || n > 0 || all[k].more); k++) { if (n <= 0) n = all[k].sequence.length; n -= all[k].turn.length; rest.push(...all[k].turn); } step5(s, rest, t => no(`${where(s)}: ${t}`)); }
      if (s.sequence && !s.at && s.place?.part !== 4 && s.place?.part !== 5) {
        const from = s.tiles || (s.tile ? [s.tile] : (s.before || []).filter(m => m.colour === 'orange' && !m.only).map(m => m.place)), of = id => pieceOf(id.split(' ')[0]).slice().sort().join(), led = /^y/.test(s.sequence[0]) && s.sequence.length > 1, go = (s.place.id === 'twist' ? [] : led ? from.map(p => moved(p, s.sequence[0])) : from).filter(p => of((led ? s.sequence.slice(1, -1) : s.sequence).reduce(moved, p)) !== of(p)).map(of).sort().join('|');
        const has = s.acts.flatMap(a => (a.arrows || []).filter(l => l[0] === 'tile').map(l => of(l[1]))).sort().join('|'); const whole = /^y/.test(s.sequence[0]) && s.sequence.length === 1;      // the whole cube turns: the arrow of the turn, not of the piece
        if (whole ? !s.acts.some(a => a.arrows?.some(l => l[0] === 'turn' && l[1] === s.sequence[0])) : has !== go) no(`${where(s)}: arrows from ${has || 'nowhere'}, not from ${go || 'nowhere'}`); if (go) rows[s.place?.part || 2] = (rows[s.place?.part || 2] || 0) + 1;
      }
      if (s.sequence && !s.acts.some(a => a.arrows?.length) && !(s.place?.part === 5 && s.place.stage === 'twist' && s.more)) no(`${where(s)}: a row without an arrow (#265)`);
      let at = s.tiles?.[0] || s.marks.find(m => m.colour === 'orange')?.place;
      for (const [k, a] of s.acts.entries()) {
        for (const l of a.arrows || (a.move && !s.sequence ? [['turn', a.move]] : [])) {
          arrows++; if (goes(l) === false) no(`${l.join(' ')}: the wrong way`);
          if (l[0] === 'turn' && l[2] && s.place?.part !== 5) { if (l[2] !== at) no(`${where(s)}: the setup's arrow isn't at the piece`); at = moved(l[2], l[1]); }
          if (l[0] === 'to' || l[0] === 'tile') {      // the piece really goes from here to there: the moves of this row that come after the arrow, up to the undo
            const rest = s.acts.slice(k).filter(x => x.move).map(x => x.move), short = l[0] === 'to' && a.arrows.length > 1;
            const from = short ? moved(l[1], rest[0] === 'F' ? "F'" : 'F') : l[1];      // Advanced: both arrows are there before the setup
            if (l[0] === 'tile' && /^y/.test(rest.at(-1))) rest.pop();      // step 1: at its end the whole cube turns back
            if (rest.reduce(moved, from) !== l[2]) no(`${where(s)}: the piece doesn't go where the arrow points`);
          }
        }
      }
      if (s.place?.part !== 4 || !s.sequence) return;
      const start = s.together ? !s.start : !s.at, hit = later[4].find(x => x.id === s.place.id), split = apart(hit, later[4]);
      if ((start || s.gaps && (s.at === 1 || s.start === 1)) && !s.acts.some(a => a.arrows)) no(`${where(s)}: no arrow`);
      if (!split) { if (s.sequence.join(' ') !== hit.moves) no(`${where(s)}: other moves than the guide's`); return; }
      if (start) setups++;
      if (start && !told.has(hit.id) && all[i - 1].title !== 'No case starts here') no(`${where(s)}: the first time it isn't explained`); told.add(hit.id);
      const row = s.sequence.join(' ');
      if (way === 'learn' && row !== [split.setup, ...split.core, split.undo].join(' ')) no(`${where(s)}: not the setup, the case and the undo`);
      if (way === 'quick' && (row !== hit.moves || s.sum !== `(= ${split.core.at(-1)} ${split.undo})`)) no(`${where(s)}: not the guide's row, or not how it was merged`);
      if (start) { const cube = s.cube.copy(), long = packed(cube.copy().turn([split.setup, ...split.core, split.undo].join(' '))); if (long !== packed(cube.turn(hit.moves))) no(`${where(s)}: the two ways end in two cubes`); }
    });
  }
  return { bad, arrows, setups, rows };
}
if (process.argv[2] === 'broken') {
  let missed = 0; const [k, n] = (process.argv[3] || '1/1').split('/').map(Number); for (const [name, spoil] of Object.entries(MISTAKES).filter((_, i) => i % n === k - 1)) { const { bad } = check(spoil); if (!bad.length) missed++; console.log(`${bad.length ? 'found' : 'MISSED'}: ${name}${bad.length ? ` (${bad[0]})` : ''}`); }
  process.exit(missed ? 1 : 0);
}
const { bad, arrows, setups, rows } = check();
bad.slice(0, 12).forEach(t => console.log(t)); console.log(`rows with arrows in steps ${Object.entries(rows).map(([k, n]) => `${k}: ${n}`).join(', ')}`); console.log(`${arrows} arrows, ${setups} pieces with a setup, ${bad.length} wrong`); process.exit(bad.length || !setups || [1, 2, 3, 5, 6].some(k => !rows[k]) ? 1 : 0);
