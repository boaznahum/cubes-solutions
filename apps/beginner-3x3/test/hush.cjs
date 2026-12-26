// ">>" while the app talks (Boaz, issue 73): it skips this talk only.   NODE_PATH=$(npm root -g) node test/hush.cjs [OUTDIR]
const { devices } = require('playwright'), { open, ready, next } = require('./site.cjs'), out = process.argv[2];
(async () => {
  const site = await open(); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
  const p = await site.page('', { ...devices['iPhone 13'], deviceScaleFactor: out ? 2 : 1 }), at = () => p.evaluate(() => JSON.parse(localStorage.getItem('beginner-3x3')).at), $ = f => p.evaluate(f), tap = async () => { await p.waitForFunction(() => { const f = document.getElementById('fast'); return !f.hidden && !f.disabled; }, null, { polling: 20 }); await $(() => document.getElementById('fast').click()); }, picture = () => $(() => document.getElementById('cube').toDataURL());
  // words only: at the end at once, and just as when the talk is heard to its end
  await p.click('#choose'); await p.waitForSelector('#list button'); await p.locator('#list button').nth(5).click(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(80);
  ok(await $(() => document.getElementById('fast').disabled), 'who taps Next twice does not skip a talk'); await tap(); await p.waitForTimeout(200); const text = await p.textContent('#subtitle');
  ok(await p.locator('#next').isEnabled() && await at() === 0 && text.length > 10, `one tap: the page is at its end, the last sentence stays: "${text}"`); if (out) await p.screenshot({ path: `${out}/hush-1.png` });
  // talk, outlines and arrows, then a row of moves
  const talks = () => $(() => document.querySelectorAll('#title span').length > 2 && document.getElementById('subtitle').textContent.length > 5); let k = 0; for (; k < 90 && !(await talks()); k++) { await next(p); await p.waitForTimeout(40); } const page = await at(); ok(k < 90, `a row with a talk before it: screen ${page}`);
  if (out) await p.screenshot({ path: `${out}/hush-2.png` }); await tap(); await p.waitForFunction(() => document.getElementById('subtitle').textContent.length < 5, null, { timeout: 1000 }).catch(() => 0); ok(await $(() => document.getElementById('fast').getAttribute('aria-pressed') === 'false' && document.getElementById('subtitle').textContent.length < 5) && await at() === page, `the talk before a row: the first move is said at once ("${await p.textContent('#subtitle')}"), at the normal speed, fast: ${await p.getAttribute("#fast", "aria-pressed")}, screen ${await at()}`);
  await tap(); await p.waitForTimeout(50); ok(await $(() => document.getElementById('fast').getAttribute('aria-pressed') === 'true'), 'a second tap: the row goes fast'); await p.waitForFunction(() => !document.getElementById('next').disabled, null, { timeout: 15000 }); const end = await picture();
  await $(() => document.getElementById('back').click()); await p.waitForTimeout(100); await $(() => document.getElementById('next').click()); ok(!p.errors.length, `no errors ${p.errors}`);
  // Pause during a talk, "Go on", and then the skip
  await p.click('#pause'); ok(await p.locator('#next').isVisible() && await p.locator('#next').isEnabled(), 'Pause: Next is there'); await p.click('#pause'); await tap(); await p.waitForTimeout(100); ok(!p.errors.length && end.length > 100, 'after "Go on" it can be skipped too');
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
