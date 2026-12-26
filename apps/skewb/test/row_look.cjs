// A film strip of the page while a row of turns runs by itself: what stays, what goes, what comes.   NODE_PATH=$(npm root -g) node test/row_look.cjs OUT.png [page number, 0 the first] [ready Skewb, 5] [beginner|advanced] [ms between pictures, 240]
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '../../..'), [, , OUT, PAGE = '0', WHICH = '5', WAY = 'beginner', MS = '240'] = process.argv, TYPE = { '.js': 'text/javascript', '.html': 'text/html', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml' };
const server = http.createServer((q, a) => { let f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; fs.readFile(f, (e, d) => { if (!e && f.endsWith('src/app.js')) d = d + '\nwindow.toPage = go; window.pages = () => steps;'; a.writeHead(e ? 404 : 200, { 'content-type': TYPE[path.extname(f)] || 'text/plain' }); a.end(e ? '' : d); }); }).listen(0, async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 390, height: 760 } }); p.setDefaultTimeout(9000); p.on('pageerror', e => console.log('WRONG', e.message));
  await p.goto(`http://localhost:${server.address().port}/apps/skewb/`); await p.click('#choose'); await p.click(`.pick:nth-child(${WHICH})`); await p.waitForSelector('#guide:not([hidden])'); if (WAY === 'advanced') await p.click('text=Advanced');
  const strip = await p.evaluate(async ([n, ms]) => {
    window.toPage(n); const c = document.getElementById('cube'), W = 220, H = Math.round(W * c.height / c.width), all = [], end = performance.now() + 14000; let same = 0, last = '';
    while (performance.now() < end && all.length < 60) { await new Promise(r => setTimeout(r, ms)); const k = document.createElement('canvas'); k.width = W; k.height = H; k.getContext('2d').drawImage(c, 0, 0, W, H); const now = k.toDataURL(); if (now === last) continue; last = now; all.push(k); }
    const out = document.createElement('canvas'), cols = 9; out.width = cols * W; out.height = Math.ceil(all.length / cols) * H; const g = out.getContext('2d'); g.fillStyle = '#fbfaf6'; g.fillRect(0, 0, out.width, out.height); all.forEach((k, i) => g.drawImage(k, i % cols * W, Math.floor(i / cols) * H)); return [out.toDataURL(), all.length, window.pages()[n].title];
  }, [+PAGE, +MS]);
  fs.writeFileSync(OUT, Buffer.from(strip[0].split(',')[1], 'base64')); console.log(`${strip[1]} pictures of "${strip[2]}"`); await b.close(); server.close();
});
