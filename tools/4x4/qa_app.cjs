// The QA's look at the 4x4 app in a browser (#351), beside the app's own test/screen.cjs.
// Run:  node tools/4x4/qa_app.cjs OUT_FOLDER [ROOT] [COUNT]        (ROOT: another checkout; COUNT scrambles per size, 8; some seconds)
// 1. Scramble: every move that is written must be wholly on the screen (the words themselves are measured, not their box).
// 2. mix.json: the moves and a picture, mix.png, to hold against qa_mix.py: what these moves give on the QA's own cube.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const out = process.argv[2], ROOT = path.resolve(process.argv[3] || path.join(__dirname, '../..')), count = +(process.argv[4] || 8), bad = [];
const TYPE = { html: 'text/html', js: 'text/javascript', json: 'application/json', css: 'text/css', svg: 'image/svg+xml', png: 'image/png' };
const server = http.createServer((q, r) => { let f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith(path.sep)) f += 'index.html';
  fs.readFile(f, (e, b) => { r.writeHead(e ? 404 : 200, { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream' }); r.end(b); }); });
(async () => {
  await new Promise(r => server.listen(0, r)); const at = `http://localhost:${server.address().port}/apps/4x4/`, b = await chromium.launch();
  await Promise.all([[390, 844], [360, 740], [320, 568]].flatMap(([width, height]) => ['en', 'he'].map(async lang => {
    const c = await b.newContext({ viewport: { width, height }, deviceScaleFactor: 2 }); await c.addInitScript(l => localStorage.setItem('4x4-lang', l), lang);
    const p = await c.newPage(); p.on('pageerror', e => bad.push(`${width} ${lang}: ${e.message}`)); await p.goto(at); await p.click('#scramble'); let cut = 0, worst = 0;
    for (let n = 0; n < count; n++) {
      if (n) await p.click('#mixNew');
      await p.waitForTimeout(250); await p.waitForFunction(() => document.getElementById('mixMoves').textContent.trim());
      const over = await p.evaluate(() => { const w = document.createTreeWalker(document.getElementById('mixMoves'), 4); let most = 0;
        for (let t; (t = w.nextNode());) { const r = document.createRange(); r.selectNodeContents(t); for (const q of r.getClientRects()) most = Math.max(most, q.right - innerWidth, -q.left); } return most; });
      if (over > 0) { cut++; worst = Math.max(worst, over); if (width === 390 && lang === 'en' && cut === 1) await p.screenshot({ path: path.join(out, 'mix-cut.png') }); }
    }
    if (cut) bad.push(`${width} ${lang}: in ${cut} of ${count} scrambles moves stick out of the screen, by up to ${Math.round(worst)} points`);
    if (width === 390 && lang === 'en') { await p.screenshot({ path: path.join(out, 'mix.png') }); fs.writeFileSync(path.join(out, 'mix.json'), JSON.stringify(await p.innerText('#mixMoves'))); }
    await c.close();
  })));
  await b.close(); server.close(); bad.sort().forEach(x => console.log('WRONG', x)); console.log(bad.length ? bad.length + ' wrong' : 'all right'); process.exit(bad.length ? 1 : 0);
})();
