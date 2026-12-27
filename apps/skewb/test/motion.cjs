// Does the picture move during a turn, or jump? As a reader sees it who taps Next every so many ms. For each app: how many turns were drawn from their start to their end, and the time between two pictures in a turn.
//   NODE_PATH=$(npm root -g) node test/motion.cjs [skewb|beginner-3x3] [ms between taps] [sharpness of the screen, 3 on a phone] [the processor so many times slower] [noshadow]
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '../../..'), APP = process.argv[2] || 'skewb', EVERY = +(process.argv[3] || 4000), SHARP = +(process.argv[4] || 1), SLOW = +(process.argv[5] || 1), NO = process.argv[6] === 'noshadow', TYPE = { '.js': 'text/javascript', '.html': 'text/html', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml' };
const server = http.createServer((q, a) => { let f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; fs.readFile(f, (e, d) => {
  if (!e && f.endsWith('src/draw.js')) { let s = d.toString(); s = s.replace('async play(', 'async play(...a) { const t = window.turns = window.turns || [], one = { asked: a[1].length, frames: [] }; t.push(one); window.one = one; one.whole = await this.play0(...a); one.over = true; return one.whole; }\n  async play0(').replace("this.last = [cube, marks, turning];", "this.last = [cube, marks, turning]; if (turning && window.one) window.one.frames.push(performance.now());"); if (NO) s = s.replace(/if \(alpha === 1\) g\.shadowColor = '#000';/, ''); d = s; }
  a.writeHead(e ? 404 : 200, { 'content-type': TYPE[path.extname(f)] || 'text/plain' }); a.end(e ? '' : d); }); }).listen(0, async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 390, height: 760 }, deviceScaleFactor: SHARP }); p.setDefaultTimeout(9000);
  await p.goto(`http://localhost:${server.address().port}/apps/${APP}/`); await p.click('#choose'); await p.click('.pick:nth-child(5)'); await p.waitForSelector('#guide:not([hidden])');
  if (await p.isVisible('#sound')) await p.click('#sound');
  if (SLOW > 1) await (await p.context().newCDPSession(p)).send('Emulation.setCPUThrottlingRate', { rate: SLOW });
  const from = Date.now(); let taps = 0, pages = new Set(); while (Date.now() - from < 30000) { await p.evaluate(() => document.getElementById('next').click()); taps++; await p.waitForTimeout(EVERY); }
  const r = await p.evaluate(() => { const t = window.turns || [], gaps = t.flatMap(x => x.frames.slice(1).map((v, i) => v - x.frames[i])).sort((a, b) => a - b); return { begun: t.length, whole: t.filter(x => x.whole).length, middle: Math.round(gaps[gaps.length >> 1] || 0), worst: Math.round(gaps[Math.floor(gaps.length * .95)] || 0), pictures: Math.round(t.reduce((s, x) => s + x.frames.length, 0) / (t.length || 1)) }; });
  console.log(`${APP}${NO ? ', no shadow' : ''}, a tap every ${EVERY} ms, sharpness ${SHARP}, ${SLOW} x slower: ${taps} taps, ${r.begun} turns begun, ${r.whole} seen whole; ${r.pictures} pictures a turn, ${r.middle} ms between two (95%: ${r.worst})`);
  await b.close(); server.close();
});
