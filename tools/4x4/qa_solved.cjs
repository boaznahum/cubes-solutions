// The "Solved!" page of the 4x4 app, right after >> and when it stands still: does the Auto box cover the bottom face there?
// Run:  node tools/4x4/qa_solved.cjs OUT_FOLDER [ROOT] [CUBE]        writes solved-SIZE-MILLISECONDS.png; the same picture twice at the end: it stands still
const http = require('http'), fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const out = process.argv[2], ROOT = path.resolve(process.argv[3] || path.join(__dirname, '../..')), cube = process.argv[4] || 'd06';
const TYPE = { html: 'text/html', js: 'text/javascript', json: 'application/json', css: 'text/css', svg: 'image/svg+xml' };
const server = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split(/[?#]/)[0]).replace(/\/$/, '/index.html'));
  fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream' }); r.end(d); }); });
server.listen(0, async () => {
  const b = await chromium.launch(), at = `http://localhost:${server.address().port}/apps/4x4/#ready=${cube}&way=beginner&step=3.4`;
  await Promise.all([[390, 844], [360, 740], [320, 568]].map(async ([width, height]) => {
    const p = await b.newPage({ viewport: { width, height } }); await p.goto(at); await p.waitForFunction(() => document.getElementById('subtitle').textContent);
    for (let n = 0; n < 600 && (await p.textContent('#title')) !== 'Solved!'; n++) { await p.evaluate(() => { const s = document.getElementById('skip'); if (!s.disabled) s.click(); }); await p.waitForTimeout(40); }
    const title = await p.textContent('#title'), shots = []; let was = 0;
    for (const ms of [0, 500, 1000, 2000, 5000, 7000]) { await p.waitForTimeout(ms - was); was = ms; shots.push(await p.screenshot({ path: path.join(out, `solved-${width}-${ms}.png`) })); }
    console.log(width, title, 'stands still at the end:', shots[4].equals(shots[5]), '; the same as at the start:', shots[0].equals(shots[5]));
  }));
  await b.close(); server.close();
});
