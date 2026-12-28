// Writes src/look.js, the app's copy of the numbers of the cube's look (guides/beginner-3x3/look.json, measured on the photos of the real cube).
//   node build/look.mjs [look.json]          write it
//   node build/look.mjs --check [look.json]  is the copy the same? (test/qa.py)
import { readFileSync, writeFileSync } from 'node:fs';
const a = process.argv.slice(2), check = a[0] === '--check'; if (check) a.shift();
const from = a[0] || new URL('../../../guides/beginner-3x3/look.json', import.meta.url), to = new URL('../src/look.js', import.meta.url);
const drop = v => (v && typeof v === 'object' && !Array.isArray(v) ? Object.fromEntries(Object.entries(v).filter(([k]) => k !== 'about').map(([k, x]) => [k, drop(x)])) : v);
const text = '// The look of the real cube. Not by hand: node build/look.mjs writes it from guides/beginner-3x3/look.json, where the numbers are explained.\nexport const LOOK = ' + JSON.stringify(drop(JSON.parse(readFileSync(from, 'utf8'))), null, 2) + ';\n';
if (!check) { writeFileSync(to, text); console.log('wrote src/look.js'); }
else if (readFileSync(to, 'utf8') === text) console.log('ok: src/look.js has the numbers of look.json');
else { console.log('WRONG: src/look.js differs from look.json: node build/look.mjs'); process.exit(1); }
