// The drawing at work: a whole solution is played turn by turn and ends as the barrel does, stop() breaks a turn off, a tap finds its piece.   NODE_PATH=$(npm root -g) node test/play.cjs
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), assert = require('assert');
const ROOT = path.resolve(__dirname, '../../..'), TYPE = { '.html': 'text/html', '.js': 'text/javascript' };
const server = http.createServer((q, r) => { const f = q.url.split(/[?#]/)[0]; fs.readFile(path.join(ROOT, f), (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': TYPE[path.extname(f)] || 'text/plain' }); r.end(d); }); });
server.listen(0, async () => {
  const browser = await chromium.launch(), page = await browser.newPage(), faults = []; page.on('pageerror', e => faults.push(e.message));
  await page.goto(`http://localhost:${server.address().port}/apps/redi-barrel/test/turns.html#sides`); await page.waitForFunction('window.ready');
  const r = await page.evaluate(async () => {
    const [{ Barrel }, { Drawing }, { solve }, { RECIPES }, { scramble }] = await Promise.all(['barrel', 'draw', 'engine', 'recipe', 'bank'].map(f => import(`../src/${f}.js`)));
    const c = document.querySelector('canvas'), d = new Drawing(c), turns = []; let b = scramble(), ended = true, same = true; d.rate = 40;
    for (const a of solve(b, RECIPES)) { const m = `${a.hold} ${a.moves}`; ended = await d.play(b, m, [{ at: 'UF', colour: 'orange' }]) && ended; b = b.copy().turn(m); same = same && d.last[0].key === b.key; turns.push(m); }
    d.show(new Barrel()); const w = c.clientWidth, h = c.clientHeight, taps = [[.5, .4], [.35, .6], [.5, .75], [.01, .01]].map(([x, y]) => d.pieceAt(w * x, h * y)?.piece ?? null);
    d.rate = 1; const late = d.play(b, 'R'); d.stop(); return { ended, same, solved: b.solved(), taps, stopped: await late === false, things: turns.length };
  });
  await browser.close(); server.close(); console.log(JSON.stringify(r)); assert.deepEqual(faults, []); assert.deepEqual({ ...r, things: 0 }, { ended: true, same: true, solved: true, taps: ['UF', 'FL', 'DF', null], stopped: true, things: 0 }); console.log('ok  the drawing plays a whole solution');
});
