// A phone may take the WebGL picture away while the page is in the background (Boaz, issue 100). Is the cube still drawn: at rest, in the middle of a turn, in the list of ready cubes,
// when the phone gives no new picture until the page is back, and when it empties the flat canvases as well, also the one where the hidden faces are kept? The drawn cube must be the same, point for point, as on a page where nothing was taken.
//   NODE_PATH=$(npm root -g) node test/picture_lost.cjs [ADDRESS]
const { chromium } = require('playwright'), { open } = require('./site.cjs');
const spy = () => { const get = HTMLCanvasElement.prototype.getContext, all = new Set(), flat = new Set(); window.no = false;
  HTMLCanvasElement.prototype.getContext = function (kind, ...a) { if (/webgl/.test(kind) && window.no) return null; const g = get.call(this, kind, ...a); if (g && /webgl/.test(kind)) all.add(g); if (g && kind === '2d') flat.add(g); return g; };
  window.empty = () => { let n = 0; for (const g of flat) if (g.canvas.width) { g.save(); g.resetTransform(); g.clearRect(0, 0, g.canvas.width, g.canvas.height); g.restore(); n++; } return n; };      // a phone may empty the flat canvases too, also those that are on no page
  window.take = () => { let n = 0; for (const g of all) if (!g.isContextLost()) { g.getExtension('WEBGL_lose_context').loseContext(); n++; } return n; };
  localStorage.setItem('beginner-3x3-sound', '{"time":1,"on":false}'); localStorage.setItem('beginner-3x3-pace', '{"time":1,"pace":"fast"}'); };
const points = sel => { let n = 0, sum = 0; for (const c of document.querySelectorAll(sel)) { const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; for (let i = 0; i < d.length; i += 4) if (d[i + 3] > 200 && Math.max(d[i], d[i + 1], d[i + 2]) - Math.min(d[i], d[i + 1], d[i + 2]) > 60) n++; for (let i = 0; i < d.length; i++) sum = (sum * 31 + d[i]) % 4294967291; } return { n, sum }; };

