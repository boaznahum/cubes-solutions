// Writes src/look.js from guides/big-cubes/look.json, so that the guide's pictures and the app have one look.   node build/look.mjs [check]
import { readFileSync, writeFileSync } from 'node:fs';
const at = f => new URL(f, import.meta.url), look = JSON.parse(readFileSync(at('../../../guides/big-cubes/look.json'), 'utf8'), (k, v) => (k === 'about' ? undefined : v));
const text = `// The look of the real cube. Not by hand: node build/look.mjs writes it from guides/big-cubes/look.json, where the numbers are explained. One look for the guides and the app.\nexport const LOOK = ${JSON.stringify(look, null, 2)};\n`, file = at('../src/look.js');
if (process.argv[2] === 'check') { const same = readFileSync(file, 'utf8') === text; console.log(same ? 'look.js: as in look.json' : 'look.js is old: node build/look.mjs'); process.exit(same ? 0 : 1); }
writeFileSync(file, text);
