// "Go on with your last cube": is it there after "New cube", and after the page was opened again? Also where the page may keep nothing (a Claude page in some apps).
//   NODE_PATH=$(npm root -g) node test/last.cjs [OUTDIR]
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = path.join(__dirname, '../../..'), out = process.argv[2];
const TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json' };
const server = http.createServer((q, r) => { let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream' }); r.end(fs.readFileSync(f)); });
server.listen(0, async () => {
  const b = await chromium.launch(), url = `http://localhost:${server.address().port}/apps/beginner-3x3/`; let bad = 0;
  for (const storage of [true, false]) {
    const p = await (await b.newContext(devices['iPhone 13'])).newPage(), ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${storage ? 'storage' : 'no storage'}: ${what}`); if (!is) bad++; };
    if (!storage) await p.addInitScript(() => Object.defineProperty(window, 'localStorage', { get() { throw new DOMException('denied', 'SecurityError'); } }));
    await p.goto(url); ok(!(await p.locator('#resume').isVisible()), 'the first time: no last cube');
    await p.click('#choose'); await p.waitForSelector('#list button'); await p.locator('#list button').nth(6).click(); await p.waitForSelector('#guide:not([hidden])');
    for (let k = 0; k < 6; k++) { while (await p.locator('#next').isDisabled()) { await p.evaluate(() => { const b = document.getElementById('pause'); if (b.textContent === 'Pause') b.click(); }); await p.waitForTimeout(20); } await p.click('#next'); await p.waitForTimeout(30); }
    const where = await p.textContent('#title');
    await p.click('#restart'); await p.waitForTimeout(100); if (out) await p.screenshot({ path: path.join(out, `last-${storage}.png`) });
    const r = p.locator('#resume'), there = await r.isVisible(); ok(there, 'after "New cube": the button for the last cube');
    if (there) { const y = await r.boundingBox(); ok(y.y + y.height < 664, `it is on the first screen (${Math.round(y.y)})`); await r.click(); await p.waitForSelector('#guide:not([hidden])'); ok(await p.textContent('#title') === where, 'it goes on where it was'); }
    // a cube from photos stays when a ready cube was opened after it
    if (storage) {
      await p.evaluate(() => { const t = JSON.stringify({ ...JSON.parse(localStorage.getItem('beginner-3x3')), from: 'photos' }); localStorage.setItem('beginner-3x3', t); localStorage.setItem('beginner-3x3-photos', t); }); await p.reload(); await p.waitForTimeout(300);
      ok(!(await p.locator('#own').isVisible()), 'the last cube is the one from photos: one button');
      await p.click('#choose'); await p.waitForSelector('#list button'); await p.locator('#list button').nth(0).click(); await p.waitForSelector('#guide:not([hidden])'); await p.click('#restart'); await p.waitForTimeout(100); if (out) await p.screenshot({ path: path.join(out, 'last-own.png') });
      ok(await p.locator('#own').isVisible(), 'then a ready cube: the cube from the photos is still offered'); await p.click('#own'); await p.waitForSelector('#guide:not([hidden])'); ok(await p.textContent('#title') === where, 'and it goes on where it was');
    }
    if (storage) { await p.reload(); await p.waitForTimeout(300); ok(await r.isVisible(), 'opened again: the button is there'); }
  }
  // the private Claude page: its browser keeps nothing between two versions, its store does. A new page each time, as after a new version
  const db = {}, visit = async () => {
    const p = await (await b.newContext(devices['iPhone 13'])).newPage(); await p.exposeFunction('dbGet', k => db[k] || null); await p.exposeFunction('dbSet', (k, v) => { db[k] = v; });
    await p.addInitScript(() => { Object.defineProperty(window, 'localStorage', { get() { throw new DOMException('denied', 'SecurityError'); } }); window.claude = { use: async () => ({ doc: k => ({ get: async () => { const v = await window.dbGet(k); return { exists: !!v, data: () => v }; }, set: v => window.dbSet(k, v) }) }) }; });
    await p.goto(url); await p.waitForTimeout(400); return p;
  }, ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: Claude page: ${what}`); if (!is) bad++; };
  let p = await visit(); ok(!(await p.locator('#resume').isVisible()), 'the first time: no last cube');
  await p.click('#choose'); await p.waitForSelector('#list button'); await p.locator('#list button').nth(6).click(); await p.waitForSelector('#guide:not([hidden])');
  for (let k = 0; k < 6; k++) { while (await p.locator('#next').isDisabled()) { await p.evaluate(() => { const b = document.getElementById('pause'); if (b.textContent === 'Pause') b.click(); }); await p.waitForTimeout(20); } await p.click('#next'); await p.waitForTimeout(30); }
  const title = await p.textContent('#title'), look = await p.textContent('#where'); await p.waitForTimeout(2300);
  p = await visit(); ok(await p.locator('#resume').isVisible(), 'after a new version: the last cube is there'); await p.click('#resume'); await p.waitForSelector('#guide:not([hidden])'); ok(await p.textContent('#title') === title && await p.textContent('#where') === look, `it goes on where it was: ${look}`);
  await b.close(); server.close(); process.exit(bad ? 1 : 0);
});
