// The page on phones: it opens without an error or a missing file, the cube is drawn whole, nothing is wider than the screen, the menu's parts unfold; after the phone took the picture away it comes back; a browser that can't draw says so.
//   node page.cjs [OUT_DIR]      (OUT_DIR: also pictures of the page and of "About" for each size)
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '../../..'), TYPE = { '.js': 'text/javascript', '.html': 'text/html', '.css': 'text/css', '.svg': 'image/svg+xml' };
(async () => {
  const out = process.argv[2], bad = [], server = http.createServer((q, r) => { let f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; fs.readFile(f, (e, d) => { if (e) { r.statusCode = 404; r.end(); return; } r.setHeader('content-type', TYPE[path.extname(f)] || 'application/octet-stream'); r.end(d); }); }).listen(0);
  const browser = await chromium.launch();
  for (const [width, height] of [[390, 760], [375, 667], [360, 640], [320, 568], [844, 390]]) {
    const page = await browser.newPage({ viewport: { width, height }, hasTouch: true });
    page.on('pageerror', e => bad.push(`${width}: ${e.message}`)); page.on('response', r => r.status() > 399 && bad.push(`${width}: ${r.status()} ${r.url()}`));
    await page.goto(`http://localhost:${server.address().port}/apps/polaris-cube/#turn`); await page.waitForFunction(() => document.getElementById('version').textContent && globalThis.polaris);
    const cube = () => page.evaluate(() => { const c = document.getElementById('live'), { width: w, height: h } = c, d = c.getContext('2d').getImageData(0, 0, w, h).data; let n = 0, edge = 0; for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (d[(y * w + x) * 4 + 3] > 128) { n++; if (!x || !y || x === w - 1 || y === h - 1) edge++; } return { part: n / Math.min(w, h) ** 2, edge, sharp: w / c.getBoundingClientRect().width }; });
    const drawn = async when => { await page.waitForFunction(() => { const c = document.getElementById('live'); return c.getContext('2d').getImageData(c.width / 2, c.height / 2, 1, 1).data[3] > 200; }, null, { timeout: 15000 }).catch(() => {}); const c = await cube(); if (c.part < .35 || c.edge) bad.push(`${width}, ${when}: the cube isn't there or is cut off: ${JSON.stringify(c)}`); };
    await drawn('at the start'); if (out) await page.screenshot({ path: path.join(out, `cube-${width}.png`) });
    if (await page.evaluate(() => document.getElementById('live').getBoundingClientRect().bottom > innerHeight)) bad.push(`${width}: the cube isn't whole on the first screen`);
    if (width === 375) { await page.evaluate(async () => { const { scene } = await import('./src/render.js'), c = document.getElementById('live'); c.getContext('2d').clearRect(0, 0, c.width, c.height); scene().g.getExtension('WEBGL_lose_context').loseContext(); }); await drawn('after the picture was lost'); await page.setViewportSize({ width: 667, height: 375 }); await page.waitForTimeout(500); await drawn('turned on its side'); await page.setViewportSize({ width, height }); }
    if (width === 390) {      // the dark strips in the hairlines: at every rest, also mixed, each leaf lies beside a corner; in the middle of a turn exactly those pairs are apart of which one moves and the other stays
      const r = await page.evaluate(async () => { const { solved, step, PIECES } = await import('./src/cube.js'), { mix } = await import('./src/live.js'), { draw, scene } = await import('./src/render.js'), c = Object.assign(document.createElement('canvas'), { width: 40, height: 40 }), sum = pose => { draw(c, pose, { scale: 10, x: 20, y: 20, yaw: 20, pitch: 22 }); const s = scene().strips(); return [s.leaf.reduce((a, b) => a + b), s.corner.reduce((a, b) => a + (b & 1) + (b >> 1 & 1) + (b >> 2 & 1), 0)].join(); };
        let cube = solved(); const out = [sum(cube.pose)]; for (const s of [{ kind: 'all', what: 60 }, ...mix(12)]) cube = step(cube, s).next; out.push(sum(cube.pose)); const half = step(cube, { kind: 'turn', what: 'URF' }), twist = step(cube, { kind: 'twist', what: 'urf' }); out.push(sum(half.at(.5)), half.moving.filter(q => q.startsWith('leaf')).length, sum(twist.at(.5)), sum(step(cube, { kind: 'all', what: -60 }).at(.5))); return out; });
      if (JSON.stringify(r) !== JSON.stringify(['24,24', '24,24', '18,18', 12, '24,24', '24,24'])) bad.push(`the dark strips: ${JSON.stringify(r)}`);
    }
    await page.tap('#menuBtn');
    for (const part of ['notes', 'about']) { await page.tap(`[data-part=${part}]`); if (!(await page.locator('#menu .m-in').isVisible())) bad.push(`${width}: ${part} doesn't unfold`); }
    if (await page.evaluate(() => document.documentElement.scrollWidth) > width) bad.push(`${width}: wider than the screen`);

    if (out) await page.screenshot({ path: path.join(out, `page-${width}.png`) });
    await page.close();
  }
  { const page = await browser.newPage(); await page.addInitScript(() => { const get = HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext = function (k, ...a) { return k === 'webgl2' ? null : get.call(this, k, ...a); }; }); await page.goto(`http://localhost:${server.address().port}/apps/polaris-cube/#turn`); await page.waitForSelector('#problem:not([hidden])', { timeout: 10000 }).catch(() => bad.push("a browser that can't draw says nothing")); await page.close(); }
  await browser.close(); server.close(); console.log(bad.join('\n') || 'the page: ok'); process.exitCode = +!!bad.length;
})();
