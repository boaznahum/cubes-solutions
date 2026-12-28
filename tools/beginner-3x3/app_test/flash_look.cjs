// The outline that a sentence speaks of flashes until the sentence is over, and only then: times, and pictures of it.   NODE_PATH=$(npm root -g) node tools/beginner-3x3/app_test/flash_look.cjs FOLDER OUTDIR     FOLDER: from build/preview.py
const http = require('http'), fs = require('fs'), path = require('path'), { chromium } = require('playwright'), [root, out] = process.argv.slice(2).map(p => path.resolve(p));
const TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json' }; fs.mkdirSync(out, { recursive: true });
(async () => {
  const server = http.createServer((q, a) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, d) => { a.writeHead(e ? 404 : 200, { 'content-type': TYPE[f.split('.').pop()] || 'text/plain' }); a.end(d); }); }).listen(0);
  const browser = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] }); let bad = 0; const ok = (is, t) => { console.log(`${is ? 'ok' : 'WRONG'}: ${t}`); if (!is) bad++; };
  const run = async (name, skips, seconds, reducedMotion = 'no-preference') => {
    const p = await (await browser.newContext({ viewport: { width: 390, height: 780 }, deviceScaleFactor: 2, reducedMotion })).newPage(); p.on('pageerror', e => ok(false, name + ' error: ' + e.message));
    await p.goto(`http://localhost:${server.address().port}/`); await p.click('#choose'); await p.waitForSelector('#list button');
    await p.evaluate(async () => { const { Drawing } = await import('/src/draw.js'), old = Drawing.prototype.show, sub = document.getElementById('subtitle'); window.log = [];
      Drawing.prototype.show = function (c, m = [], t) { if (!this.small) window.log.push([Math.round(performance.now()), sub.textContent, m.map(x => [x.colour, +(x.alpha ?? 1).toFixed(2)])]); return old.call(this, c, m, t); };
      new MutationObserver(() => window.log.push([Math.round(performance.now()), sub.textContent, null])).observe(sub, { childList: true, characterData: true, subtree: true }); });
    await p.locator('#list button').nth(6).click(); await p.waitForSelector('#guide:not([hidden])');
    for (let k = 0; k < skips; k++) { await p.waitForTimeout(150); await p.click('#skip'); }
    const end = Date.now() + seconds * 1000, shot = new Set();
    while (Date.now() < end) {
      const s = await p.locator('#subtitle').textContent().catch(() => '');
      if (/highlighted/.test(s) && !shot.has(s)) { shot.add(s); await p.waitForTimeout(1300); for (let i = 0; i < 2; i++) { await p.screenshot({ timeout: 5000, path: path.join(out, `${name}-${shot.size}-${i}.png`) }); await p.waitForTimeout(250); } }
      if (await p.evaluate(() => (document.getElementById('pause').getAttribute('aria-label') + document.getElementById('pause').textContent).includes('Repeat'))) await p.click('#next');
      await p.waitForTimeout(80);
    }
    const log = await p.evaluate(() => window.log), said = log.map((l, i) => [i, l]).filter(([, l]) => !l[2]);
    // once down and up in another sentence is no flash: old outlines go while new ones come
    said.forEach(([i, l], k) => { if (!l[1]) return; const next = said[k + 1]; if (!next) return; const rows = log.slice(i + 1, next[0]).filter(r => r[2]), want = { pink: 'orange', cyan: 'cyan' }[/highlighted in (pink|cyan)/.exec(l[1])?.[1]], last = c => { const a = rows.map(r => [r[0], r[2].find(m => m[0] === c)?.[1]]).filter(r => r[1] !== undefined); let turns = 0; for (let j = 2; j < a.length; j++) if (a[j - 1][1] < a[j - 2][1] && a[j - 1][1] <= a[j][1] && a[j - 1][1] < .4) turns++; return turns; };
      const f = { orange: last('orange'), cyan: last('cyan') }, other = want === 'orange' ? 'cyan' : 'orange';
      if (want) { const end = rows.at(-1); const still = !end || end[2].every(m => m[1] === 1); ok((reducedMotion === 'reduce' ? !f[want] : f[want] > 0) && !f[other] && still, `${name}: ${want} flashed ${f[want]} times, ${other} ${f[other]}, still at the end: ${still}, sentence ${next[1][0] - l[0]} ms: ${l[1]}`); }
      else if (f.orange > 1 || f.cyan > 1) ok(false, `${name}: flashes in ${l[1]}`); });
    if (!said.some(([, l]) => /highlighted/.test(l[1]))) console.log(name, JSON.stringify(said.map(([, l]) => l[1])));
    if (!said.some(([, l]) => /highlighted/.test(l[1]))) ok(false, name + ': no such sentence came');
  };
  await Promise.all([run('cross', 0, 48), run('corners', 1, 40), run('places', 5, 40), run('calm', 1, 25, 'reduce')]);
  await browser.close(); server.close(); console.log(bad ? bad + ' wrong' : 'all right'); process.exit(bad ? 1 : 0);
})();
