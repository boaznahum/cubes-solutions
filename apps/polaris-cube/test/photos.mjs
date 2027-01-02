// The whole way: six photos -> the sides -> their colours -> the Polaris (#236).   node test/photos.mjs [cubes of each kind, 4] [WORD: only kinds with it: real, "real, dark", "drawn, shine"] [seed]      TELL=1: also every reading of a cube that came out wrong
// First Boaz's own six photos of one mixed cube, as they are and in other light, tilted, with a lamp's shine, in any order and turned; and his six of the solved one. Then drawn photos of cubes mixed by chance.
// Right: the cube is found, alone or among those that the reader is asked about. Asked for new photos: allowed, but counted. A wrong cube without a word: never.
import { assemble } from '../src/assemble.js';
import { FIELDS, SIDES, possible, read } from '../src/hand.js';
import { PLACES, SPUN, findFace, readFace } from '../src/photos.js';
import { CLOSE, OPEN } from '../src/way.js';
import { mix as turnsOf } from '../src/live.js';
import { solved, step } from '../src/cube.js';
import { KINDS, again, draw, random } from './draw_photo.mjs';
import { COLOURS, MIXED, load } from './load.mjs';
const N = +process.argv[2] || 4, word = process.argv[3] || '', r = random(+process.argv[4] || 11), n = k => Math.floor(r() * k), mix = l => l.map(x => [r(), x]).sort((a, b) => a[0] - b[0]).map(x => x[1]);
let bad = 0, slow = 0; const line = (ok, t) => { if (!ok) bad++; console.log(ok ? 'ok   ' : 'WRONG', t); };
const spun = (l, w) => { for (let k = 0; k < w; k++) l = SPUN.map(i => l[i]); return l; }, solve = f => { const t = performance.now(), x = assemble(f); slow = Math.max(slow, performance.now() - t); return x; };
/** Does this cube show these six sides? seen: for each photo its 13 letters. */
const shows = (c, seen) => seen.every((s, p) => { const got = []; for (const id of FIELDS) if (c.at[id][0] === p) got[c.at[id][1]] = c.colours[id]; return got.join('') === s.join(''); });
/** One round: photos [{img, q}], what they show; the finder and the reader, then the cube. */
function round(count, photos, seen, tell) {
  const faces = photos.map(({ img, q }, i) => { const f = findFace(img), side = Math.hypot(q[0][0] - q[1][0], q[0][1] - q[1][1]), hit = w => q.every((p, k) => Math.hypot(p[0] - f.q[(k + w) % 4][0], p[1] - f.q[(k + w) % 4][1]) < side * .08), w = [0, 1, 2, 3].find(hit); count.all++; if (w !== undefined) count.found += f.sure ? 1 : 0; else if (f.sure) { count.elsewhere++; tell?.(`photo ${i + 1} elsewhere`); } return readFace(img, f.sure && w !== undefined ? [0, 1, 2, 3].map(k => f.q[(k + w) % 4]) : q); });      // not found: the reader puts the four dots there
  const x = solve(faces); if (x.error) { count.again++; tell?.(x.error + ' ' + x.photos); return x; }
  const at = x.cubes.findIndex(c => shows(c, seen)); if (at >= 0) { count[x.cubes.length > 1 ? 'among' : 'alone']++; if (x.unsures[at].length) count.framed++; } else { count[x.unsures[0].length || x.cubes.length > 1 ? 'warned' : 'silent']++; tell?.(`another cube${process.env.TELL ? ': ' + x.found.map(f => `${f.way} ${f.cost.toFixed(0)} strain ${f.strain.toFixed(0)} worth ${f.worth.toFixed(0)} ${f.cubes.some(c => shows(c, seen)) ? 'RIGHT' : 'wrong'} gap ${f.gap.toFixed(0)}`).join(', ') : ''}`); } return x;
}
const none = () => ({ found: 0, all: 0, elsewhere: 0, alone: 0, among: 0, framed: 0, again: 0, warned: 0, silent: 0 }), says = c => `${c.found} of ${c.all} sides found${c.elsewhere ? `, ${c.elsewhere} IN A WRONG PLACE` : ''}; the right cube ${c.alone}, among several ${c.among} (with pink frames ${c.framed}); new photos ${c.again}; another cube with a warning ${c.warned}, without a word ${c.silent}`;

