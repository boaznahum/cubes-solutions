// Opens the page with the clips (clips.html as index.html, beside the clips) on a phone size: no sideways scroll, every button plays its own clip; makes a picture of it.
//   node clips_look.cjs FOLDER-OF-THE-CLIPS PICTURE.png
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
(async () => {
  const srv = http.createServer((q, r) => { const f = path.join(process.argv[2], q.url === '/' ? 'index.html' : path.basename(q.url)); if (!fs.existsSync(f)) { r.statusCode = 404; return r.end(); } r.setHeader('content-type', { '.html': 'text/html', '.mp4': 'video/mp4', '.jpg': 'image/jpeg' }[path.extname(f)]); r.end(fs.readFileSync(f)); }).listen(0);
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] }), p = await b.newPage({ viewport: { width: 390, height: 844 } }); p.on('pageerror', e => console.log('ERROR', e.message));
  await p.goto(`http://localhost:${srv.address().port}/`); console.log('sideways scroll:', await p.evaluate(() => document.documentElement.scrollWidth - innerWidth));
  for (const x of await p.locator('button').all()) { await x.click(); await p.waitForTimeout(350); console.log(await p.evaluate(() => { const v = document.getElementById('v'); return v.src.split('/').pop() + ' ' + (v.error ? 'BAD ' + v.error.message : v.paused ? 'BAD, not playing' : 'plays, ' + v.duration.toFixed(1) + ' s'); })); }
  await p.locator('button').nth(1).click(); await p.waitForTimeout(900); await p.evaluate(() => scrollTo(0, 0)); await p.screenshot({ path: process.argv[3] }); await b.close(); srv.close();
})();
