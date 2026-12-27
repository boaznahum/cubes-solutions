// Has every sentence that is really said, in both languages, its recorded clip? (#17: without one the voice is silent there, with only the subtitle.)
//   python3 build/bank.py later SEED N 0 | node test/voice_all.mjs [broken]      the ready cubes of cubes.json are always looked at too
// The lists come from the sentences as they are written; this plays whole cubes in both ways to solve and collects what the page says. Also: no clip without a file, no two sentences with the same sound, no empty file.
// broken: is it strict? One sentence that is said loses its clip: it must be found.
import fs from 'node:fs';
import { createHash } from 'node:crypto';
import { readLater, readPage } from '../src/page.js';
import { SAY, script } from '../src/guide.js';
import { ready } from '../src/bank.js';
import { hebrew, missing } from '../src/words.js';
const here = new URL('..', import.meta.url), read = f => fs.readFileSync(new URL('../../guides/bandaged-5x5/' + f, here), 'utf8'), { cases } = readPage(read('index.html')), later = readLater(read('index.html'), JSON.parse(read('algs.json')), read('../beginner-3x3/index.html'));
const cubes = [...JSON.parse(fs.readFileSync(new URL('cubes.json', here), 'utf8')), ...fs.readFileSync(0, 'utf8').trim().split('\n').filter(Boolean).map(l => JSON.parse(l))], said = new Set(), names = c => ready(c);
for (const c of cubes) for (const way of ['learn', 'quick']) for (const s of script(names(c), cases, way, 'bank', later)) {
  for (const a of s.acts) if (typeof a === 'string') said.add(a); else if (a.say) said.add(a.say);
  for (const t of s.tries || []) { said.add(SAY.look(t.number)); t.say.forEach(x => said.add(x)); }
}
let bad = 0; const wrong = t => { bad++; console.log('WRONG: ' + t); };
for (const [name, dir, to] of [['English', 'voice/', t => t], ['Hebrew', 'voice/he/', hebrew]]) {
  const index = JSON.parse(fs.readFileSync(new URL(dir + 'index.json', here), 'utf8')), all = [...new Set([...said].map(to))], same = new Map();
  if (process.argv[2] === 'broken') delete index[all[7]];
  for (const t of all) if (!Object.hasOwn(index, t)) wrong(`${name}: no clip: ${t}`);
  for (const [t, f] of Object.entries(index)) { const at = new URL(dir + f, here); if (!fs.existsSync(at) || fs.statSync(at).size < 2000) { wrong(`${name}: no file, or an empty one: ${f} ${t}`); continue; }
    const sum = createHash('sha256').update(fs.readFileSync(at)).digest('hex'); if (same.has(sum) && same.get(sum) !== t) wrong(`${name}: the same sound for "${t}" and "${same.get(sum)}"`); same.set(sum, t); }
  console.log(`${name}: ${all.length} different sentences said on ${cubes.length} cubes, ${Object.keys(index).length} clips`);
}
for (const t of missing) wrong('no Hebrew: ' + t);
if (process.argv[2] === 'broken') { console.log(bad >= 2 ? 'ok: a sentence without its clip is found' : 'WRONG: not found'); process.exit(bad >= 2 ? 0 : 1); }
console.log(bad ? `${bad} wrong` : 'ok: every sentence has its clip'); process.exit(bad ? 1 : 0);
