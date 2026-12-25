// The other way in the middle of a solve, as a reader does it: Advanced, and back to Step by step. The page must go on from a cube that the reader has just had, also after a reload.
//   NODE_PATH=$(npm root -g) node test/ways.cjs [live]
const { devices } = require('playwright'), { open, ready, next, kept } = require('./site.cjs');
(async () => {
  const site = await open(process.argv[2]); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
  const p = await site.page('', devices['iPhone 13']); await ready(p, 19);                       // "Step 5: nearly every case": its white cross has other turns in the two ways
  /** The cube of the screen after its turns, as "I'm lost" shows it. */
  const look = async () => { await p.click('#lostBtn'); const t = await p.evaluate(() => document.getElementById('lostCube').toDataURL()); await p.click('#lostYes'); return t; };
  for (let k = 0; !/corner places/.test(await p.textContent('#where')) && k < 200; k++) await next(p);
  const had = new Set([await look()]);
  for (const [i, to] of ['quick', 'learn', 'quick'].entries()) {
    for (let k = 0; k < 2 + i; k++) { await next(p); had.add(await look()); }
    const at = (await kept(p)).at; await p.click(`[data-way=${to}]`); await p.waitForTimeout(100);
    ok(await p.getAttribute(`[data-way=${to}]`, 'aria-pressed') === 'true', `${to}: its button is on (screen ${at + 1}, now ${(await kept(p)).at + 1})`);
    await p.click('#back'); const l = await look(); ok(had.has(l), `${to}: the screen before shows a cube that the reader had`); await next(p); had.add(await look());
  }
  const was = await look(), k = await kept(p); await p.reload(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(400);
  ok((await kept(p)).at === k.at && (await look()) === was, 'a reload shows the same cube'); ok(!p.errors.length, `no errors ${p.errors}`);
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
