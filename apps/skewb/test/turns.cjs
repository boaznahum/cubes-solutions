// Is every turn seen, however fast the reader taps Next? A whole ready Skewb in the real page, a tap every so many ms: each turn of its script must be drawn once, to its end, with at least 5 pictures in between.
//   NODE_PATH=$(npm root -g) node test/turns.cjs [ms between taps, 1000] [which ready Skewb, 3] [slow|normal|fast]
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '../../..'), EVERY = +(process.argv[2] || 1000), WHICH = +(process.argv[3] || 3), PACE = process.argv[4] || 'normal', TYPE = { '.js': 'text/javascript', '.html': 'text/html', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml' };
const server = http.createServer((q, a) => { let f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; fs.readFile(f, (e, d) => {
  if (!e && f.endsWith('src/draw.js')) d = d.toString().replace('async play(', "async play(...a) { const one = { moves: a[1].join(' '), pictures: 0 }; (window.turns ||= []).push(one); window.one = one; one.whole = await this.play0(...a); return one.whole; }\n  async play0(").replace('this.last = [cube, marks, turning];', '$& if (turning && turning.f > 0 && turning.f < 1 && window.one) window.one.pictures++;');
  a.writeHead(e ? 404 : 200, { 'content-type': TYPE[path.extname(f)] || 'text/plain' }); a.end(e ? '' : d); }); }).listen(0, async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 390, height: 760 } }); let bad = 0; p.setDefaultTimeout(9000); p.on('pageerror', e => { bad++; console.log('WRONG', e.message); });
  await p.goto(`http://localhost:${server.address().port}/apps/skewb/`); await p.click('#choose'); await p.click(`.pick:nth-child(${WHICH})`); await p.waitForSelector('#guide:not([hidden])'); await p.click(`[data-pace=${PACE}]`);
  const must = await p.evaluate(async n => { const load = f => import(new URL('src/' + f, location.href).href), [{ script }, { readPage }, { ready }] = await Promise.all(['guide.js', 'page.js', 'bank.js'].map(load)); const { cases } = readPage(await (await fetch('../../guides/skewb/index.html')).text()), list = await (await fetch('cubes.json')).json(); return script(ready(list[n - 1]), cases, 'beginner', { from: 'bank' }).flatMap(s => s.turn).join(' '); }, WHICH);
  const from = Date.now(); let taps = 0; while (Date.now() - from < 100000 && !(await p.evaluate(() => document.getElementById('next').disabled))) { await p.evaluate(() => document.getElementById('next').click()); taps++; await p.waitForTimeout(EVERY); }
  const t = (await p.evaluate(() => window.turns)).filter(x => x.moves !== 'y2 y2'), seen = t.filter(x => x.whole).map(x => x.moves).join(' '), few = Math.min(...t.map(x => x.pictures));
  if (seen !== must) { bad++; console.log(`WRONG the turns that were seen to their end:\n  ${seen}\nmust be\n  ${must}`); }
  if (few < 5) { bad++; console.log(`WRONG a turn with only ${few} pictures`); }
  if (t.some(x => !x.whole)) { bad++; console.log(`WRONG ${t.filter(x => !x.whole).length} turns were cut off`); }
  console.log(`${bad ? 'WRONG' : 'ok   '} a tap every ${EVERY} ms: ${taps} taps, ${must.split(' ').length} turns, ${t.filter(x => x.whole).length} seen whole, at least ${few} pictures in each, ${Math.round((Date.now() - from) / 1000)} s`);
  await b.close(); server.close(); process.exit(bad ? 1 : 0);
});
