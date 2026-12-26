// The list of the cases under the cube, on phones of several sizes: the newest case is always seen, on top, and pushes the older ones down;
// those of the tile that was checked before stay under it and can be reached; while the moves are played the case that fits stays.
// NODE_PATH=$(npm root -g) node test/list.cjs [OUTDIR for pictures]
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const root = path.join(__dirname, '../../..'), out = process.argv[2], TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', svg: 'image/svg+xml', json: 'application/json' };
const server = http.createServer((q, r) => { let f = path.join(root, q.url.split('?')[0]); if (f.endsWith('/')) f += 'index.html'; if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream' }); r.end(fs.readFileSync(f)); });
// width, height of the page inside the browser: iPhone SE, 13, 16 Pro, Pro Max, in the Claude app (less height), on its side, a computer
const SIZES = [[375, 547], [390, 664], [402, 714], [440, 796], [390, 600], [393, 480], [844, 340], [1200, 800]];
(async () => {
  await new Promise(r => server.listen(0, r));
  const url = `http://localhost:${server.address().port}/apps/bandaged-5x5-step2/`, b = await chromium.launch(), errors = [];
  const { ready } = await import('../src/bank.js'), { readPage } = await import('../src/page.js'), { script } = await import('../src/guide.js'), { yellowLayer } = await import('../src/cube.js');
  const { cases } = readPage(fs.readFileSync(path.join(root, 'guides/bandaged-5x5/index.html'), 'utf8')), bank = JSON.parse(fs.readFileSync(path.join(__dirname, '../cubes.json')));
  // the longest list of all ready cubes with two cases or more, the last one fits, and a tile before it whose cases stay
  let best = { n: 0 };
  bank.forEach((c, cube) => yellowLayer(ready(c)) && script(ready(c), cases, 'learn', 'bank').forEach((s, at) => { const n = s.lines.length; if (n > best.n && s.place && s.place.number && (s.tries || []).length > 1 && s.lines.some(l => l.head)) best = { n, cube, at, lines: s.lines.map(l => l.text) }; }));
  console.log('the longest list:', JSON.stringify(best));
  await Promise.all(SIZES.map(async ([width, height]) => {
    const p = await b.newPage({ viewport: { width, height }, deviceScaleFactor: out ? 2 : 1, hasTouch: width < 900, reducedMotion: 'reduce' }), name = `${width}x${height}`;
    p.on('pageerror', e => errors.push(`${name}: ${e.message}`));
    await p.exposeFunction('picture', () => out && p.screenshot({ path: path.join(out, `list-${name}-second.png`) }));
    await p.addInitScript(() => { Object.defineProperty(window, 'speechSynthesis', { value: undefined }); });
    await p.goto(url); await p.click('#choose'); await p.locator('#list button').nth(best.cube).click(); await p.waitForSelector('#guide:not([hidden])');
    await p.evaluate(async at => { const $ = id => document.getElementById(id), now = () => JSON.parse(localStorage.getItem('bandaged-step2')).at; while (now() < at) { const was = now(); if (!$('next').disabled) $('next').click(); else if ($('pause').textContent === 'Pause') $('pause').click(); while (now() === was && $('next').disabled) await new Promise(r => setTimeout(r, 5)); } }, best.at);
    // each time a line appears: is it on top of the list, whole, under the cube and above the buttons? Are the older ones still there, under it?
    const seen = await p.evaluate(async () => {
      const $ = id => document.getElementById(id), out = [], shown = () => [...$('lines').children].filter(l => !l.hidden).map(l => l.textContent);
      let was = shown(); if (!was.length) return [];
      while (true) {
        const now = shown();
        if (now.length > was.length) {
          await new Promise(r => setTimeout(r, 500));
          const box = $('lines').getBoundingClientRect(), bar = $('bar').getBoundingClientRect().top, cube = $('cube').getBoundingClientRect(), r = $('lines').querySelector('li:not([hidden])').getBoundingClientRect();
          out.push({ text: now[0], ok: (r.top >= cube.bottom - 1 || r.left >= cube.right - 1) && r.top >= box.top - 1 && r.bottom <= Math.min(box.bottom, bar, innerHeight) + 1, kept: now.slice(-was.length).join() === was.join(), room: Math.round(Math.min(bar, box.bottom) - box.top), cube: Math.round(cube.width), cubeSeen: cube.top >= 0 });
          was = now; if (!window.first) { window.first = true; await window.picture(); }
        }
        if ($('pause').textContent === 'Repeat') return out; await new Promise(r => setTimeout(r, 50));
      }
    });
    if (seen.length < 2) { errors.push(`${name}: ${seen.length} new lines, or the cases of the tile before are gone`); return; }
    if (out) await p.screenshot({ path: path.join(out, `list-${name}.png`) });
    // down to the oldest case: scrolled into view and tapped, it stays in view and is the one that is marked
    const last = p.locator('#lines li').filter({ has: p.locator('button') }).last(); await last.scrollIntoViewIfNeeded(); await last.locator('button').click(); await p.waitForTimeout(300);
    const back = await p.evaluate(() => { const l = [...document.querySelectorAll('#lines li:has(button)')].pop(), r = l.getBoundingClientRect(), b = document.querySelector('#lines').getBoundingClientRect(); return r.top >= b.top - 1 && r.bottom <= b.bottom + 1 && l.classList.contains('now'); });
    if (!back) errors.push(`${name}: the oldest case, tapped, is not in view`);
    await p.click('#next'); await p.waitForTimeout(300);
    const move = await p.evaluate(() => { const l = document.querySelector('#lines li'), r = l && l.getBoundingClientRect(); return l && /fits$/.test(l.textContent) && r.bottom <= document.querySelector('#bar').getBoundingClientRect().top + 1 && r.top >= document.querySelector('#cube').getBoundingClientRect().bottom - 1; });
    if (!move && width < 800) errors.push(`${name}: the case that fits is not seen during the moves`);
    if (out) await p.screenshot({ path: path.join(out, `list-${name}-move.png`) });
    console.log(name, seen.map(s => `${s.text.slice(0, 11)} ${s.ok ? 'seen' : 'NOT SEEN'}`).join(', '), '| room', seen[0].room, 'px, cube', seen[0].cube, 'px');
    seen.forEach(s => { if (!s.ok) errors.push(`${name}: not seen: ${s.text}`); if (!s.kept) errors.push(`${name}: older lines are gone at ${s.text}`); if (!s.cubeSeen) errors.push(`${name}: the cube is off the screen`); });
  }));
  await b.close(); server.close();
  console.log(errors.length ? 'ERRORS\n' + errors.join('\n') : 'no errors'); process.exit(errors.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