if (!word || word.startsWith('real')) {
  const seen = Object.fromEntries(COLOURS.map(c => { const m = MIXED[c].replace(/ /g, ''); return [c, [...m[6] + m.slice(0, 6) + m.slice(7)]]; })), own = c => { const img = load(`mixed1-${c}-star-straight`, 675, 900); return { img, q: findFace(img).q }; }, mixed = Object.fromEntries(COLOURS.map(c => [c, own(c)]));
  if (!word || word === 'real') {
  { const c = none(), x = round(c, COLOURS.map(k => mixed[k]), COLOURS.map(k => seen[k])); line(c.found === 6 && c.alone && possible(x.cubes[0].colours).why === '', `Boaz's six photos: ${says(c)}`); }
  { const c = none(), x = round(c, COLOURS.map(k => { const img = load(`face-solved-${k}-straight`, 675, 900); return { img, q: findFace(img).q }; }), COLOURS.map(k => Array(13).fill(k[0].toUpperCase()))); line(c.found === 6 && c.alone, `his six of the solved cube: ${says(c)}`); void x; }
  { let ok = 0; const f = Object.fromEntries(COLOURS.map(k => [k, readFace(mixed[k].img, mixed[k].q).squares])), M = 12; for (let i = 0; i < M; i++) { const order = mix(COLOURS), turns = order.map(() => n(4)), x = solve(order.map((k, j) => ({ squares: spun(f[k], turns[j]) }))); if (!x.error && x.cubes.length === 1 && shows(x.cubes[0], order.map((k, j) => spun(seen[k], turns[j])))) ok++; } line(ok === M, `in any order and any way round: ${ok} of ${M}`); }
  { const f = readFace(mixed.red.img, mixed.red.q), x = solve([...COLOURS.slice(0, 5).map(k => readFace(mixed[k].img, mixed[k].q)), { squares: spun(f.squares, 1) }]); line(x.error === 'twice' && x.photos.join() === '3,5', `one side twice: ${x.error} ${x.photos}`); }
  }
  const LIGHT = { 'a warm lamp': () => { const b = .45 + r() * .3; return () => ({ lamp: [1, .85, b] }); }, 'cold light': () => () => ({ lamp: [.7, .85, 1] }), dark: () => () => ({ lamp: [.3, .3, .3].map(v => v * (.7 + r() * .6)) }), 'very dark': () => () => ({ lamp: [.1, .1, .1] }), 'another light on each photo': () => () => ({ lamp: [.6 + r() * .4, .8, .5 + r() * .5] }), 'uneven light': () => () => ({ slope: (r() - .5) * 1.4 }), 'big shine, a lamp over most of each side': () => () => ({ shine: [[.3 + r() * .4, .3 + r() * .4, .15 + r() * .35, .3 + r() * .2]] }), 'a lamp that shines on it': () => () => ({ shine: r() < .7 ? [[r(), r(), .1 + r() * .4, .1 + r() * .2]] : [] }), tilted: () => () => ({ tilt: [(r() - .5) * .7, (r() - .5) * .7], turn: (r() - .5) * .6, zoom: .75 + r() * .3 }) };
  for (const [name, make] of Object.entries(LIGHT)) if (word !== 'real' && `real, ${name}`.includes(word)) { const c = none(), why = []; for (let i = 0; i < N; i++) { const o = make(), order = mix(COLOURS); round(c, order.map(k => again(mixed[k].img, mixed[k].q, o())), order.map(k => seen[k]), t => why.push(t)); } line(!c.silent && c.alone + c.among >= N * (name.startsWith('big') ? 0 : .75), `his photos, ${name}: ${says(c)} ${why.join('; ')}`); }
}
/** The six sides of a cube mixed by chance, each photographed some way round. */
const sides = () => { const c = read([OPEN, ...turnsOf(30, r), CLOSE].reduce((a, m) => step(a, m).next, solved())); return mix(SIDES.map(s => spun(PLACES.map(([u, v], i) => c[s.cells.filter(x => x[0].startsWith('star') === !i).map(([id, x, y, w, h]) => [Math.hypot(x + w / 2 - u, y + h / 2 - v), id]).sort((a, b) => a[0] - b[0])[0][1]]), n(4)))); };
for (const [name, make] of Object.entries(KINDS)) if (`drawn, ${name}`.includes(word) && !name.includes('lines')) {
  const c = none(), why = []; for (let i = 0; i < N; i++) { const o = make(r), s = sides(); round(c, s.map(f => draw(f, o(), r)), s, t => why.push(t)); } line(!c.silent && c.alone + c.among >= N * (name.includes('two') ? .5 : .75), `drawn, ${name}: ${says(c)} ${why.join('; ')}`);
}
if (!slow) { console.log("WRONG: no such kind of photo, nothing tested"); process.exit(1); }
console.log(`the slowest cube took ${Math.round(slow)} ms`, bad ? `\n${bad} wrong` : '\nall right'); process.exit(bad ? 1 : 0);
