// Does the stand-alone copy of the app (build/preview.py OUTDIR) start and guide? A picture goes beside OUTDIR: pv.png.   NODE_PATH=$(npm root -g) node test/preview_look.cjs OUTDIR
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), R = process.argv[2], T = { '.js': 'text/javascript', '.html': 'text/html', '.css': 'text/css', '.json': 'application/json' };
const s = http.createServer((q, a) => { let f = path.join(R, q.url.split('?')[0]); if (f.endsWith('/')) f += 'index.html'; fs.readFile(f, (e, d) => { a.writeHead(e ? 404 : 200, { 'content-type': T[path.extname(f)] || 'text/plain' }); a.end(e ? '' : d); }); }).listen(0, async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 390, height: 760 }, deviceScaleFactor: 2 }); p.setDefaultTimeout(9000);
  p.on('pageerror', e => console.log('WRONG', e.message)); p.on('response', r => r.status() >= 400 && console.log('WRONG', r.status(), r.url()));
  await p.goto(`http://localhost:${s.address().port}/`); await p.click('#choose'); await p.click('.pick:nth-child(5)'); await p.waitForTimeout(800);
  for (let i = 0; i < 2; i++) { await p.click('#next'); await p.waitForTimeout(300); }
  await p.waitForTimeout(700); console.log(await p.textContent('#where'), '|', await p.textContent('#title')); await p.screenshot({ path: R + '/../pv.png' }); await b.close(); s.close();
});
