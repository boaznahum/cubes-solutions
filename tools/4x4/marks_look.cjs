// Do the marks (tools/4x4/marks.py) change how the guides look? Both guides with and without them, every picture loaded, at 390 and 1200, pixel by pixel.   node tools/4x4/marks_look.cjs
// The old page is taken three times: now and then two pictures of one and the same page differ a little; only a new one like none of them is a change.
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..', '..'), TYPE = { html: 'text/html', css: 'text/css', js: 'text/javascript', svg: 'image/svg+xml' };
const old = Object.fromEntries(['4x4', 'big-cubes'].map(g => [`/guides/${g}/old.html`, execFileSync('python3', ['tools/4x4/marks.py', '--without', `guides/${g}/index.html`], { cwd: ROOT, maxBuffer: 1e8 })]));
const server = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]), send = b => { r.writeHead(b ? 200 : 404, { 'content-type': TYPE[u.split('.').pop()] || 'application/octet-stream' }); r.end(b || ''); }; if (old[u]) send(old[u]); else fs.readFile(path.join(ROOT, u), (e, b) => send(e ? null : b)); });
(async () => {
  await new Promise(r => server.listen(0, r)); const b = await chromium.launch(); let bad = 0;
  const shot = async (g, w, f) => { const p = await b.newPage({ viewport: { width: w, height: 900 } }); await p.goto(`http://localhost:${server.address().port}/guides/${g}/${f}`); await p.evaluate(async () => { document.querySelectorAll('img').forEach(i => { i.loading = 'eager'; }); await Promise.all([...document.images].map(i => i.decode().catch(() => 0))); }); await p.waitForTimeout(300); const s = await p.screenshot({ fullPage: true }); await p.close(); return s; };
  await Promise.all(['4x4', 'big-cubes'].map(async g => { for (const w of [390, 1200]) { const now = await shot(g, w, 'index.html'), was = [await shot(g, w, 'old.html'), await shot(g, w, 'old.html'), await shot(g, w, 'old.html')], same = was.some(x => x.equals(now)); if (!same) bad++; console.log(g, w, same ? 'looks the same' : 'LOOKS OTHER'); } }));
  await b.close(); server.close(); process.exit(bad ? 1 : 0);
})();