(async () => {
  const { url, close } = await open(process.argv[2]), b = await chromium.launch(); let wrong = 0;
  const ok = (yes, what) => { if (!yes) wrong++; console.log(`${yes ? 'ok' : 'WRONG'}: ${what}`); };
  const page = async () => { const p = await (await b.newContext({ viewport: { width: 390, height: 664 } })).newPage(); await p.addInitScript(spy); p.on('pageerror', e => ok(false, 'an error: ' + e.message)); await p.goto(url); await p.click('#choose'); await p.waitForSelector('#list canvas'); return p; };
  const start = async p => { await p.locator('#list button').nth(6).click(); await p.waitForSelector('#guide:not([hidden])'); return p; };
  const over = p => p.waitForFunction(() => document.getElementById('pause').getAttribute('aria-label') === 'Repeat', null, { timeout: 40000 }), cube = p => p.evaluate(points, '#cube');
  /** The same way through the app each time: to the page with the first turns, and its end */
  const way = async (p, during = async () => {}, before = async () => {}) => { await start(p); await over(p); await before(p); for (let k = 0; k < 3; k++) { await p.click('#next'); if (k === 2) await during(p); await over(p); } return cube(p); };
  const good = await way(await page()); ok(good.n > 5000, `nothing taken: ${good.n} coloured points`);
  const same = (x, what) => ok(x.sum === good.sum, `${what}: ${x.n} coloured points, ${x.sum === good.sum ? 'the same picture' : 'ANOTHER picture'}`);
  await Promise.all([
    (async () => { const p = await page(); same(await way(p, undefined, async () => { const was = await cube(p); ok(await p.evaluate(() => take()) === 1, 'one picture taken at rest'); await p.waitForTimeout(300); ok((await cube(p)).sum === was.sum, 'the resting cube stays as it was'); }), 'taken at rest, then on'); })(),
    (async () => { const p = await page(); let n = 0; same(await way(p, async () => { for (let k = 0; k < 6; k++) { n += await p.evaluate(() => take()); await p.waitForTimeout(500); } }), 'taken again and again while it moves'); ok(n > 2, `taken ${n} times`); })(),
    (async () => { const p = await page(); same(await way(p, async () => { await p.waitForTimeout(700); const was = await p.evaluate(() => { window.no = true; take(); return 1; }); await p.waitForTimeout(400); ok(was && (await cube(p)).n > 5000, 'no new picture to be had: the last one stays'); await over(p); await p.evaluate(() => { window.no = false; document.dispatchEvent(new Event('visibilitychange')); }); }), 'back in the page: drawn again'); })(),
    (async () => { const p = await page(), back = () => p.evaluate(() => document.dispatchEvent(new Event('visibilitychange'))); await start(p); await over(p); const was = await cube(p);
      for (const lost of [false, true]) { const n = await p.evaluate(lost => { if (lost) take(); return empty(); }, lost), none = await cube(p); await back(); await p.waitForTimeout(400); const now = await cube(p); ok(n > 1 && now.sum === was.sum, `${n} flat canvases emptied${lost ? ', the WebGL picture taken too' : ''}: ${none.n} coloured points, back in the page ${now.n} of ${was.n}`); }
    })(),
    (async () => { const p = await page(), was = await p.evaluate(points, '#list canvas'); await p.click('#bankBack'); await p.evaluate(() => take()); await p.click('#choose'); await p.waitForTimeout(500); const now = await p.evaluate(points, '#list canvas'); ok(was.n > 5000 && now.sum === was.sum, `the list of ready cubes: ${was.n} before, ${now.n} after`); })(),
  ]);
  // every flat canvas emptied in the background, on every screen, also while another screen is open: each picture must come back, point for point (issue 196)
  const wiped = async (p, sel, what, other) => { await p.waitForTimeout(700); const was = await p.evaluate(points, sel); if (other) await other[0](); const n = await p.evaluate(() => { const n = empty(); document.dispatchEvent(new Event('visibilitychange')); return n; }); if (other) await other[1](); await p.waitForTimeout(500); const now = await p.evaluate(points, sel); ok(was.n > 500 && now.sum === was.sum, `${n} canvases emptied, ${what}: ${was.n} coloured points before, ${now.n} after`); };
  await Promise.all([
    (async () => { const p = await page(); await wiped(p, '#list canvas', 'the ready cubes'); await start(p); await over(p); await p.goto(url); await p.waitForFunction(() => document.getElementById('mine').onclick); await p.click('#mine'); await p.waitForSelector('#mineList canvas'); await wiped(p, '#mineList canvas', '"My cubes"'); await p.click('#mineBack'); await p.click('#scramble'); await wiped(p, '#mixCube', 'the scramble'); })(),
    (async () => { const p = await page(), dir = require('path').join(__dirname, 'sets/white-shine'), six = require('fs').readdirSync(dir).filter(f => /\.jpe?g$/i.test(f)).map(f => dir + '/' + f); await p.click('#bankBack'); await p.setInputFiles('#files', six); await p.waitForSelector('#which:not([hidden])', { timeout: 60000 }); await wiped(p, '#cubes canvas', '"Which one is your cube?"');
      const cubes = p.locator('#cubes button'); while (await p.locator('#which').isVisible()) { await cubes.first().click(); await p.waitForTimeout(300); } await wiped(p, '#checkCube', '"Is this your cube?"'); await wiped(p, '#checkCube', '"Is this your cube?", while the photos are open', [() => p.evaluate(() => { document.getElementById('check').hidden = true; }), () => p.evaluate(() => { document.getElementById('check').hidden = false; })]);
      await p.evaluate(() => { document.getElementById('check').hidden = true; document.getElementById('photos').hidden = false; }); await wiped(p, '#thumbs canvas', 'the six photos'); await p.locator('#thumbs button').first().click(); await p.waitForTimeout(300); await wiped(p, '#big', 'the big photo with its corners'); })(),
  ]);
  await b.close(); await close?.(); console.log(wrong ? `${wrong} WRONG` : 'all right'); process.exit(wrong ? 1 : 0);
})();
