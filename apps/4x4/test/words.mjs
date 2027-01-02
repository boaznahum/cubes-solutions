// The sentences: each in English and Hebrew, each used, and every answer of the engine gets one.   node test/words.mjs [all]     all: print them
import fs from 'node:fs';
import { ready } from '../src/bank.js';
import { next, STEPS } from '../src/engine.js';
import { mixed, after, KINDS } from '../src/scramble.js';
import { rulesOf, WAYS } from '../src/simple.js';
import { eyes } from '../src/solve.js';
import { TEXT, tell } from '../src/words.js';
import { pages } from './pages.mjs';
const all = pages(), bad = [], seen = new Map(), list = JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url), 'utf8'));
const PAGE = fs.readFileSync(new URL('../src/guide.js', import.meta.url), 'utf8'), LATER = Object.keys(TEXT).filter(id => PAGE.includes(`'${id}'`) || id.startsWith('hold'));      // titles, goals and turns of the whole cube: said by guide.js itself (test/guide.mjs)
for (const [id, t] of Object.entries(TEXT)) {
  if (t.length !== 2 || !/[a-z]/i.test(t[0]) || !/[א-ת]/.test(t[1]) || /[א-ת]/.test(t[0])) bad.push(`${id}: not one English and one Hebrew text`);
  if (/—|parity|\bmodel\b|Boaz/i.test(t[0])) bad.push(`${id}: a word that doesn't belong on a page: ${t[0]}`);
  const holes = s => [...new Set((s.match(/\{\w+\}/g) || []).map(x => x.toLowerCase().replace('colours', 'colour')))].sort().join(); if (holes(t[0]) !== holes(t[1])) bad.push(`${id}: other parts to fill in`);
}
for (const c of list) if (!TEXT[c.id] || TEXT[c.id][0] !== c.name) bad.push(`${c.id}: the name in cubes.json is another one`);
for (const k of Object.keys(KINDS)) if (!TEXT[k]) bad.push(`the scramble "${k}" has no name`);
let seed = 5; const random = () => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) / 32768; };
const cubes = [...list.map(ready), ...Array.from({ length: 60 }, () => after(mixed(40, random)))];
for (const way of WAYS) for (const start of cubes) {
  const cube = start.copy(), rules = rulesOf(all, way); let n = 0, mine = null;
  while (n < STEPS.length) {
    const step = STEPS[n], hit = next(step, rules, eyes(cube), mine), said = tell(step, hit), ours = ['centres', 'pairs'].includes(step) || hit.do === 'again' || hit.flipped || hit.rule && hit.rule.case === 'corner-swap';
    if (ours && !said.length) { bad.push(`${step}: nothing is said about ${hit.do}`); break; }
    for (const s of said) seen.set(s.en, s.he);
    if (hit.do === 'done' || hit.do === 'again') { n = hit.do === 'done' ? n + 1 : STEPS.indexOf(hit.step); mine = null; continue; }
    mine = hit.piece || null; cube.turn([...(hit.before || []), ...hit.moves, ...(hit.after || [])].join(' '));
  }
}
const like = t => new RegExp('^' + t.replace(/[.*+?^$()|[\]\\]/g, '\\$&').replace(/\{\w+\}/g, '.+') + '$');
for (const [id, t] of Object.entries(TEXT)) if (!LATER.includes(id) && !/^d\d\d$/.test(id) && !(id in KINDS) && ![...seen.keys()].some(s => like(t[0]).test(s))) bad.push(`${id} is never said: ${t[0]}`);
if (process.argv[2] === 'all') for (const [en, he] of [...seen].sort()) console.log(en + '\n    ' + he);
console.log(bad.length ? [...new Set(bad)].join('\n') : `${Object.keys(TEXT).length} texts in two languages; ${seen.size} different sentences on ${cubes.length} cubes in both ways`);
process.exit(bad.length ? 1 : 0);
