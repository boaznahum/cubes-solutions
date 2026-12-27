// The page on phones: it opens without an error or a missing file, the cube is drawn whole, nothing is wider than the screen, the menu's parts unfold; after the phone took the picture away it comes back; a browser that can't draw says so.
//   node page.cjs [OUT_DIR]      (OUT_DIR: also pictures of the page and of "About" for each size)
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '../../..'), TYPE = { '.js': 'text/javascript', '.html': 'text/html', '.css': 'text/css', '.svg': 'image/svg+xml' };
(async () => {
  const out = process.argv[2], bad = [], server = http.createServer((q, r) => { let f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; fs.readFile(f, (e, d) => { if (e) { r.statusCode = 404; r.end(); return; } r.setHeader('content-type', TYPE[path.extname(f)] || 'application/octet-stream'); r.end(d); }); }).listen(0);
  const browser = await chromium.launch();
  for (const [width, height] of [[390, 760], [375, 667], [360, 640], [320, 568], [844, 390]]) {
    const page = await browser.newPage({ viewport: { width, height }, hasTouch: true });
    page.on('pageerror', e => bad.push(`${width}: ${e.message}`)); page.on('response', r => r.status() > 399 && bad.push(`${width}: ${r.status()} ${r.url()}`));
    await page.goto(`http://localhost:${server.address().port}/apps/polaris-cube/`); await page.waitForFunction(() => document.getElementById('version').textContent);
    const cube = () => page.evaluate(() => { const c = document.getElementById('cube'), { width: w, height: h } = c, d = c.getContext('2d').getImageData(0, 0, w, h).data; let n = 0, edge = 0; for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (d[(y * w + x) * 4 + 3] > 128) { n++; if (!x || !y || x === w - 1 || y === h - 1) edge++; } return { part: n / Math.min(w, h) ** 2, edge, sharp: w / c.getBoundingClientRect().width }; });
    const drawn = async when => { await page.waitForFunction(() => { const c = document.getElementById('cube'); return c.getContext('2d').getImageData(c.width / 2, c.height / 2, 1, 1).data[3] > 200; }, null, { timeout: 15000 }).catch(() => {}); const c = await cube(); if (c.part < .35 || c.edge) bad.push(`${width}, ${when}: the cube isn't there or is cut off: ${JSON.stringify(c)}`); };
    await drawn('at the start'); if (out) await page.screenshot({ path: path.join(out, `cube-${width}.png`) });
    if (await page.evaluate(() => document.getElementById('cube').getBoundingClientRect().bottom > innerHeight)) bad.push(`${width}: the cube isn't whole on the first screen`);
    if (width === 375) { await page.evaluate(async () => { const { scene } = await import('./src/render.js'), c = document.getElementById('cube'); c.getContext('2d').clearRect(0, 0, c.width, c.height); scene().g.getExtension('WEBGL_lose_context').loseContext(); }); await drawn('after the picture was lost'); await page.setViewportSize({ width: 667, height: 375 }); await page.waitForTimeout(500); await drawn('turned on its side'); await page.setViewportSize({ width, height }); }
    await page.tap('#menuBtn');
    for (const part of ['notes', 'about']) { await page.tap(`[data-part=${part}]`); if (!(await page.locator('#menu .m-in').isVisible())) bad.push(`${width}: ${part} doesn't unfold`); }
    if (await page.evaluate(() => document.documentElement.scrollWidth) > width) bad.push(`${width}: wider than the screen`);
    if (/photo/i.test(await page.locator('#menu').textContent())) bad.push(`${width}: "About" speaks of photos`);
    if (out) await page.screenshot({ path: path.join(out, `page-${width}.png`) });
    await page.close();
  }
  { const page = await browser.newPage(); await page.addInitScript(() => { const get = HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext = function (k, ...a) { return k === 'webgl2' ? null : get.call(this, k, ...a); }; }); await page.goto(`http://localhost:${server.address().port}/apps/polaris-cube/`); await page.waitForSelector('#problem:not([hidden])', { timeout: 10000 }).catch(() => bad.push("a browser that can't draw says nothing")); await page.close(); }
  await browser.close(); server.close(); console.log(bad.join('\n') || 'the page: ok'); process.exitCode = +!!bad.length;
})();
