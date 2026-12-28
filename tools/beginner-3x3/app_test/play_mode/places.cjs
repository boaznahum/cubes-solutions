// Is there room for the switch "Auto" (#211) in the bottom corner of the cube's box, in all five apps? It is only put into the test browser, not into the apps.   NODE_PATH=$(npm root -g) node tools/beginner-3x3/app_test/play_mode/places.cjs OUTDIR
// Four screens each, voice off (then Slow, Normal, Fast is there too): pictures APP-SCREEN.png, and how many points of the cube's drawing lie under the switch.
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = path.join(__dirname, '../../../..'), out = process.argv[2];
const TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml' }, W = 64, H = 48;
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const server = http.createServer((q, r) => { let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; fs.readFile(f, (e, b) => { r.writeHead(e ? 404 : 200, { 'content-type': TYPE[path.extname(f)] || 'application/octet-stream' }); r.end(b); }); }).listen(0);
  const browser = await chromium.launch(), jobs = ['beginner-3x3', 'bandaged-5x5-step2', 'skewb', '2x2', 'polaris-cube'].flatMap(app => [[320, 568, 0], [390, 664, 0], [360, 640, 1], [667, 331, 0]].map(s => [app, ...s]));
  await Promise.all([1, 2, 3].map(async () => { for (let j; (j = jobs.shift());) {
    const [app, width, height, he] = j, c = await browser.newContext({ ...devices['iPhone 13'], viewport: { width, height }, deviceScaleFactor: 2 }), p = await c.newPage(), name = `${app}-${width}${he ? '-he' : ''}`;
    try {
      await p.goto(`http://localhost:${server.address().port}/apps/${app}/`); if (he) { await p.click('#lang'); await p.waitForTimeout(300); } await p.click('#choose'); await p.locator('#list button').nth(2).click(); await p.waitForSelector('#guide:not([hidden])'); await p.click('#sound'); await p.click('#next'); await p.waitForTimeout(2500);
      const r = await p.evaluate(([W, H, he]) => {
        const cv = document.querySelector('#guide canvas'), box = cv.closest('#cubebox') || cv.parentElement, b = box.getBoundingClientRect(), v = cv.getBoundingClientRect(), x = he ? b.left : b.right - W, y = b.bottom - H, k = cv.width / v.width;
        const c = document.createElement('canvas'); c.width = cv.width; c.height = cv.height; const g = c.getContext('2d'); g.drawImage(cv, 0, 0); let under = 0; const x0 = Math.max(0, (x - v.left) * k), x1 = Math.min(c.width, (x - v.left + W) * k), y0 = Math.max(0, (y - v.top) * k), y1 = Math.min(c.height, (y - v.top + H) * k);
        if (x1 > x0 && y1 > y0) { const d = g.getImageData(x0, y0, x1 - x0, y1 - y0).data; for (let i = 3; i < d.length; i += 4) if (d[i] > 20) under++; }
        const e = document.createElement('div'); e.innerHTML = `<i style="display:block;width:30px;height:16px;border-radius:9px;background:#8a8a84;position:relative"><i style="position:absolute;width:12px;height:12px;border-radius:6px;background:#fff;top:2px;inset-inline-start:2px"></i></i>${he ? 'אוטומטי' : 'Auto'}`; e.style.cssText = `position:fixed;left:${x}px;top:${y}px;width:${W}px;height:${H}px;box-sizing:border-box;border:1px solid var(--line,#ccc);border-radius:10px;background:var(--card,#fff);display:grid;place-items:center;align-content:center;gap:2px;font-size:13px;line-height:1.1;z-index:5`; document.body.append(e);
        return { under, box: [b.left, b.top, b.width, b.height].map(Math.round), bar: Math.round(document.getElementById('bar').getBoundingClientRect().top - b.bottom) };
      }, [W, H, he]);
      console.log(r.under ? 'COVERS' : 'free  ', name.padEnd(26), JSON.stringify(r)); await p.screenshot({ path: `${out}/${name}.png` });
    } catch (e) { console.log('FAILED', name, e.message.split('\n')[0]); }
    await c.close();
  } }));
  await browser.close(); server.close();
})();
