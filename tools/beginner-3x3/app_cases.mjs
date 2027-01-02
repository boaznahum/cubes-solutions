// Do the guide's links into the app (steps 4 to 6) open the case that they name?   node tools/beginner-3x3/app_cases.mjs
// A change of the app's moves changes the ready cubes after it, so a link can open another case and still work (#278). Which cube has which case: app_examples.mjs.
import fs from 'node:fs';
import { ready } from '../../apps/beginner-3x3/src/bank.js'; import { asked, pageOf } from '../../apps/beginner-3x3/src/link.js'; import { readPage } from '../../apps/beginner-3x3/src/page.js'; import { simple } from '../../apps/beginner-3x3/src/simple.js'; import { first, made } from '../../apps/beginner-3x3/src/way.js';
const file = f => fs.readFileSync(new URL('../../' + f, import.meta.url), 'utf8'), html = file('guides/beginner-3x3/index.html'), { cases } = readPage(html), bank = JSON.parse(file('apps/beginner-3x3/cubes.json'));
// the words of the link -> what its part must show; n: how many quarter rows of step 5
const WANT = { 'A dot, in the app': { case: 'cross-up', top: '' }, 'A line, in the app': { case: 'cross-up', top: 'UL UR' }, 'An L, in the app': { case: 'cross-up', top: 'UB UL' },
  'The swap in the app': { case: 'swap' }, "The back's edge on the left, in the app": { case: 'sides', at: 'UL' }, "The back's edge in front, in the app": { case: 'sides', at: 'UF' },
  'Once, in the app': { case: 'places', moves: 8 }, 'Twice, in the app': { case: 'places', moves: 16 }, 'No corner in its place, in the app': { case: 'places-none' },
  'Yellow on the right, in the app': { case: 'twist', shows: 'yellow R' }, 'Yellow in front, in the app': { case: 'twist', shows: 'yellow F' }, 'The next corner, in the app': { case: 'twist' } };
const bad = []; let n = 0;
for (const [, hash, words] of html.matchAll(/beginner-3x3\/(#ready=[^"]*step=[456][^"]*)">▶ ([^<]*)</g)) {
  const link = asked(hash.replaceAll('&amp;', '&')), want = WANT[words]; n++;
  if (!want) { bad.push(`no case is written here for the link "${words}"`); continue; }
  const steps = made([first(ready(bank.find(c => c.id === link.ready)).colours, link.way)], { beginner: simple(cases), advanced: cases }, 'bank'), at = pageOf(steps, link.step);
  const [stage, k] = link.step.split('.'), next = pageOf(steps, `${stage}.${+k + 1}`), other = steps.findIndex((s, j) => j > at && s.stage !== steps[at]?.stage), part = at < 0 ? [] : steps.slice(at, next > at ? next : other < 0 ? undefined : other);
  const rule = part.find(s => s.rule)?.rule, turns = part.flatMap(s => s.turn || []).filter(m => !'xyz'.includes(m[0])).length;
  if (!rule || Object.entries(want).some(([key, v]) => (key === 'moves' ? turns : rule[key]) !== v)) bad.push(`${hash} "${words}" shows ${rule ? [rule.case, rule.at, rule.shows, rule.top, `${turns} turns`].filter(Boolean).join(' ') : 'nothing'}`);
}
console.log(bad.join('\n') || `ok: ${n} links of steps 4 to 6 open the case that they name`); process.exit(bad.length || !n ? 1 : 0);
