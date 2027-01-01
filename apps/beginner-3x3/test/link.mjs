// The links into the app (src/link.js, #219):   node test/link.mjs [list|ids]      list: every address with the page that it opens; ids: the lines for FIXED
// FIXED: the ids that are out in the world, each with its cube. A line here is never changed or deleted: a link in a guide, a video or a message may have it. A new ready cube: a new line.
import fs from 'node:fs';
import { ready } from '../src/bank.js'; import { asked, pageOf } from '../src/link.js'; import { STAGES } from '../src/guide.js'; import { readPage } from '../src/page.js'; import { simple } from '../src/simple.js'; import { first, made } from '../src/way.js';
const FIXED = {
  c01: '1ecxt72',
  c02: '15ckrrk',
  c03: 'mv8flk',
  c04: 'luqegk',
  c05: 'bh4wjw',
  c06: '2eifkk',
  c07: 'ib49p8',
  c08: '14mqbk2',
};
const file = f => fs.readFileSync(new URL(f, import.meta.url), 'utf8'), page = file('../../../guides/beginner-3x3/index.html'), { cases } = readPage(page), rules = { beginner: simple(cases), advanced: cases };
const bank = JSON.parse(file('../cubes.json')), bad = [], sum = t => { let h = 0; for (const c of t) h = h * 31 + c.charCodeAt(0) | 0; return (h >>> 0).toString(36); };
if (process.argv[2] === 'ids') { console.log(bank.map(c => `  ${c.id}: '${sum(c.colours)}',`).join('\n')); process.exit(); }
for (const [id, s] of Object.entries(FIXED)) { const c = bank.find(c => c.id === id); if (!c) bad.push(`${id} is gone`); else if (sum(c.colours) !== s) bad.push(`${id} is another cube now`); }
for (const c of bank) if (!FIXED[c.id]) bad.push(`"${c.name}" (${c.id || 'no id'}) is not in FIXED`);
if (new Set(bank.map(c => c.id)).size !== bank.length) bad.push('an id is there twice');
const stepsOf = (c, way) => made([first(ready(c).colours, way)], rules, 'bank');
const open = hash => { const a = asked(hash), c = a && bank.find(c => c.id === a.ready); if (!c) return null; const steps = stepsOf(c, a.way), i = pageOf(steps, a.step); return i < 0 ? null : { i, steps, s: steps[i] }; };
const is = (hash, what, good) => { const r = open(hash); if (!(r && good(r))) bad.push(`${hash}: not ${what}`); };
const LAST = { beginner: 'c07', advanced: 'c06' };      // a cube with a Step 6: in Beginner c06 is solved after Step 5 (#278)
is('#ready=c06', 'the first page', r => r.i === 0);
for (const way of ['beginner', 'advanced']) {
  const w = `&way=${way}`; for (const n of [1, 2, 3, 4, 5, 6]) is(`#ready=${n === 6 ? LAST[way] : 'c06'}&step=${n}${w}`, `where step ${n} begins`, r => r.s.intro && STAGES[r.s.stage][0] === n && STAGES[r.steps[r.i - 1].stage]?.[0] !== n);
  for (const [n, count] of [[1, 3], [2, 4], [3, 4]]) { for (let k = 1; k <= count; k++) is(`#ready=c06&step=${n}.${k}${w}`, `piece ${k} of step ${n}`, r => STAGES[r.s.stage][0] === n && !r.s.intro && r.s.round !== r.steps[r.i - 1].round && r.s.count === k - (n === 1 ? 0 : 1)); if (open(`#ready=c06&step=${n}.${count + 1}${w}`)) bad.push(`step ${n}.${count + 1} opens a page, ${way}`); }
  is(`#ready=c06&step=4a${w}`, '4a', r => r.s.stage === 'up' && r.s.intro); is(`#ready=c06&step=4b${w}`, '4b', r => r.s.stage === 'sides' && r.s.intro); is(`#ready=c06&step=4.1${w}`, 'the dot', r => r.s.title === 'A dot'); is(`#ready=c06&step=4a.1${w}`, 'the dot', r => r.s.title === 'A dot');
  is(`#ready=${LAST[way]}&step=6.2${w}`, 'the turn to the second corner', r => r.s.name === 'The next corner' && r.steps[r.i - 1].name === 'Turn the corner');
}
for (const no of ['#ready=nothing', '#ready=c06&step=1.9', '#ready=c06&step=7', '#ready=c01&step=2.1', '#cube=x']) if (open(no)) bad.push(`${no} opens a page`);
// every link of the guide opens a page
let links = 0; for (const [, h] of page.matchAll(/apps\/beginner-3x3\/(#ready=[^"]*)/g)) { links++; if (!open(h.replaceAll('&amp;', '&'))) bad.push(`the guide has ${h}: no such page`); }
if (process.argv[2] === 'list') for (const c of bank) { const steps = stepsOf(c, 'beginner'); for (const step of ['', ...['1', '2', '3', '4', '4a', '4b', '5', '6'].flatMap(n => [n, ...Array.from({ length: 12 }, (_, i) => `${n}.${i + 1}`)])]) { const i = pageOf(steps, step); if (i >= 0) console.log(`#ready=${c.id}${step ? `&step=${step}` : ''}   ${c.name}: ${steps[i].name || steps[i].title}`); } }
console.log(bad.join('\n') || `ok: ${bank.length} cubes with their ids, ${links} links in the guide`); process.exit(bad.length ? 1 : 0);
