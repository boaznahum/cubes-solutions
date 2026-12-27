// A phone may take the WebGL picture away while the page is in the background (Boaz, issue 100). Is the cube still drawn: at rest, in the middle of a turn, in the list of ready cubes,
// and when the phone gives no new picture until the page is back? The drawn cube must be the same, point for point, as on a page where nothing was taken.
//   NODE_PATH=$(npm root -g) node test/picture_lost.cjs [ADDRESS]
const { chromium } = require('playwright'), { open } = require('./site.cjs');
const spy = () => { const get = HTMLCanvasElement.prototype.getContext, all = new Set(); window.no = false;
  HTMLCanvasElement.prototype.getContext = function (kind, ...a) { if (/webgl/.test(kind) && window.no) return null; const g = get.call(this, kind, ...a); if (g && /webgl/.test(kind)) all.add(g); return g; };
  // every canvas of the page, also those that are never on it: a phone may empty them all in the background
  const flat = new Set(), make = Document.prototype.createElement; Document.prototype.createElement = function (n, ...a) { const e = make.call(this, n, ...a); if (/^canvas$/i.test(n)) flat.add(e); return e; };
  window.wipe = () => { let n = 0; for (const c of new Set([...flat, ...document.querySelectorAll('canvas')])) { if (!c.width || [...all].some(g => g.canvas === c)) continue; const g = get.call(c, '2d'); if (g) { g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, c.width, c.height); g.restore(); n++; } } document.dispatchEvent(new Event('visibilitychange')); return n; };
  window.take = () => { let n = 0; for (const g of all) if (!g.isContextLost()) { g.getExtension('WEBGL_lose_context').loseContext(); n++; } return n; };
  localStorage.setItem('2x2-sound', '{"time":1,"on":false}'); localStorage.setItem('2x2-pace', '{"time":1,"pace":"fast"}'); };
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
    (async () => { const p = await page(), was = await p.evaluate(points, '#list canvas'); await p.click('#bankBack'); await p.evaluate(() => take()); await p.click('#choose'); await p.waitForTimeout(500); const now = await p.evaluate(points, '#list canvas'); ok(was.n > 5000 && now.sum === was.sum, `the list of ready cubes: ${was.n} before, ${now.n} after`); })(),
  ]);
  // the canvases themselves are emptied while the page is in the background (from the 3x3 QA, 2026-12-27): every picture of every screen must come back, the floating faces too
  { const p = await page(), back = async (sel, what) => { await p.waitForTimeout(700); const was = await p.evaluate(points, sel); const n = await p.evaluate(() => wipe()); await p.waitForTimeout(500); const now = await p.evaluate(points, sel); ok(was.n > 500 && now.sum === was.sum, `${n} canvases emptied, ${what}: ${was.n} coloured points before, ${now.n} after`); };
    await back('#list canvas', 'the ready cubes'); await start(p); await over(p); await back('#cube', 'the guiding'); await p.goto(url); await p.waitForFunction(() => document.getElementById('mine').onclick); await p.click('#mine'); await p.waitForSelector('#mineList canvas'); await back('#mineList canvas', '"My cubes"'); await p.click('#mineBack');
    await p.click('#scramble'); await back('#mixCube', 'the scramble'); await p.click('#mixBack'); await p.click('#byHand'); for (const [i, c] of [...'WRGB'].entries()) { await p.click(`#hand [data-key=colour${c}]`); await p.click(`#hand .face button:nth-child(${i + 1})`); } await back('#hand canvas', 'the cube beside "By hand"');
    await p.evaluate(() => { location.hash = 'check=BBGYRYBYRGWBOYRGWROOWWGO'; location.reload(); }); await p.waitForSelector('#check:not([hidden])'); await back('#checkCube', '"Is this your cube?"'); }
  await b.close(); await close?.(); console.log(wrong ? `${wrong} WRONG` : 'all right'); process.exit(wrong ? 1 : 0);
})();
