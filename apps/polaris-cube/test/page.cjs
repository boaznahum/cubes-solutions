// The page on phones: it opens without an error or a missing file, nothing is wider than the screen, the menu's parts unfold.
//   node page.cjs [OUT_DIR]      (OUT_DIR: also a picture of "About" for each size)
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '../../..'), TYPE = { '.js': 'text/javascript', '.html': 'text/html', '.css': 'text/css', '.svg': 'image/svg+xml' };
(async () => {
  const out = process.argv[2], bad = [], server = http.createServer((q, r) => { let f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; fs.readFile(f, (e, d) => { if (e) { r.statusCode = 404; r.end(); return; } r.setHeader('content-type', TYPE[path.extname(f)] || 'application/octet-stream'); r.end(d); }); }).listen(0);
  const browser = await chromium.launch();
  for (const [width, height] of [[390, 760], [375, 667], [360, 640], [320, 568], [844, 390]]) {
    const page = await browser.newPage({ viewport: { width, height }, hasTouch: true });
    page.on('pageerror', e => bad.push(`${width}: ${e.message}`)); page.on('response', r => r.status() > 399 && bad.push(`${width}: ${r.status()} ${r.url()}`));
    await page.goto(`http://localhost:${server.address().port}/apps/polaris-cube/`); await page.waitForFunction(() => document.getElementById('version').textContent);
    await page.tap('#menuBtn');
    for (const part of ['notes', 'about']) { await page.tap(`[data-part=${part}]`); if (!(await page.locator('#menu .m-in').isVisible())) bad.push(`${width}: ${part} doesn't unfold`); }
    if (await page.evaluate(() => document.documentElement.scrollWidth) > width) bad.push(`${width}: wider than the screen`);
    if (out) await page.screenshot({ path: path.join(out, `page-${width}.png`) });
    await page.close();
  }
  await browser.close(); server.close(); console.log(bad.join('\n') || 'the page: ok'); process.exitCode = +!!bad.length;
})();
