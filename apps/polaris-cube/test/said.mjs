// Every sentence of the guiding beside its movement, to read before a release:   node test/said.mjs [NUMBER: which ready cube, 1 is the first] [he] [advanced]
// Read ALL steps, not only the new one: in 0.6 a sentence of the stars had replaced one of the corners.
import fs from 'fs';
const src = new URL('../src/', import.meta.url), args = process.argv.slice(2), { script } = await import(new URL('script.js', src)), { ready } = await import(new URL('bank.js', src)), { T, page } = await import(new URL('words.js', src));
const kept = JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url), 'utf8')), cubes = kept.cubes || kept, n = +(args.find(a => /^\d+$/.test(a)) || 1);
if (args.includes('he')) page.lang = 'he';
script(ready(cubes[n - 1]), args.includes('advanced') ? 'advanced' : 'beginner').forEach((s, i) => console.log(`${i + 1} ${T(s.title)}\n` + s.acts.map(a => `     ${T(typeof a === 'string' ? a : a.say || '')}${a.move ? `   [${a.move.kind} ${a.move.what}]` : ''}`).join('\n')));
