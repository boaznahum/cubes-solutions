// Five photos of one cube and one of another, out of the colours that photo_rules.py kept: does the 2x2x3 app notice it? Every set takes one photo from the set after it, of the same kind of face.
//   node tools/2x2x3/photo_mixed.mjs FILE.jsonl [ASSEMBLE.js]      ASSEMBLE.js: another version of apps/2x2x3/src/assemble.js, in that folder
// noticed: it asks for new photos. true: the true cube all the same. possible: the six faces make a good cube, nobody can notice it. NOT: another cube, and not a word.
import fs from 'node:fs'; import path from 'node:path'; import { Worker, isMainThread, parentPort, workerData } from 'node:worker_threads';
if (isMainThread) {
  const sets = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n').map(l => JSON.parse(l)).filter(s => s.faces && s.kind.filter(k => k === 'small').length === 2), N = 4, c = {}; let left = N;
  for (let n = 0; n < N; n++) new Worker(new URL(import.meta.url), { workerData: { sets, n, N, file: path.resolve(process.argv[3] || 'apps/2x2x3/src/assemble.js') } }).on('message', m => { for (const [how, id, more] of m) { c[how] = (c[how] || 0) + 1; if (how === 'NOT') console.log(id, more); } if (!--left) console.log(JSON.stringify(c)); });
} else {
  const { assemble, exactly, oneName } = await import(workerData.file), { upright } = await import('../../apps/2x2x3/src/assemble.js'), { CELLS } = await import('../../apps/2x2x3/src/cube.js'), { sets, n, N } = workerData, out = [];
  const faces = s => s.faces.map((q, i) => ({ cols: s.kind[i] === 'lies' ? 3 : 2, squares: q, glare: s.glare?.[i] })), six = t => [...'UDFRBL'].map(f => CELLS.filter(c => c[0] === f).map(c => t[c]));
  sets.forEach((s, i) => {
    if (i % N !== n) return; const num = s.id.split(' ')[0], o = sets.slice(i + 1).concat(sets).find(x => x.id.split(' ')[0] !== num && x.id.split(' ').slice(1).join() === s.id.split(' ').slice(1).join()) || sets[0], A = faces(s), B = faces(o), k = i % 6, from = B.find(f => f.squares.length === A[k].squares.length); A[k] = from;
    const r = assemble(A); if (r.error || !r.solvable) { out.push(['noticed']); return; } const names = r.cubes.map(c => oneName(c.colours)); if (names.includes(oneName(s.truth))) { out.push(['true']); return; }
    // can the cube be made of five true faces of s and one of o? then the app read each photo right
    const key = l => [l.join(''), (l.length === 6 ? [...l].reverse() : [l[3], l[2], l[1], l[0]]).join(''), ...(l.length === 4 ? [[l[2], l[0], l[3], l[1]], [l[1], l[3], l[0], l[2]]].map(x => x.join('')) : [])].sort()[0], mine = six(s.truth).map(key), its = six(o.truth).map(key), got = six(r.cubes[0].colours).map(key), rest = mine.slice(); let strange = [];
    for (const g of got) { const j = rest.indexOf(g); if (j >= 0) rest.splice(j, 1); else strange.push(g); }
    out.push([strange.length === 1 && its.includes(strange[0]) ? 'possible' : 'NOT', `${s.id} with a photo of ${o.id}`, `bend ${r.bend.toFixed(1)} cost ${r.cost.toFixed(0)} rival ${r.rival?.toFixed(1)} strange faces ${strange.length}`]);
  }); parentPort.postMessage(out);
}
