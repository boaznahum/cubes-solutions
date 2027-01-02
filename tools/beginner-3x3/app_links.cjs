// The links from the guide's pictures into the app (#219), on a phone: does each open the app at a step, and which one?   NODE_PATH=$(npm root -g) node tools/beginner-3x3/app_links.cjs OUT
// Another guide: its folder after OUT, for example 2x2. OUT gets a picture of each page of the app that opens, guide-N.png of each picture of the guide with links, and links.txt. Also: high enough for a finger, not printed, and the reader's way (Beginner) is the same afterwards.
// Four pages at a time, under a minute. The cases themselves: app_examples.mjs; the addresses without a browser: apps/beginner-3x3/test/link.mjs.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = path.resolve(__dirname, '../..'), out = process.argv[2], guide = process.argv[3] || 'beginner-3x3';
const TYPE = { '.js': 'text/javascript', '.mjs': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.css': 'text/css', '.svg': 'image/svg+xml' };
const serve = (q, r) => {
  const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html'));
  if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': TYPE[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
};
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const s = http.createServer(serve); await new Promise(r => s.listen(0, r));
  const at = `http://localhost:${s.address().port}/`, b = await chromium.launch(), bad = [], lines = [], phone = { viewport: { width: 390, height: 664 }, hasTouch: true, isMobile: true };
  const g = await b.newPage(phone); await g.goto(at + `guides/${guide}/`);
  const links = await g.$$eval('.inapp a', l => l.map(a => ({ text: a.textContent, href: a.href, high: a.getBoundingClientRect().height })));
  for (const l of links) if (l.high < 40) bad.push(`too low for a finger: ${l.text}`);
  const figs = await g.$$('figure:has(.inapp)');
  for (const [i, f] of figs.entries()) await f.screenshot({ path: path.join(out, `guide-${String(i).padStart(2, '0')}.png`) });
  await g.emulateMedia({ media: 'print' });
  if (await g.$$eval('.inapp, .inapp-note', l => l.some(a => a.getClientRects().length))) bad.push('the links are printed');
  const todo = links.map((l, i) => ({ ...l, i }));
  const worker = async () => {
    for (let l; (l = todo.shift());) {
      const c = await b.newContext(phone), p = await c.newPage(); await p.goto(l.href);
      try { await p.waitForFunction(() => !document.getElementById('guide').hidden, null, { timeout: 20000 }); await p.waitForTimeout(1500); } catch { bad.push(`${l.href} opens no page`); await c.close(); continue; }
      await p.screenshot({ path: path.join(out, `app-${String(l.i).padStart(2, '0')}.png`) });
      const text = await p.evaluate(() => document.getElementById('guide').innerText.replace(/\s+/g, ' ').slice(0, 160));
      const way = async () => { const w = await p.getAttribute('[data-way][aria-pressed=true]', 'data-way'); return { learn: 'beginner', quick: 'advanced' }[w] || w; }, asked = /way=advanced/.test(l.href) ? 'advanced' : 'beginner';
      if (await way() !== asked) bad.push(`${l.text}: opens in ${await way()}, not in ${asked}`);
      await p.evaluate(() => document.getElementById('choose').click()); await p.waitForSelector('#list button');      // the reader's next cube, from the list
      await p.evaluate(() => document.querySelector('#list button').click()); await p.waitForFunction(() => !document.getElementById('guide').hidden); await p.waitForTimeout(300);
      if (await way() !== 'beginner') bad.push(`${l.text} (${l.href.replace(/.*#/, '#')}): the app keeps Advanced for the reader's next cube`);
      lines[l.i] = `${l.text} | ${l.href.replace(/.*#/, '#')} | ${text}`; await c.close();
    }
  };
  await Promise.all([1, 2, 3, 4].map(worker));
  const list = lines.filter(Boolean).join('\n'); fs.writeFileSync(path.join(out, 'links.txt'), list + '\n');
  console.log(list + '\n' + (bad.join('\n') || `ok: ${links.length} links`)); await b.close(); s.close(); process.exitCode = +!!bad.length;
})().catch(e => { console.error(e.message.split('\n')[0]); process.exit(1); });
