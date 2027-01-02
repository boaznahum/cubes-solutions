// Pictures of the places that carry the public address, for Boaz to look at.
//   NODE_PATH=$(npm root -g) node tools/contact_shots.cjs OUTDIR
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..'), out = process.argv[2], types = { html: 'text/html', js: 'text/javascript', css: 'text/css', svg: 'image/svg+xml', webp: 'image/webp', png: 'image/png', json: 'application/json' };
const server = http.createServer((q, r) => { let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': types[f.split('.').pop()] || 'application/octet-stream' }); r.end(d); }); });
server.listen(0, async () => {
  const at = `http://localhost:${server.address().port}/`, b = await chromium.launch(), c = await b.newContext({ ...devices['iPhone 13'], deviceScaleFactor: 2 }), p = await c.newPage();
  const shot = async (url, name, before) => { await p.goto(at + url); if (before) await before(); await p.waitForTimeout(700); await p.screenshot({ path: path.join(out, name + '.png') }); };
  await shot('guides/beginner-3x3/', 'guide');
  await shot('apps/', 'apps');
  await shot('apps/beginner-3x3/', 'about', async () => { await p.click('#menuBtn'); await p.click('#menu [data-part=about]'); });
  await shot('apps/beginner-3x3/', 'about-he', async () => { await p.locator('.crumb').getByText('עברית').click(); await p.click('#menuBtn'); await p.click('#menu [data-part=about]'); });
  await b.close(); server.close();
});
