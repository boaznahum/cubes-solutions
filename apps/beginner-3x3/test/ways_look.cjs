// Pictures: a tap on the other way in the middle of a row of moves, before, right after, and when the new way begins.   NODE_PATH=$(npm root -g) node test/ways_look.cjs OUTDIR [he]
const { devices } = require('playwright'), { open, ready, next } = require('./site.cjs'), [out, he] = process.argv.slice(2);
(async () => {
  const s = await open(), p = await s.page('', { ...devices['iPhone 13'], viewport: he ? { width: 320, height: 568 } : { width: 390, height: 664 } }); if (he) await p.click('#lang');
  await ready(p, 5); for (let k = 0; k < 60 && !(await p.evaluate(() => document.querySelectorAll('#title span').length > 2)); k++) { await next(p); await p.waitForTimeout(60); }
  const shot = n => p.screenshot({ path: `${out}/ways-${he || 'en'}-${n}.png` }); await p.waitForFunction(() => (JSON.parse(localStorage.getItem('beginner-3x3')) || {}).at, null); await next(p); await p.waitForTimeout(300); await shot(1); await p.click('[data-way=advanced]'); await p.waitForTimeout(200); await shot(2);
  const line = await p.textContent('#part'); for (let k = 0; k < 9 && (await p.textContent('#part')) === line; k++) { await next(p); await p.waitForTimeout(150); } await shot(3); console.log(line, '|', p.errors); await s.close(); process.exit(0);
})();
