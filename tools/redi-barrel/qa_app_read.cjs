// Lines 12 and 13 (#328 #329): a reader in the app: Scramble, Start, Next to the end, on a fast clock. Prints what was seen on each page; the last must be "Solved!". All sentences, turn by turn: qa_app_words.py.
//   NODE_PATH=$(npm root -g) node tools/redi-barrel/qa_app_read.cjs [BARRELS] [beginner|advanced] [DIR for pictures of each page of the first barrel]
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), ROOT = path.resolve(__dirname, '../..');
const TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.json': 'application/json', '.woff2': 'font/woff2' };
const [n = 1, way = '', dir = ''] = process.argv.slice(2);
const server = http.createServer((q, r) => { let f = path.join(ROOT, decodeURIComponent(q.url.split(/[?#]/)[0])); if (f.endsWith('/')) f += 'index.html'; fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': TYPE[path.extname(f)] || 'text/plain' }); r.end(d); }); });
server.listen(0, async () => {
  const browser = await chromium.launch(), one = async k => {
    const page = await (await browser.newContext({ viewport: { width: 390, height: 664 } })).newPage(), faults = []; page.on('pageerror', e => faults.push(e.message)); await page.clock.install();
    await page.goto(`http://localhost:${server.address().port}/apps/redi-barrel/`); await page.click('#scramble');
    const scramble = await page.$$eval('#mixMoves > *', l => l.map(e => e.innerText.trim())); await page.click('#mixGo'); await page.waitForSelector('#next');
    if (way === 'advanced') await page.getByText('Advanced', { exact: true }).click();
    const pages = [], look = () => page.evaluate(() => ({ where: document.querySelector('#where').innerText, title: document.querySelector('#title').innerText.replace(/\s+/g, ' ').trim(), text: document.querySelector('#subtitle').innerText.replace(/\s+/g, ' ').trim(), off: document.querySelector('#next').disabled }));
    if (await page.getByText('Skip intro').isVisible().catch(() => false)) await page.getByText('Skip intro').click();
    for (let i = 0; i < 90; i++) {
      let p = null, same = 0; const said = [];                       // the page's time runs fast until nothing new is said
      for (let t = 0; t < 40 && same < 5; t++) { await page.clock.fastForward(900); const q = await look(); same = p && q.text === p.text && q.title === p.title ? same + 1 : 0; p = q; if (said[said.length - 1] !== q.text) said.push(q.text); }
      pages.push({ where: p.where, title: p.title, said });
      if (dir && !k) await page.screenshot({ path: path.join(dir, String(i).padStart(3, '0') + '.png') });
      if (p.off || /^Solved/.test(p.title)) break; await page.click('#next');
    }
    return { scramble, pages, faults };
  };
  const all = []; for (let i = 0; i < +n; i += 4) all.push(...await Promise.all([...Array(Math.min(4, n - i))].map((_, j) => one(i + j))));
  await browser.close(); server.close(); console.log(JSON.stringify(all));
});
