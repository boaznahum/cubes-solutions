// All moves of a row on one page, after the words and the arrows (#259), and an arrow before every row (#265): test/substeps.mjs and test/arrows.mjs, side by side.   node test/script.mjs
import { spawn } from 'node:child_process';
const run = f => new Promise(done => { let text = ''; const p = spawn(process.execPath, [new URL(f, import.meta.url).pathname]); for (const o of [p.stdout, p.stderr]) o.on('data', d => { text += d; }); p.on('close', code => done([f, code, text.trim()])); });
let bad = 0; for (const [f, code, text] of await Promise.all(['substeps.mjs', 'arrows.mjs'].map(run))) { console.log(`${code ? 'WRONG' : 'ok'}: ${f}\n${text.split('\n').slice(-6).join('\n')}`); if (code) bad = 1; }
process.exit(bad);
