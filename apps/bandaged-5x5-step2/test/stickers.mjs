// Stickers in wrong places (Boaz, issue 15): what does the page say, and is no good cube blamed? From real readings of photos (their colours), without the photos:
//   python3 test/photos.py DIR faces > FACES.json      then   node test/stickers.mjs FACES.json [TIMES]      (TIMES: other stickers for each set and number, 20)
// Two stickers change places, or two pairs, or three: small ones with small ones, long ones with long ones. A sticker with the same colour doesn't count, and centres stay.
import fs from 'node:fs';
import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
import { assemble, COLOUR_OF } from '../src/assemble.js';
import { UP } from '../src/cube.js';
const [file, times = '20', part] = process.argv.slice(2), all = JSON.parse(fs.readFileSync(file)), PARTS = 4, CS = [...'YWBGRO'], FACE_OF = Object.fromEntries(Object.entries(COLOUR_OF).map(([f, c]) => [c, f]));
if (part === undefined) {      // four at once
  const run = promisify(execFile), l = await Promise.all([...Array(PARTS).keys()].map(i => run(process.execPath, [process.argv[1], file, times, String(i)], { maxBuffer: 1e8 }))), sum = {}; let bad = 0;
  for (const { stdout } of l) for (const [what, how, note] of JSON.parse(stdout)) { const s = sum[what] = sum[what] || { n: 0 }; s.n++; s[how] = (s[how] || 0) + 1; if (/^WRONG/.test(how)) { bad++; console.log(`${how}: ${what}: ${note}`); } }
  const told = [2, 4, 6].map(k => { const s = sum[`${k} stickers moved`], real = s['no word: it is a real cube too, nobody can see it'] || 0; return (s.announced || 0) / (s.n - real); });
  for (const [what, { n, ...s }] of Object.entries(sum)) console.log(`${what} (${n}):\n${Object.entries(s).sort((a, b) => b[1] - a[1]).map(([k, v]) => `  ${String(Math.round(100 * v / n)).padStart(3)}%  ${k}`).join('\n')}`);
  console.log(`announced, of those that can be seen: 2, 4, 6 stickers: ${told.map(r => Math.round(100 * r) + '%').join(', ')}`);
  if (told.some(Boolean) && told.some(r => r < .75)) { bad++; console.log('WRONG: too few are announced'); }      // nothing is announced at all: the issue is still open
  const dim = sum['a good cube, bad light'], blamed = dim['BLAMED: moved stickers'] || 0, asked = dim['some squares were hard to read'] || 0;
  console.log(`a good cube with some squares read wrong: ${blamed} of ${blamed + asked} blamed on the stickers`); if (blamed > .05 * (blamed + asked)) { bad++; console.log('WRONG: too many good cubes are blamed'); }
  console.log(bad ? 'WRONG' : 'all right'); process.exit(bad ? 1 : 0);
}
let seed = 7 + +part * 1000; const rnd = n => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return Math.floor(((t ^ t >>> 14) >>> 0) / 4294967296 * n); };
const perms = l => (l.length < 2 ? [l] : l.flatMap((x, i) => perms([...l.slice(0, i), ...l.slice(i + 1)]).map(p => [x, ...p]))), spin = i => (i % 5) * 5 + 4 - Math.floor(i / 5), far = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]), LONG = .75;
/** The square of the cube that each square of each photo shows: the one way that agrees with the good cube, in colours and long tiles. */
function cellsOf(faces, cube) {
  const joined = new Set(cube.tiles.map(t => [...t].sort().join())); let best = [1e12];
  for (const p of perms(CS)) {
    const ref = Object.fromEntries(p.map((c, i) => [c, faces[i].squares[12]])); let cost = 0; const out = [];
    for (let i = 0; i < 6 && cost < best[0]; i++) {
      let mine = [1e12], at = [...Array(25).keys()];
      for (let n = 0; n < 4; n++) {
        const ids = at.map(k => FACE_OF[p[i]] + (Math.floor(k / 5) + 1) + (k % 5 + 1)); let d = ids.reduce((s, id, k) => s + far(faces[i].squares[k], ref[cube.colours[id]]), 0);
        if (d < mine[0]) d += 300 * faces[i].joins.filter(([a, b, v]) => (v > LONG) !== joined.has([ids[a], ids[b]].sort().join())).length;
        if (d < mine[0]) mine = [d, ids]; at = at.map(spin);
      }
      cost += mine[0]; out.push(mine[1]);
    }
    if (cost < best[0]) best = [cost, out];
  }
  return best[1];
}
/** What the reader sees on the page, as look() in src/app.js does it. want: the colours that are really on the cube now */
function says(r, want, tiles) {
  if (r.error === 'moved' || r.moved) return 'announced'; if (r.error) return 'blames the photos: "Two photos show the same face"'; if (r.badTiles) return 'blames the photos: "The six photos don\'t fit together. Take them again"';
  const off = Object.keys(want).filter(id => want[id] !== r.cube.colours[id]).length, same = r.cube.look().sort().join() === tiles;
  const cube = same && !off ? 'the cube as it is' : same ? 'a cube with other colours' : 'A WRONG CUBE, long tiles in wrong places';
  if (!r.yellow && !r.nearly) return r.first ? `"The first layer, the yellow one, isn't done yet, so we begin with step 1", ${r.unsure ? 'and some squares were hard to read' : 'NO WORD about a wrong square'}, ${cube}` : `"Some squares were hard to read. Tap the wrong ones", no "Yes, start" yet, ${cube}`;
  const word = !r.yellow || r.unsure;
  return word ? `"Some small squares were hard to read", "Yes, start", ${cube}` : !r.bad && same && !off ? 'no word: it is a real cube too, nobody can see it' : `no word, "Yes, start", ${cube}`;
}
const out = [];
for (const [n, { set, faces }] of all.entries()) {
  if (n % PARTS !== +part) continue; const good = assemble(faces); if (good.error || good.bad) { out.push(['a good cube', 'WRONG: not read', set]); continue; }
  const how = says(good, good.cube.colours, good.cube.look().sort().join()); out.push(['a good cube', how === 'announced' ? 'WRONG: blamed' : good.moved ? 'WRONG' : 'opens as always', set]);
  // the other way round: nothing was moved, but the light is bad (each photo has its own, and some squares have a shine or a shadow). Then the light is to blame, not the stickers
  for (let t = 0; t < 3 * times; t++) {
    const strong = [.15, .3, .5][t % 3], some = w => Math.exp((rnd(2001) / 1000 - 1) * w);
    const dim = faces.map(f => { const g = [0, 1, 2].map(() => some(strong)); return { joins: f.joins, squares: f.squares.map(q => { const spot = rnd(12) ? 1 : some(2 * strong); return q.map((v, k) => Math.max(0, Math.min(255, v * (g[k] * spot) ** (1 / 2.2)))); }) }; });
    const r = assemble(dim); if (r.error || r.badTiles) { out.push(['a good cube, bad light', 'asks for other photos', set]); continue; }
    out.push(['a good cube, bad light', !r.unsure ? 'read as a real cube' : says(r, good.cube.colours, good.cube.look().sort().join()) === 'announced' ? 'BLAMED: moved stickers' : 'some squares were hard to read', set]);
  }
  const cells = cellsOf(faces, good.cube), tiles = good.cube.look().sort().join(), stickers = [];      // each: the photo, its squares
  faces.forEach((f, i) => { const long = f.joins.filter(j => j[2] > LONG).map(([a, b]) => [a, b]); stickers.push(...long.map(s => [i, s])); for (let k = 0; k < 25; k++) if (k !== 12 && !long.flat().includes(k)) stickers.push([i, [k]]); });
  const colour = ([i, s]) => good.cube.colours[cells[i][s[0]]];
  for (const k of [2, 4, 6]) for (let t = 0; t < +times; t++) {
    const now = faces.map(f => ({ squares: f.squares.slice(), joins: f.joins })), want = { ...good.cube.colours }, used = new Set();
    for (let pair = 0; pair < k / 2;) {
      const a = stickers[rnd(stickers.length)], b = stickers[rnd(stickers.length)]; if (used.has(a) || used.has(b) || a[1].length !== b[1].length || colour(a) === colour(b)) continue; used.add(a); used.add(b); pair++;
      a[1].forEach((x, j) => { const y = b[1][j]; now[a[0]].squares[x] = faces[b[0]].squares[y]; now[b[0]].squares[y] = faces[a[0]].squares[x]; want[cells[a[0]][x]] = colour(b); want[cells[b[0]][y]] = colour(a); });
    }
    out.push([`${k} stickers moved`, says(assemble(now), want, tiles), set]);
  }
}
console.log(JSON.stringify(out));
