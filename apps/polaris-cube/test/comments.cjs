// Is each issue of the Polaris app done? From outside, as a reader on a phone.   NODE_PATH=$(npm root -g) node test/comments.cjs [live] [issues] [NUMBER ...: only these]
// One test for each issue, by its number. It says FIXED or OPEN; that an issue is open is not an error.
// issues: also compares with GitHub: an open issue of the app without a test here, or "live-check" and not done (exit 1 for each).
const { execFileSync } = require('child_process'), { open, rest, state } = require('./site.cjs'), args = process.argv.slice(2), only = args.filter(a => /^\d+$/.test(a));
const TESTS = {
  154: { says: 'the whole app', test: async ({ page }) => {
    // Its parts one after the other (PLAN.md). The flag goes only with Boaz's word, when the steps, the words and the voice are on the site.
    const p = await page(), first = await state(p); await p.click('#all'); await rest(p); await p.click('#turnBack'); await rest(p); const s = await state(p), cube = !first.open && s.open && s.moves === "URF'" && !p.errors.length;
    const parts = { 'the live cube': cube, 'Step 1': await p.locator('#guide').count() > 0, 'Step 2': await p.evaluate(async () => { const { SAY } = await import('./src/say.js'); return !!SAY.over.stars; }), 'Step 3': await p.evaluate(async () => { const { SAY } = await import('./src/say.js'); return !!SAY.end?.solved; }), 'the voice': await p.locator('#sound').count() > 0, 'photos': await p.locator('#files').count() > 0, 'no flag "Under construction"': !/Under construction/.test(await p.textContent('#name')) };
    const l = Object.keys(parts).filter(k => !parts[k]); return [!l.length, l.length ? `there: ${Object.keys(parts).filter(k => parts[k]).join(', ') || 'nothing'}; not yet: ${l.join(', ')}` : 'all its parts are there', cube];
  } },
  188: { says: 'enter the cube by hand', test: async ({ page }) => { const p = await page(undefined, { at: '' }); await p.click('#byHand'); const n = await p.locator('.face button').count(); await p.click('[data-key=colourR]'); await p.click('.face button >> nth=0'); const is = n === 13 && await p.locator('.face .has').count() === 1; return [is, `a side has ${n} fields, and a tap colours one`, !p.errors.length]; } },
};
(async () => {
  const site = await open(args.includes('live') ? 'live' : ''), done = {}; let bad = 0;
  for (const n of Object.keys(TESTS).filter(n => !only.length || only.includes(n))) {
    let r; try { r = await TESTS[n].test(site); if (r[2] === false) bad++; } catch (e) { r = [false, 'ERROR ' + e.message.split('\n')[0]]; bad++; }      // r[2]: what is on the site already works
    done[n] = r[0]; console.log(`${r[0] ? 'FIXED' : 'OPEN '} #${n} ${TESTS[n].says}: ${r[1]}`);
  }
  if (args.includes('issues')) for (const i of JSON.parse(execFileSync('gh', ['api', 'repos/boaznahum/cubes-solutions/issues?state=open&labels=polaris-app&per_page=100'], { encoding: 'utf8' }))) {
    if (!TESTS[i.number]) { bad++; console.log(`WRONG #${i.number} has no test: ${i.title}`); } else if (i.labels.some(l => l.name === 'live-check') && done[i.number] === false) { bad++; console.log(`WRONG #${i.number} is live-check and not done`); }
  }
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
