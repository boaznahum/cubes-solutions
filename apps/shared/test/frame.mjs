// Shared code knows no app (#140): a file of apps/shared imports only files beside it, each one that an app asks for is there, and the app keeps no file of its own under the same name with the same code.
//   node apps/shared/test/frame.mjs APP
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const shared = path.join(path.dirname(fileURLToPath(import.meta.url)), '..'), src = path.join(shared, '..', process.argv[2], 'src'), js = d => fs.readdirSync(d).filter(f => f.endsWith('.js')), bad = [];
const imports = f => [...fs.readFileSync(f, 'utf8').matchAll(/(?:\bfrom|\bimport) *\(? *['"]([^'"]+)['"]/g)].map(m => m[1]);
for (const f of js(shared)) for (const i of imports(path.join(shared, f))) if (!/^\.\/\w+\.js$/.test(i) || !fs.existsSync(path.join(shared, i))) bad.push(`shared/${f} imports ${i}`);
const used = new Set(); for (const f of js(src)) for (const i of imports(path.join(src, f))) if (i.includes('shared/')) { used.add(path.basename(i)); if (!/^\.\.\/\.\.\/shared\/\w+\.js$/.test(i) || !fs.existsSync(path.join(src, i))) bad.push(`${f} imports ${i}`); }
const lines = f => new Set(fs.readFileSync(f, 'utf8').split('\n').map(l => l.trim()).filter(l => l.length > 60));
for (const f of js(shared)) for (const g of js(src)) { const a = lines(path.join(shared, f)), twice = [...lines(path.join(src, g))].filter(l => a.has(l)); if (twice.length > 2) bad.push(`${g} still has ${twice.length} lines of shared/${f}: ${twice[0].slice(0, 80)}`); }
console.log(bad.length ? bad.map(b => 'WRONG: ' + b).join('\n') : `ok: ${process.argv[2]} uses ${used.size} of the ${js(shared).length} shared files${used.size ? `: ${[...used].join(', ')}` : ''}`); process.exit(bad.length ? 1 : 0);
