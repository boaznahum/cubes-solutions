// The arrows of a whole algorithm: do they come with its sentence, and are they gone when the first turn begins?
//   NODE_PATH=$(npm root -g) node test/arrows.cjs DIR [OUTDIR]       DIR: made by build/preview.py; its first ready cube begins right before the swap
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), [dir, out] = process.argv.slice(2);
const T = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json' };
const server = http.createServer((q, r) => { const u = q.url.split('?')[0], f = path.join(dir, u === '/' ? 'index.html' : u); if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': T[f.split('.').pop()] || 'application/octet-stream' }); r.end(fs.readFileSync(f)); });
server.listen(0, async () => {
  const b = await chromium.launch(), url = `http://localhost:${server.address().port}/`; let bad = 0;
  await Promise.all(['beginner', 'advanced'].map(async way => {
    const p = await (await b.newContext(devices['iPhone 13'])).newPage(), ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${way}: ${what}`); if (!is) bad++; }; p.on('pageerror', e => ok(false, e.message));
    await p.goto(url); await p.evaluate(async () => { const { Drawing } = await import('/src/draw.js'); const show = Drawing.prototype.show; window.log = []; Drawing.prototype.show = function (c, m, turning) { if (!this.small) window.log.push([performance.now(), this.arrows.length, !!turning, document.getElementById('subtitle').textContent]); return show.call(this, c, m, turning); }; });
    await p.click('#choose'); await p.waitForSelector('#list button'); await p.locator('#list button').first().click(); await p.waitForSelector('#guide:not([hidden])'); await p.click(`[data-way=${way}]`);
    for (let k = 0; k < 900; k++) { const t = await p.textContent('#subtitle'); if (/^This is the swap/.test(t)) break; if (!(await p.locator('#next').isDisabled())) await p.click('#next'); await p.waitForTimeout(60); }
    await p.waitForTimeout(1300); if (out) await p.screenshot({ path: path.join(out, `swap-${way}.png`) });
    await p.waitForFunction(() => window.log.some((x, i) => x[2] && window.log.slice(0, i).some(y => y[1] === 2)), null, { timeout: 40000 });
    const log = await p.evaluate(() => window.log), come = log.find(x => x[1]), words = log.filter(x => x[1]).pop()[3], turn = log.find(x => x[2] && x[0] > come[0]);
    ok(come && come[1] === 2 && /^(This is the swap|Here are its moves|The moves)/.test(words), `two arrows, with: ${words}`); ok(!turn[1] && log.every(x => !x[2] || !x[1]), `gone when the first turn begins, after ${((turn[0] - come[0]) / 1000).toFixed(1)} s`);
  }));
  await b.close(); server.close(); process.exit(bad ? 1 : 0);
});
