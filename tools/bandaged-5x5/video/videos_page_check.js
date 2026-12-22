// Checks the videos page: every video plays and saves whole, at phone width.  node videos_page_check.js PAGEDIR OUT.png
// (PAGEDIR: what videos_page.py wrote, with the mp4 files beside it.)
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
(async () => {
  const [dir, out] = process.argv.slice(2);
  const srv = http.createServer((q, r) => { const f = path.join(dir, q.url === '/' ? 'index.html' : path.basename(q.url));
    fs.existsSync(f) ? fs.createReadStream(f).pipe(r.writeHead(200, { 'Content-Type': { '.html': 'text/html', '.jpg': 'image/jpeg', '.mp4': 'video/mp4' }[path.extname(f)] })) : r.writeHead(404).end(); }).listen(0);
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 390, height: 844 } }); const bad = [];
  p.on('pageerror', e => bad.push(e.message));
  await p.addInitScript(() => { window.saved = []; window.claude = { use: async () => ({ save: async x => { const h = await crypto.subtle.digest('SHA-256', await x.data.arrayBuffer()); window.saved.push([x.filename, x.data.size, [...new Uint8Array(h)].map(b => b.toString(16).padStart(2, '0')).join('')]); } }) }; });
  await p.goto(`http://localhost:${srv.address().port}/`);
  const n = await p.locator('section').count();
  for (let i = 0; i < n; i++) { await p.locator('.save').nth(i).click(); await p.waitForFunction(k => document.querySelectorAll('.say')[k].textContent === 'Saved.', i); }
  const saved = await p.evaluate(() => window.saved), wide = await p.evaluate(() => document.documentElement.scrollWidth);
  saved.forEach(s => console.log(s.join('  ')));
  const sizes = fs.readdirSync(dir).filter(f => /^part.*mp4$/.test(f)).sort().map(f => fs.statSync(path.join(dir, f)).size);
  const full = fs.readdirSync(dir).filter(f => /^full-.*mp4$/.test(f)).reduce((n, f) => n + fs.statSync(path.join(dir, f)).size, 0);
  if (full) sizes.push(full);   // the full video, on its own page (PAGEDIR/full)
  console.log(JSON.stringify(saved.map(s => s[1])) === JSON.stringify(sizes) ? 'every video saves whole' : 'WRONG SIZE', '| width', wide, '| errors', bad.length);
  await p.screenshot({ path: out }); await b.close(); srv.close();
})();
