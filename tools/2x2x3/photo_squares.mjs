// The squares behind a set that isn't read right: for the reading nearest to the true cube, every square that is taken for another colour or is far from its own: its photo, its colour as read, the glare, the true colour and how far each colour is.
//   node tools/2x2x3/photo_squares.mjs FILE.jsonl [WORD]      FILE: from photo_rules.py; WORD: only the sets with it in their name (brighter). FAR=8: also right squares that are that far away
import fs from 'node:fs'; import * as A from '../../apps/2x2x3/src/assemble.js';
const CS = 'YWBGRO', N = +process.env.FAR || 8;
for (const s of fs.readFileSync(process.argv[2], 'utf8').trim().split('\n').map(l => JSON.parse(l))) {
  if (!s.faces || !s.id.includes(process.argv[3] || '') || s.kind.filter(k => k === 'small').length !== 2) continue;
  const faces = s.faces.map((q, i) => ({ cols: s.kind[i] === 'lies' ? 3 : 2, squares: q, glare: s.glare?.[i] })), small = faces.map(A.isSmall), t = A.oneName(s.truth), r = A.assemble(faces);
  if (!r.error && r.solvable && r.cubes.some(c => A.oneName(c.colours) === t) && !process.env.ALL) continue;
  const best = A.readings(faces, 12).map(x => ({ x, y: A.truthIn(x.d, small, s.truth) })).sort((a, b) => a.x.cost + 3 * a.y.bend - b.x.cost - 3 * b.y.bend)[0], { x, y } = best;
  console.log(`\n${s.id} (${s.light}): ${r.error || 'WRONG'}, rival ${r.rival}, light ${x.cost.toFixed(0)}, bend ${y.bend.toFixed(1)}`);
  let q = 0; faces.forEach((f, p) => { const l = A.upright(f).map(i => { const k = q++, c = y.read[k], d = x.d[k], low = Math.min(...d); return { i, k, c, d, off: d[c] > low, far: d[c] }; });
    if (l.some(v => v.off || v.far > N)) console.log(`  photo ${p + 1}, its light ${x.own[p].map(v => v.toFixed(2)).join(' ')}`);
    for (const v of l) if (v.off || v.far > N) console.log(`    square ${v.i}: ${f.squares[v.i].join(',')} glare ${(f.glare?.[v.i] || 0).toFixed(2)} white ${x.white[v.k].toFixed(2)} true ${CS[v.c]}${v.off ? ' READ ' + CS[v.d.indexOf(Math.min(...v.d))] : ''} | ${v.d.map((e, j) => (e < 90 ? CS[j] + e.toFixed(1) : '')).join(' ')}`); });
}
