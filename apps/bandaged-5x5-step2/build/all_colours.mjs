// Is there a cube that needs green, blue AND grey? Goes backwards from real cubes that need grey: undoes a case (any case, any hold), and keeps
// the cube before it only if the recipe, on that cube, really chooses that case. Every cube found is real: made by legal turns, yellow layer whole.
// Found on 2026-12-24: 23 cubes, two kinds; one of each is in build/all_colours.json (not in cubes.json yet).
//   python3 build/bank.py grey RUN.txt ... > GREY.json     (cubes of the watcher's runs that used case 10 or 11)
//   node build/all_colours.mjs GREY.json [DEPTH] > FOUND.json
import fs from 'node:fs';
import { readPage } from '../src/page.js';
import { ready } from '../src/bank.js';
import { check, search } from '../src/engine.js';
import { script } from '../src/guide.js';
import { CELLS, PLACE, carry, spec } from '../src/cube.js';
const { cases } = readPage(fs.readFileSync(new URL('../../../guides/bandaged-5x5/index.html', import.meta.url), 'utf8')), DEPTH = +process.argv[3] || 4;
const back = moves => moves.split(' ').reverse().map(m => (m.endsWith('2') ? m : m.endsWith("'") ? m.slice(0, -1) : m + "'")).join(' ');
const turns = (side, dw) => [...Array(side).fill('y'), ...Array(dw).fill('Dw')].join(' ');
// only the 8 long tiles are followed (all that the recipe sees), as in cube.js; the whole cube is made again for what is found
const MOVE = {}, blocks = (at, m) => { const [ax, layers] = spec(m); return at.some(t => { const [x, y] = t.split(' '); return layers.includes(PLACE[x][ax]) !== layers.includes(PLACE[y][ax]); }); };
const step = (at, m) => { const t = MOVE[m] = MOVE[m] || {}, to = carry(m); return at.map(x => t[x] || (t[x] = x.split(' ').map(i => to[i]).join(' '))); };
const go = (at, moves) => { for (const m of moves) at = step(at, m); return at; };
const choose = at => { const memo = {}; return search(cases, (side, dw) => memo[side * 4 + dw] || (memo[side * 4 + dw] = go(at, HOLD[side * 4 + dw]))).fit; }, key = at => at.slice().sort().join();
const HOLD = [], UNDO = [];
for (let side = 0; side < 4; side++) for (let dw = 0; dw < 4; dw++) { const t = turns(side, dw); HOLD.push(t ? t.split(' ') : []); UNDO.push(t ? back(t).split(' ') : []); }
const PLAYS = cases.flatMap(c => c.pictures.map(p => ({ c, p, undo: back(p.moves).split(' ') })));
const seen = new Set();
let level = [];
for (const c of JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))) {
  const grey = script(ready(c), cases, 'quick').filter(s => s.sequence && s.place.colour === 'grey')[0];
  if (!grey) continue;
  // the cube as it was when this search began: before the turns y, Dw
  const steps = script(ready(c), cases, 'quick'), cube = steps.find(s => s.round === grey.round).cube;
  const at = cube.look();
  if (!seen.has(key(at))) { seen.add(key(at)); level.push({ at, from: cube, way: [], used: ['grey'] }); }
}
console.error('different grey places to start from:', level.length);
const found = [];
for (let d = 1; d <= DEPTH && level.length; d++) {
  const next = [];
  let blue = 0, blueFits = 0;
  for (const { at, from, way, used } of level) for (const { c, p, undo } of PLAYS) {
    // the long tiles of other kinds can block a turn too: that is looked at on the whole cube, for what is found
    let held = at, ok = true;
    for (const m of undo) { if (blocks(held, m)) { ok = false; break; } held = step(held, m); }
    if (!ok || !check(p, held).fits) continue;
    if (c.colour === 'blue') blueFits++;
    for (let h = 0; h < 16; h++) {
      const was = go(held, UNDO[h]), k = key(was);
      if (seen.has(k)) continue;
      const fit = choose(was);
      if (!fit || fit.fit.picture !== p || fit.side * 4 + fit.dw !== h) continue;
      const n = { at: was, from, way: [...way, ...undo, ...UNDO[h]], used: [c.colour, ...used] };
      try { from.copy().turn(n.way.join(' ')); } catch { continue; }
      seen.add(k);
      if (c.colour === 'blue') blue++;
      if (new Set(n.used).size === 3) found.push(n);
      next.push(n);
    }
  }
  console.error(`${d} back: ${next.length} cubes; case 9 would have ended here ${blueFits} times, the recipe chose it ${blue} times; all three colours so far: ${found.length}`);
  level = next;
  if (found.length > 200) break;
}
const SORTED = [...CELLS].sort();
console.log(JSON.stringify(found.map(n => n.from.copy().turn(n.way.join(' '))).map(cube => ({ needs: script(cube, cases, 'quick').filter(s => s.sequence).map(s => s.place.number).join(' '), colours: SORTED.map(i => cube.colours[i]).join(''), tiles: cube.tiles.map(t => t.join('-')).join(' ') }))));
