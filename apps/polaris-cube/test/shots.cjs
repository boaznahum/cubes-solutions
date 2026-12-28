// Quick pictures of the page for the eye, no test: three sizes, one in the dark, from the front and from behind: node shots.cjs OUT_DIR
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '../../..'), TYPE = { '.js': 'text/javascript', '.html': 'text/html', '.css': 'text/css', '.svg': 'image/svg+xml' };
(async () => {
  const server = http.createServer((q, r) => { let f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; fs.readFile(f, (e, d) => { r.statusCode = e ? 404 : 200; r.setHeader('content-type', TYPE[path.extname(f)] || 'application/octet-stream'); r.end(d); }); }).listen(0), browser = await chromium.launch();
  await Promise.all([[390, 664, 'light'], [320, 568, 'light'], [375, 547, 'dark']].map(async ([width, height, colorScheme]) => {
    const p = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: 2, colorScheme }); p.on('pageerror', e => console.log(e.message)); await p.goto(`http://localhost:${server.address().port}/apps/polaris-cube/#turn`); await p.waitForFunction(() => globalThis.polaris);
    await p.evaluate(() => { polaris.ms = () => 1; document.getElementById('all').click(); }); await p.waitForFunction(() => !polaris.busy); await p.waitForTimeout(500); await p.screenshot({ path: path.join(process.argv[2], `shot-${width}.png`) });
    await p.evaluate(() => { polaris.view.yaw = -130; polaris.view.pitch = -30; polaris.changed(); }); await p.waitForTimeout(500); await p.screenshot({ path: path.join(process.argv[2], `shot-${width}-behind.png`) });
  })); await browser.close(); server.close();
})();
