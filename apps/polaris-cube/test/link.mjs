// The links from the guide into the app (src/link.js):   node test/link.mjs [list]      list: every address with the page that it opens
// FIXED: the ids that are out in the world, each with its cube. A line here is never changed or deleted: a link in a guide, a video or a message may have it. A new ready cube: a new line.
import fs from 'node:fs';
import { ready } from '../src/bank.js';
import { WORDS, asked, pageOf } from '../src/link.js';
import { script } from '../src/script.js';
const FIXED = {
  p01: '143j0qr',
  p02: 'ipf8or',
  p03: '1jeumw',
  p04: 'vttaet',
  p05: '1xa4zdf',
  p06: 'jroxbx',
  p07: '1xr0776',
  p08: '10um0pf',
  p09: 'wcpfmg',
  p10: '1645acv',
  p11: 'rcepvo', p12: '2vvp1w', p13: 's4khna',
  p14: '10zsv5m', p15: 'y09jyw', p16: '1s4azj3', p17: 'e327tv', p18: '4s4dd8', p19: 'xfbjd0', p20: '1vlpwbt', 
 
};
const bank = JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url), 'utf8')), bad = [], sum = t => { let h = 0; for (const c of t) h = h * 31 + c.charCodeAt(0) | 0; return (h >>> 0).toString(36); };
if (process.argv[2] === 'ids') { console.log(bank.map(c => `  ${c.id}: '${sum(c.cube)}',`).join('\n')); process.exit(); }
for (const [id, s] of Object.entries(FIXED)) { const c = bank.find(c => c.id === id); if (!c) bad.push(`${id} is gone`); else if (sum(c.cube) !== s) bad.push(`${id} is another cube now`); }
for (const c of bank) if (!FIXED[c.id]) bad.push(`"${c.name}" (${c.id || 'no id'}) is not in FIXED`);
if (new Set(bank.map(c => c.id)).size !== bank.length) bad.push('an id is there twice');
const open = hash => { const a = asked(hash), c = a && bank.find(c => c.id === a.ready); if (!c) return null; const steps = script(ready(c), a.way, { intro: true }), i = pageOf(steps, a.step); return i < 0 ? null : { i, steps, s: steps[i] }; };
const is = (hash, what, good) => { const r = open(hash); if (!(r && good(r))) bad.push(`${hash}: not ${what}`); };
is('#ready=p01', 'the first page', r => r.i === 0); is('#ready=p01&step=1', 'Step 1', r => r.s.stage === 'corners' && r.s.intro);
is('#ready=p01&step=1.1', 'the first corner', r => r.s.title === 'The first corner'); is('#ready=p01&step=1.3', 'the third corner', r => r.s.part === 'Turn left' && r.s.count === 2); is('#ready=p01&step=1.3&way=advanced', 'the third corner', r => r.s.count === 2);
is('#ready=p01&step=2.2', 'the second part of the stars', r => r.s.title === 'The opposite star'); is('#ready=p01&step=3.1', 'the first part of the leaves', r => r.s.title === 'The target and the source' && r.steps[r.i + 1].title === 'Which leaf?'); for (const w of Object.keys(WORDS)) is(`#ready=p01&step=${w}`, WORDS[w], r => r.s.id === WORDS[w] && r.s.stage === 'intro');
for (const no of ['#ready=nothing', '#ready=p01&step=1.9', '#ready=p01&step=4', '#cube=x']) if (open(no)) bad.push(`${no} opens a page`);
// every link of the guide opens a page
const guide = fs.readFileSync(new URL('../../../guides/polaris-cube/index.html', import.meta.url), 'utf8'); let links = 0; for (const [, h] of guide.matchAll(/apps\/polaris-cube\/(#ready=[^"]*)/g)) { links++; if (!open(h.replaceAll('&amp;', '&'))) bad.push(`the guide has ${h}: no such page`); }
if (process.argv[2] === 'list') for (const c of bank) { const steps = script(ready(c), 'beginner'); for (const step of ['', 1, 2, 3].flatMap(n => (n ? [n, ...Array.from({ length: 30 }, (_, i) => `${n}.${i + 1}`)] : ['']))) { const i = pageOf(steps, `${step}`); if (i >= 0) console.log(`#ready=${c.id}${step ? `&step=${step}` : ''}   ${c.name}: ${steps[i].title}`); } }
console.log(bad.join('\n') || `ok: ${bank.length} cubes with their ids, ${links} links in the guide`); process.exit(bad.length ? 1 : 0);
