// A link into the app (#219) while the guiding is open already: does the step change?   NODE_PATH=$(npm root -g) node test/link_open.cjs [live]
// Found on 2027-01-01: a popstate listener (the page "Moves", #257) wrote the address again before hashchange read it, and the link did nothing.
const { open } = require('./site.cjs');
(async () => {
  const site = await open(process.argv[2]), p = await site.page('#ready=c06'); let bad = 0; await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(1000);
  for (const [step, n] of [['2.1', 2], ['4a', 4], ['1', 1]]) {
    await p.evaluate(h => { location.hash = h; }, `ready=c06&step=${step}`); await p.waitForTimeout(1500); const where = await p.textContent('#where'), ok = where.startsWith(`Step ${n} `); if (!ok) bad++;
    console.log(`${ok ? 'ok' : 'WRONG'}: a link to step ${step} opens "${where}"`);
  }
  if (p.errors.length) { bad++; console.log('WRONG: errors', p.errors); } await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e.message); process.exit(1); });
