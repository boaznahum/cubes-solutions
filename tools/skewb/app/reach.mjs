// How far the Skewb, its floating faces, its turns and its arrows reach on the picture of the app (left, right, bottom, top, in units of render.js): for the room in apps/skewb/src/view.js.
//   node tools/skewb/app/reach.mjs
const { onPicture, FLOAT } = await import('../../../apps/skewb/src/render.js'); const { spec, spun, inTurn, CORNERS, AXIS } = await import('../../../apps/skewb/src/cube.js');
const { drawn } = await import('../../../apps/skewb/src/arrows.js');
const box = l => { const x = l.map(p => p[0]), y = l.map(p => p[1]); return [Math.min(...x), Math.max(...x), Math.min(...y), Math.max(...y)].map(v => v.toFixed(2)).join(' '); };
const V = [-1, 1].flatMap(x => [-1, 1].flatMap(y => [-1, 1].map(z => [x, y, z])));
console.log('still', box(V.map(p => onPicture(p))));
for (const f of 'LBD') { const a = AXIS[f].findIndex(v => v); console.log(f, box(V.map(p => onPicture(p, f)))); }
for (const m of ['R', "R'", 'L', "L'", 'y', "y'", 'y2', 'side']) { const t = spec(m), l = []; for (let f = 0; f <= 1; f += .05) for (const p of V) if (!t.half || p.reduce((s, v, i) => s + v * t.axis[i], 0) > 0) l.push(onPicture(spun(t, p, f))); console.log(m, box(l)); }
for (const [k, ...a] of [['turn', 'R'], ['turn', "R'"], ['turn', 'L'], ['turn', "L'"], ['hands', 'y'], ['hands', "y'"], ['hands', 'y2'], ['hands', 'side'], ['centre', 'B', 'U'], ['centre', 'U', 'F']]) console.log(k, ...a, drawn([[k, ...a]]).map(x => box(x.pts.map(p => p.length === 2 ? p : onPicture(p))) + (x.axis ? ' axis ' + JSON.stringify(x.axis).slice(0, 200) : '')).join(' | '));
