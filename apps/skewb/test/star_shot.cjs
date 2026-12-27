// Pictures of the star algorithm on a phone: its first page before the turns, the half round, its last page, side by side; the first star algorithm of a ready Skewb and the next one below.   NODE_PATH=$(npm root -g) node test/star_shot.cjs OUT.png [ready Skewb, 5] [he]
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '../../..'), [, , OUT, WHICH = '5', LANG] = process.argv, TYPE = { '.js': 'text/javascript', '.html': 'text/html', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml' };
const server = http.createServer((q, a) => { let f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; fs.readFile(f, (e, d) => { if (!e && f.endsWith('src/app.js')) d = d + '\nwindow.toPage = go; window.pages = () => steps; window.drawing = drawing;'; a.writeHead(e ? 404 : 200, { 'content-type': TYPE[path.extname(f)] || 'text/plain' }); a.end(e ? '' : d); }); }).listen(0, async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 390, height: 760 }, deviceScaleFactor: 2 }); p.setDefaultTimeout(20000); p.on('pageerror', e => console.log('WRONG', e.message));
  await p.goto(`http://localhost:${server.address().port}/apps/skewb/`); if (LANG === 'he') await p.click('#lang'); await p.click('#choose'); await p.click(`.pick:nth-child(${WHICH})`); await p.waitForSelector('#guide:not([hidden])');
  const star = await p.evaluate(() => window.pages().map((s, i) => ({ i, n: s.sum && ['top', 'sides'].includes(s.stage) ? s.sum[0] : '', last: window.pages()[i + 1]?.sum !== s.sum })).filter(s => s.n)), shots = [];
  const first = star.filter((s, k) => s.n === '1' && star[k - 1]?.n !== '1'), half = star.filter(s => s.n === '2'), end = star.filter(s => s.n === '3' && s.last);
  for (let k = 0; k < Math.min(2, first.length); k++) for (const [n, s] of [first, half, end].entries()) {
    await p.evaluate(i => { window.toPage(i); }, s[k].i);
    if (!n) await p.waitForFunction(() => window.drawing.arrows.length >= 2 && window.drawing.arrows.every(a => a.pts.length > 1), null, { polling: 30 }).then(() => p.waitForTimeout(700));      // the arrows of the centres are there, nothing turns yet
    else await p.waitForFunction(() => document.getElementById('pause').textContent.match(/Repeat|שוב/) || !document.getElementById('next').disabled && !window.drawing.last[2] && document.getElementById('next').classList.contains('on'), null, { timeout: 15000 }).catch(() => {}).then(() => p.waitForTimeout(300));
    shots.push((await p.screenshot()).toString('base64'));
  }
  await p.setViewportSize({ width: 1200, height: 100 }); await p.setContent(`<body style="margin:0;background:#999;display:grid;grid-template-columns:repeat(3,390px);gap:12px">${shots.map(s => `<img width=390 src="data:image/png;base64,${s}">`).join('')}`); await p.waitForTimeout(300); await p.screenshot({ path: OUT, fullPage: true }); console.log(shots.length + ' screens'); await b.close(); server.close();
});
