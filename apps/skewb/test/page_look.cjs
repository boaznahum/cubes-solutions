// The app in a browser, on a phone's size: it opens, starts a ready Skewb and a scramble, and is guided to the end. Pictures of the screens.   node test/page_look.cjs OUTDIR [width height] [he]
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '../../..'), OUT = process.argv[2], W = +(process.argv[3] || 390), H = +(process.argv[4] || 760), HE = process.argv[5] === 'he', TYPE = { '.js': 'text/javascript', '.html': 'text/html', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png' };
const server = http.createServer((q, a) => { let f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; fs.readFile(f, (e, d) => { if (f.endsWith('src/pace.js')) d = d.toString().replace(/(turn|wholeTurn|halfTurn|afterTurn): \d+/g, '$1: 40');      /* Next plays every turn first: short ones here */ a.writeHead(e ? 404 : 200, { 'content-type': TYPE[path.extname(f)] || 'text/plain' }); a.end(e ? '' : d); }); }).listen(0, async () => {
  let bad = 0; const wrong = t => { bad++; console.log('WRONG', t); };
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 2 }), n = { k: 0 }; p.setDefaultTimeout(9000);
  p.on('pageerror', e => wrong(e.message)); p.on('console', m => m.type() === 'error' && wrong(m.text())); p.on('response', r => r.status() >= 400 && wrong(r.status() + ' ' + r.url()));
  const shot = async name => { await p.screenshot({ path: `${OUT}/${String(++n.k).padStart(2, '0')}-${name}.png` }); const over = await p.evaluate(() => [document.documentElement.scrollWidth, innerWidth]); if (over[0] > over[1]) wrong(`${name}: wider than the phone: ${over}`); };
  await p.goto(`http://localhost:${server.address().port}/apps/skewb/`); await p.waitForFunction(() => document.getElementById('version').textContent);
  if (HE) { await p.click('#lang'); } await shot('first');
  await p.click('#choose'); await p.waitForSelector('.pick'); await shot('ready'); await p.click('#bankBack');
  await p.click('#scramble'); await shot('scramble'); await p.click('#mixBack');
  await p.click('#choose'); await p.click('.pick:nth-child(6)'); await p.waitForTimeout(1200); await shot('start');
  // ">>" runs to the next sub-step and stops there; then page after page with Next, which is on at any moment without the voice; a picture of each new title
  await p.click('#fast'); await p.waitForFunction(() => !document.getElementById('fast').classList.contains('on'), null, { timeout: 30000 });
  const seen = new Set(), places = new Set();
  for (let i = 0; i < 260 && !(await p.evaluate(() => document.getElementById('next').disabled)); i++) {
    const title = await p.textContent('#title'), where = await p.textContent('#where'), box = await p.evaluate(() => { const r = document.getElementById('cube').getBoundingClientRect(); return [r.x, r.y, r.width].map(Math.round).join(); }); places.add(box);
    const key = where.slice(0, 12) + title; if (!seen.has(key)) { seen.add(key); await p.waitForTimeout(900); await shot('guide'); }
    await p.evaluate(() => document.getElementById('next').click()); await p.waitForTimeout(110);
  }
  if (places.size > 1) wrong('the Skewb changed its place: ' + [...places].join(' | '));
  await p.waitForTimeout(3500); await shot('solved'); if (!/solved|פתור/i.test(await p.textContent('#title'))) wrong('not at the end: ' + await p.textContent('#title'));
  await p.click('#lostBtn'); await shot('lost'); await p.click('#lostNo'); await p.click('#lostPhotos'); await p.click('#mine'); await p.waitForSelector('.own'); await shot('mine');
  console.log(bad ? `${bad} wrong` : `all right, ${n.k} pictures`); await b.close(); server.close(); process.exit(bad ? 1 : 0);
});
