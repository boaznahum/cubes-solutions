// The trial links of a private copy (build/preview.py) in a browser: each one opens its page, one after the other and also with a fresh address, and the reader's own cube stays in "My cubes".   NODE_PATH=$(npm root -g) node test/link_open.cjs DIR [OUT.png]
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), dir = path.resolve(process.argv[2]), TYPE = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.css': 'text/css' };
(async () => {
  const s = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); if (!f.startsWith(dir) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TYPE[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }); await new Promise(r => s.listen(0, r));
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 390, height: 664 }, hasTouch: true, isMobile: true }), at = `http://localhost:${s.address().port}/`, bad = [], seen = () => p.evaluate(() => ({ title: app.steps[app.at].title, stage: app.steps[app.at].stage, where: document.getElementById('where').textContent, open: !document.getElementById('guide').hidden, way: document.querySelector('[data-way][aria-pressed=true]')?.dataset.way })), ready = () => p.waitForFunction(() => globalThis.app);
  p.on('pageerror', e => bad.push(e.message)); await p.goto(at); await ready(); const links = await p.$$eval('#tryLinks a', l => l.map(a => [a.textContent, a.getAttribute('href')]));
  const some = process.env.ONLY ? links.filter(l => new RegExp(process.env.ONLY).test(l[1])) : links;
  for (const [text, href] of some) {
    await p.goto('about:blank'); await p.goto(at); await ready(); await p.tap(`#tryLinks a:text-is("${text}")`); await p.waitForFunction(() => !document.getElementById('guide').hidden); const a = await seen();
    await p.goto('about:blank'); await p.goto(at + href); await ready(); await p.waitForFunction(() => !document.getElementById('guide').hidden); const c = await seen(); if (JSON.stringify(a) !== JSON.stringify(c)) bad.push(`${href}: tapped ${JSON.stringify(a)}, as an address ${JSON.stringify(c)}`); console.log(href, '->', a.where, '|', a.title, '|', a.way);
    if (process.argv[3]) { const t = Date.now(); await p.waitForFunction(() => !app.busy, null, { timeout: 40000 }); console.log(`played to its end in ${Date.now() - t} ms, without a tap before`); await p.screenshot({ path: process.argv[3] }); }
  }
  await p.goto('about:blank'); await p.goto(at + '#ready=nothing'); await ready(); if (!await p.isVisible('#bank')) bad.push('no such cube: the list is not there');
  console.log(links.length ? '' : 'no links', bad.join('\n') || 'ok'); await b.close(); s.close(); process.exitCode = +(!!bad.length || !links.length);
})().catch(e => { console.error(e.message.split('\n')[0]); process.exit(1); });
