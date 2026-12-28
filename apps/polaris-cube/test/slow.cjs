// A slow phone gets coarser pictures while the cube moves, and only a slow one. The drawing is replaced by one that takes as many milliseconds as the test says.
//   NODE_PATH=$(npm root -g) node test/slow.cjs
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '../../..'), TYPE = { '.js': 'text/javascript', '.html': 'text/html', '.css': 'text/css', '.svg': 'image/svg+xml' };
const FAKE = '\nexport function scene() {}\nglobalThis.cost = [];\nexport function draw() { const ms = globalThis.cost.length > 1 ? globalThis.cost.shift() : globalThis.cost[0] || 0, t = performance.now(); while (performance.now() - t < ms); }\n';
(async () => {
  const server = http.createServer((q, r) => fs.readFile(path.join(ROOT, q.url.split('?')[0].replace(/\/$/, '/index.html')), (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': TYPE[path.extname(q.url.split('?')[0].replace(/\/$/, '/index.html'))] || 'application/octet-stream' }); r.end(d); })).listen(0);
  const browser = await chromium.launch(), bad = [];
  const lines = fs.readFileSync(path.join(__dirname, '../src/render.js'), 'utf8').split('\n'), camera = lines.find(l => l.startsWith('export function camera') || l.startsWith('export const camera')); if (!camera || !/[;}]\s*(\/\/.*)?$/.test(camera)) throw new Error('camera() in render.js is not one line any more');
  /** cost: the milliseconds of each picture from now on, the last one stays; act: what the reader does. Returns the points of the picture for one of the page, moving and at rest. */
  const run = async (what, cost, act, right) => {
    const page = await browser.newPage({ viewport: { width: 390, height: 664 } }); page.on('pageerror', e => bad.push(`${what}: ${e.message}`));
    await page.route('**/src/render.js*', r => r.fulfill({ contentType: 'text/javascript', body: lines.filter(l => l.startsWith('import ')).join('\n') + '\n' + camera + FAKE })); await page.goto(`http://localhost:${server.address().port}/apps/polaris-cube/#turn`); await page.waitForFunction(() => globalThis.polaris);
    await page.evaluate(() => { const c = document.getElementById('live'); globalThis.points = () => Math.round(c.width / c.getBoundingClientRect().width * 100) / 100; globalThis.least = 9; const show = polaris.show; polaris.show = p => { show(p); if (polaris.busy) least = Math.min(least, points()); }; });
    await page.evaluate(c => { globalThis.cost = c; }, cost); await act(page); await page.waitForFunction(() => !polaris.busy, null, { timeout: 60000 }); const least = await page.evaluate(() => least), rest = await page.evaluate(() => points()); await page.close();
    const ok = right(least, rest); console.log(`${ok ? 'ok   ' : 'WRONG'} ${what}: ${least === 9 ? '' : least + ' moving, '}${rest} at rest`); if (!ok) bad.push(what);
  };
  const turns = page => page.evaluate(() => { polaris.ms = () => 1500; for (const id of ['all', 'turn', 'turn', 'turn']) document.getElementById(id).click(); });
  const long = page => page.evaluate(() => { polaris.ms = () => 20000; document.getElementById('all').click(); });
  const swipe = async page => { const b = await page.locator('#live').boundingBox(), x = b.x + b.width / 2, y = b.y + b.height / 2; await page.mouse.move(x, y); await page.mouse.down(); for (let i = 1; i < 6; i++) { await page.mouse.move(x + i * 15, y); await page.waitForTimeout(i % 2 ? 300 : 1200); } const p = await page.evaluate(() => points()); await page.evaluate(p => { least = p; }, p); await page.mouse.up(); };
  await run('a quick phone', [0], turns, (m, r) => m === 2 && r === 2);
  await run('one slow picture between quick ones', [0, 0, 0, 900, 0], turns, (m, r) => m === 2 && r === 2);
  await run('100 ms for a picture', [100], turns, (m, r) => m < 1.5 && r === 2);
  await run('1.5 seconds for a picture', [1500], long, (m, r) => m === 1 && r === 2);
  await run('a finger that rests, a quick phone', [0], swipe, (m, r) => m === 2 && r === 2);
  await browser.close(); server.close(); if (bad.length) { console.log('WRONG: ' + bad.join(', ')); process.exit(1); }
})().catch(e => { console.error(e); process.exit(2); });
