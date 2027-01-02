// The browser half of test/turns.py: draws what it asks for and compares the pieces; with a second name, also the pictures into that folder.   node test/turns.cjs TRUTH [DIR]
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../..'), [file, dir] = process.argv.slice(2), TYPE = { '.html': 'text/html', '.js': 'text/javascript' };
const server = http.createServer((q, r) => fs.readFile(path.join(ROOT, q.url.split(/[?#]/)[0]), (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': TYPE[path.extname(q.url.split(/[?#]/)[0])] || 'text/plain' }); r.end(d); }));
server.listen(0, async () => {
  const browser = await chromium.launch(), at = `http://localhost:${server.address().port}/apps/redi-barrel/test/turns.html`, faults = []; let bad = 0;
  const open = async (hash, more = {}) => { const p = await browser.newPage({ viewport: { width: 860, height: 900 }, ...more }); p.on('pageerror', e => faults.push(e.message)); await p.goto(at + hash); await p.waitForFunction('window.ready'); return p; };
  const page = await open('#none'), truth = JSON.parse(fs.readFileSync(file)), worst = [];
  for (const q of truth.asked) {
    const r = await page.evaluate(([q, t]) => window.compare(q, t), [q, { ...truth, asked: 0 }]); worst.push([r.other / r.all, q.move, q.part]);
    if (r.other / r.all > .004) { bad++; console.log(`WRONG ${q.move} at ${Math.round(q.part * 120)} degrees: ${r.other} of ${r.all} points show something else, for example ${JSON.stringify(r.example)}`); }
  }
  worst.sort((a, b) => b[0] - a[0]);
  console.log(`${bad ? 'NOT ' : ''}ok  ${truth.asked.length} pictures have the pieces of the guide's own; the worst one differs in ${(worst[0][0] * 100).toFixed(2)} % of its points (${worst[0][1]} at ${Math.round(worst[0][2] * 120)} degrees)`);
  if (dir) {
    fs.mkdirSync(dir, { recursive: true });
    for (const colorScheme of ['light', 'dark']) for (const end of ['U', 'D']) { const p = await open('#' + end, { colorScheme, deviceScaleFactor: 2 }); await p.screenshot({ path: path.join(dir, `turns-${end === 'U' ? 'top' : 'bottom'}-${colorScheme}.png`), fullPage: true }); await p.close(); }
    for (const what of ['sides', 'whole']) for (const colorScheme of ['light', 'dark']) { const p = await open('#' + what, { colorScheme, deviceScaleFactor: 2 }); await p.screenshot({ path: path.join(dir, `${what}-${colorScheme}.png`), fullPage: true }); await p.close(); }
  }
  for (const f of faults) console.log('ERROR ' + f);
  await browser.close(); server.close(); process.exit(bad || faults.length ? 1 : 0);
});
