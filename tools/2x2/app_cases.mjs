// Do the guide's links into the app open the case that they name (#219)?   node tools/2x2/app_cases.mjs
// A change of the app's moves changes the ready cubes after it, so a link can open another case and still work. Which cube has which case: app_examples.mjs.
// The same on the live site, in a browser: tools/beginner-3x3/app_links.cjs.
import fs from 'node:fs';
import { ready } from '../../apps/2x2/src/bank.js'; import { STAGES } from '../../apps/2x2/src/guide.js'; import { pageOf } from '../../apps/2x2/src/link.js'; import { asked } from '../../apps/shared/link.js'; import { readPage } from '../../apps/2x2/src/page.js'; import { first, made } from '../../apps/2x2/src/way.js';
const file = f => fs.readFileSync(new URL('../../' + f, import.meta.url), 'utf8'), html = file('guides/2x2/index.html'), { cases } = readPage(html), bank = JSON.parse(file('apps/2x2/cubes.json'));
const ROUND = "U R U' L' U R' U' L", TWIST = "R' D' R D R' D' R D", PARITY = `${ROUND} U2 ${ROUND} U'`, SWAP = "R' F R' B2 R F' R' B2 R2 U'";
// the words of the link -> what its part is: all its turns, or how they begin (a turn of D before it only brings the corner); next: what the part after it is
const WANT = { 'The first corner': /^$/, 'White in front': /^(D2?'? )?D' R' D R$/, 'White on the right': /^(D2?'? )?D F D' F'$/, 'White facing down': /^(D2?'? )?R' D2 R D D F D' F'$|^(D2?'? )?R' D2 R D D' R' D R$/, 'On top, but wrong': /^R' D' R /,
  'One corner in its place': /^U2?'?$/, Once: ROUND, Twice: `${ROUND} ${ROUND}`, 'Parity, then all three': PARITY, 'Parity, then none': PARITY, 'The next corner': /^U'/, 'Yellow on the right': TWIST, 'Yellow in front': `${TWIST} ${TWIST}`, 'The swap': SWAP, 'Two across': SWAP };
const NEXT = { 'Parity, then all three': '', 'Parity, then none': new RegExp('^' + ROUND), 'Two across': /^[U']+( [U']+)*$/ };
const fits = (turns, want) => (want instanceof RegExp ? want.test(turns) : turns === want || want !== '' && turns.startsWith(want + ' U') && !turns.startsWith(`${want} ${want}`)), bad = []; let n = 0;
for (const [, hash, words] of html.matchAll(/apps\/2x2\/(#ready=[^"]*)">▶ ([^<]*), in the app</g)) {
  const link = asked(hash.replaceAll('&amp;', '&')), want = WANT[words]; n++;
  if (want === undefined) { bad.push(`no case is written here for the link "${words}"`); continue; }
  const steps = made([first(ready(bank.find(c => c.id === link.ready)).colours, link.way)], cases, 'bank'), [stage, k] = link.step.split('.');
  const part = j => { const at = pageOf(steps, `${stage}.${j}`); if (at < 0) return ''; const after = pageOf(steps, `${stage}.${j + 1}`), other = steps.findIndex((s, i) => i > at && STAGES[s.stage]?.[0] !== +stage);
    return steps.slice(at, after > at ? after : other < 0 ? undefined : other).flatMap(s => s.turn).filter(m => !'xyz'.includes(m[0])).join(' '); };
  if (pageOf(steps, link.step) < 0 || !fits(part(+k), want)) bad.push(`${hash} "${words}" shows: ${part(+k) || 'nothing'}`);
  else if (words in NEXT && !fits(part(+k + 1), NEXT[words])) bad.push(`${hash} "${words}": after it comes ${part(+k + 1) || 'nothing'}`);
}
console.log(bad.join('\n') || `ok: ${n} links open the case that they name`); process.exit(bad.length || !n ? 1 : 0);
