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
  // in a case that has been turned already: the screen and its cube stay, a short line says when the other way begins, and it does (#56)
  for (const [look1, he] of [[devices['iPhone 13'], false], [{ ...devices['iPhone SE'], viewport: { width: 320, height: 568 } }, true]]) {
    const q = await site.page('', look1); if (he) { await q.click('.crumb .lang'); await q.waitForTimeout(300); } await ready(q, 19); let r = 0; const says = /: (after this case|אחרי המקרה הזה)$/;
    for (let k = 0; k < 60 && !says.test(await q.textContent('#where')); k++) { await next(q); r = (await kept(q)).at; await q.click('[data-way=quick]'); if (!says.test(await q.textContent('#where'))) { await q.click('[data-way=learn]'); if ((await kept(q)).at < r) await next(q); } }
    const w = await q.evaluate(() => { const e = document.getElementById('where'); return { text: e.textContent, fits: e.scrollWidth <= e.clientWidth && e.clientHeight < 40, on: document.querySelector('[data-way=quick]').getAttribute('aria-pressed') }; }), at = (await kept(q)).at;
    ok(says.test(w.text) && w.fits && w.on === 'true' && at === r, `"${w.text}", the screen stays (${r + 1}, ${at + 1})`);
    await q.click('[data-way=learn]'); ok((await kept(q)).way === 'learn' && !says.test(await q.textContent('#where')), 'and back again: as before'); ok(!q.errors.filter(e => !/voice\/he/.test(e)).length, 'no errors'); await q.context().close();
  }
  const was = await look(), k = await kept(p); await p.reload(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(400);
  ok((await kept(p)).at === k.at && (await look()) === was, 'a reload shows the same cube'); ok(!p.errors.length, `no errors ${p.errors}`);
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
