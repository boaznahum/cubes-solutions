// Real plastic in real light: the six photos of a solved stickerless Skewb (tools/skewb/photos), with the corners put by hand, must give the solved Skewb. And scrambled ones, put together from the same real fields.
//   node test/real_photos.mjs [scrambles, 40] [how far beside the corners the dots are, 0.03 of a side]
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { CELLS, Cube, FACES, SOLVED } from '../src/cube.js';
import { assemble } from '../src/assemble.js';
import { findFace, readFace } from '../src/photos.js';
import { random } from './draw_photo.mjs';
const DIR = fileURLToPath(new URL('../../../tools/skewb/photos/', import.meta.url)), W = 620, H = 827, N = +process.argv[2] || 40, off = +(process.argv[3] ?? .03), r = random(5), n = k => Math.floor(r() * k);
// two of the faces are cut by the photo's edge
const Q = { W: ['white-front-green-top', [110, 245], [584, 208], [579, 617], [132, 662]], Y: ['yellow-front-green-top', [213, 200], [619, 185], [619, 622], [223, 632]], B: ['blue-front-yellow-top', [68, 132], [611, 134], [602, 612], [92, 614]], G: ['green-front-white-top', [8, 133], [553, 130], [552, 608], [50, 610]], R: ['red-front-green-top', [173, 165], [619, 135], [619, 568], [185, 598]], O: ['orange-front-green-top', [68, 263], [512, 225], [516, 617], [97, 654]] };
const S = { U: ['UULB', 'UURB', 'UURF', 'UULF'], F: ['FULF', 'FURF', 'FDRF', 'FDLF'], R: ['RURF', 'RURB', 'RDRB', 'RDRF'], B: ['BURB', 'BULB', 'BDLB', 'BDRB'], L: ['LULB', 'LULF', 'LDLF', 'LDLB'], D: ['DDLF', 'DDRF', 'DDRB', 'DDLB'] };
const img = Object.fromEntries(Object.entries(Q).map(([c, [name]]) => [c, { w: W, h: H, data: new Uint8ClampedArray(execFileSync('python3', ['-c', `import sys; from PIL import Image, ImageOps; sys.stdout.buffer.write(ImageOps.exif_transpose(Image.open(sys.argv[1])).convert("RGBA").resize((${W}, ${H})).tobytes())`, `${DIR}solved-${name}.jpg`], { maxBuffer: 1e8 })) }]));
const beside = q => q.map(p => { const a = r() * 7, d = r() * off * 480; return [Math.max(0, Math.min(W - 1, p[0] + d * Math.cos(a))), Math.max(0, Math.min(H - 1, p[1] + d * Math.sin(a)))]; }), read = c => readFace(img[c], beside(Q[c].slice(1)));
const held = c => ['', 'y', 'y2', "y'"].flatMap(a => ['', 'side', 'side side', 'side side side', 'y side', "y' side"].map(b => { const x = c.copy().turn(`${b} ${a}`); return CELLS.map(id => x.colours[id]).join(''); })).sort()[0]; let bad = 0;
const by = Object.keys(Q).filter(c => findFace(img[c]).sure); console.log(`found without a hand: ${by.length} of 6 ${by}`);
for (const c in Q) console.log(c, read(c).squares.map(q => q.map(Math.round).join()).join('  '));
{ const x = assemble([...FACES].map(f => read(SOLVED[f]))); const ok = !x.error && x.cubes.some(c => held(c) === held(new Cube(SOLVED))); console.log(ok ? 'ok   ' : 'WRONG', `the six photos: ${x.error ? `${x.error} ${x.photos}` : `${x.cubes.length} Skewb${x.cubes.length > 1 ? 's' : ''}, the solved one is there: ${ok}, hard to read: ${x.unsures[0].join(' ') || 'none'}`}`); if (!ok) bad++; }
const mixed = a => a.map(x => [r(), x]).sort((x, y) => x[0] - y[0]).map(x => x[1]);
{ const orders = ['WRBYGO', ...Array.from({ length: 29 }, () => mixed([...'WRBYGO']).join(''))], wrong = orders.filter(o => { const x = assemble([...o].map(read)); return x.error || x.cubes.length !== 1 || held(x.cubes[0]) !== held(new Cube(SOLVED)); }); console.log(wrong.length ? 'WRONG' : 'ok   ', `the same photos in ${orders.length} orders: one Skewb, the solved one${wrong.length ? `; not with ${wrong}` : ''}`); if (wrong.length) bad++; }
{ let alone = 0, among = 0, warned = 0, again = 0, silent = 0, frames = 0, twice = 0;
  for (let i = 0; i < N; i++) {
    const c = new Cube(SOLVED).turn(Array.from({ length: 40 }, () => ['R', "R'", 'L', "L'", 'y', 'side'][n(6)]).join(' ')), real = Object.fromEntries(Object.keys(Q).map(k => [k, read(k)]));
    const x = assemble(mixed([...FACES]).map(f => { const w = n(4), ids = [f, ...[0, 1, 2, 3].map(k => S[f][(k + w) % 4])], of = ids.map((id, k) => real[c.colours[id]].squares[k]); return { ...real[c.colours[f]], squares: of }; }));
    if (x.error) again++; else if (new Set(x.cubes.map(held)).size < x.cubes.length) twice++; else if (x.cubes.some(y => held(y) === held(c))) { x.cubes.length > 1 ? among++ : alone++; if (x.unsures[0].length) frames++; } else if (x.unsures[0].length || x.cubes.length > 1) warned++; else silent++;
  }
  console.log(silent || twice ? 'WRONG' : 'ok   ', `${N} scrambled ones from real fields: right ${alone}, among several ${among} (with orange frames ${frames}); new photos ${again}; wrong with a warning ${warned}, wrong without a word ${silent}, one Skewb offered twice ${twice}`); if (silent || twice) bad++; }
process.exit(bad ? 1 : 0);
