// The faces of hard_faces.py through src/assemble.js: right and sure, right but not sure, noticed, WRONG in silence; and how far bent.   node build/measure/shine.mjs FACES.json [show]
import fs from 'node:fs';
import { reader } from '../../src/assemble.js';
import { FACES } from '../../src/cube.js';
import { WAY, cell } from '../../src/real.js';
import { SOLVED } from '../../test/_solved.mjs';
const { assemble } = reader(SOLVED()), all = JSON.parse(fs.readFileSync(process.argv[2])), show = process.argv[3], n = {};
const TRUTH = { U: 'RRR WWG YYG', D: 'OYG WYG WGG', L: 'WRO WRO WRR', B: 'BBB GGB OOB', R: 'WWY OOR OOG', F: 'RYY BBY BBY' };
const looks = c => [...FACES].map(f => [0, 1, 2, 3].map(w => WAY[w].map(k => c.colours[cell(f, k)]).join('')));
const same = (c, who) => { const want = who === 'solved' ? looks(SOLVED()) : [...FACES].map(f => [TRUTH[f].replace(/ /g, '')]), got = looks(c); return want.every((w, i) => got[i].includes(w[0])); };
for (const { kind, cube, i, faces } of all) {
  const t = Date.now(), r = assemble(faces), ms = Date.now() - t, right = r.cube && same(r.cube, cube), is = right ? (r.sure ? 'right' : 'right, not sure') : r.sure ? 'WRONG' : 'noticed'; n[kind] ??= {}; n[kind][is] = (n[kind][is] || 0) + 1;
  if (show && is !== 'right') console.log(kind, cube, i, is, r.error || '', 'found', faces.filter(f => f.sure).length, 'bent', r.bent?.toFixed(0), 'odd', r.odd?.join(' '), ms + ' ms');
}
for (const [k, v] of Object.entries(n)) console.log(k.padEnd(34), JSON.stringify(v));
