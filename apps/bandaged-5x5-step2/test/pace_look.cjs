// Pictures of the rolling text (the voice is off), on several screens and in both languages, and what moves: node test/pace_look.cjs OUTDIR [number of the ready cube]
// Prints for each screen: the cube's place in every moment (one place is right), the sentences as they came, and whether the choice slow/normal/fast covers the drawn cube.
const http = require('http'), fs = require('fs'), path = require('path'), { chromium } = require('playwright'), out = process.argv[2], root = path.join(__dirname, '../../..');
const TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json', svg: 'image/svg+xml', m4a: 'audio/mp4' };
(async () => {
  const server = http.createServer((q, a) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, d) => { a.writeHead(e ? 404 : 200, { 'content-type': TYPE[f.split('.').pop()] || 'text/plain' }); a.end(d); }); }).listen(0); await new Promise(r => server.once('listening', r));
  const browser = await chromium.launch(); fs.mkdirSync(out, { recursive: true });
  await Promise.all([[320, 568, 'en'], [375, 547, 'he'], [390, 664, 'en'], [390, 664, 'he'], [844, 340, 'en'], [1200, 800, 'en']].map(async ([width, height, lang]) => {
    const c = await browser.newContext({ viewport: { width, height }, hasTouch: true, deviceScaleFactor: 1.5 }), p = await c.newPage(), errors = []; p.on('pageerror', e => errors.push(e.message));
    await p.addInitScript(l => { localStorage.setItem('bandaged-step2-sound', 'off'); localStorage.setItem('bandaged-step2-lang', l); }, lang);
    await p.goto(`http://localhost:${server.address().port}/apps/bandaged-5x5-step2/`); await p.click('#choose'); await p.waitForSelector('#list button'); await p.locator('#list button').nth(+process.argv[3] || 0).click(); await p.waitForSelector('#guide:not([hidden])');
    await p.evaluate(() => { const seen = window.seen = { at: new Set(), text: [] }, look = () => { const r = document.getElementById('cube').getBoundingClientRect(), t = document.getElementById('subtitle').textContent; seen.at.add([r.x, r.y, r.width, scrollY].map(Math.round).join()); if (seen.text.at(-1) !== t) seen.text.push(t); requestAnimationFrame(look); }; look(); });
    for (let k = 1; k <= 4; k++) { await p.waitForTimeout(2600); await p.screenshot({ path: path.join(out, `${width}_${lang}_${k}.png`) }); }
    const s = await p.evaluate(() => {
      const c = document.getElementById('cube'), r = c.getBoundingClientRect(), k = c.width / r.width, d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let over = 0;
      for (const b of document.querySelectorAll('[data-pace]')) { const q = b.getBoundingClientRect(); for (let y = q.top; y < q.bottom; y++) for (let x = q.left; x < q.right; x++) { const X = Math.floor((x - r.left) * k), Y = Math.floor((y - r.top) * k); if (X >= 0 && Y >= 0 && X < c.width && Y < c.height && d[4 * (Y * c.width + X) + 3] > 20) over++; } }
      return { at: [...window.seen.at], text: window.seen.text, over };
    });
    console.log(`${width}x${height} ${lang}: cube at ${s.at.join(' | ')}; pixels of the cube under the choice: ${s.over}; ${s.text.length} sentences${errors.length ? '; ERRORS ' + errors.join(' | ') : ''}`);
  }));
  await browser.close(); server.close();
})();
