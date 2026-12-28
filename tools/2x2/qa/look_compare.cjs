/* Pictures of the app's cube (the first ready cube) and of four pictures of the guide, to look at beside the
   photos of the real cube in tools/2x2/photos/ (#181).
   Run, from the root of the repository:  NODE_PATH=$(npm root -g) node tools/2x2/qa/look_compare.cjs OUTDIR
   It writes OUTDIR/app.png and OUTDIR/guide.png. */
const { chromium } = require('playwright'), fs = require('fs'), http = require('http'), path = require('path');
const root = path.resolve(__dirname, '../../..'), out = path.resolve(process.argv[2]);
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml' };
const server = http.createServer((q, r) => {
  let f = path.join(root, decodeURIComponent(q.url.split('?')[0]));
  if (f.endsWith('/')) f += 'index.html';
  fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(d); });
});
server.listen(0, async () => {
  const browser = await chromium.launch(), p = await browser.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
  await p.goto(`http://localhost:${server.address().port}/apps/2x2/`);
  await p.waitForTimeout(2000);
  await p.click('#choose');
  await p.locator('.pick').first().click();
  await p.waitForTimeout(3000);
  await p.screenshot({ path: `${out}/app.png` });
  const g = await browser.newPage({ viewport: { width: 820, height: 1100 } });
  await g.setContent('<body style="background:#fff;margin:0">' + ['hold', 'corner-1', 'parity-1', 'cycle-1'].map(n =>
    `<img style="width:49%" src="data:image/svg+xml;base64,${fs.readFileSync(`${root}/guides/2x2/img/${n}.svg`).toString('base64')}">`).join(''));
  await g.waitForTimeout(800);
  await g.screenshot({ path: `${out}/guide.png`, fullPage: true });
  await browser.close();
  server.close();
});
