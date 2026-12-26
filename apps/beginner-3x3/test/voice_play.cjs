// Do the recorded clips play, one after the other, on the page itself?   node test/voice_play.cjs DIR [he]   (he: in Hebrew. DIR: from build/preview.py, its clips are .mp3; the test browser can't play .m4a)
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), dir = path.resolve(process.argv[2]);
const type = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json', txt: 'text/plain' };
(async () => {
  const server = http.createServer((q, r) => { const f = path.join(dir, q.url.split('?')[0] === '/' ? 'index.html' : q.url.split('?')[0]); if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': type[f.split('.').pop()] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(0), port = await new Promise(r => server.on('listening', () => r(server.address().port)));
  const b = await chromium.launch({ args: ['--autoplay-policy=user-gesture-required'] }), p = await b.newPage({ viewport: { width: 390, height: 664 } });
  await p.addInitScript(() => { window.log = []; window.phone = 0; const s = window.speechSynthesis; if (s) { const f = s.speak.bind(s); s.speak = u => { if (u.text) window.phone++; f(u); }; } const P = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { if (this.src.startsWith('blob:')) { const e = { text: document.querySelector('#subtitle').textContent, t: performance.now() }; window.log.push(e); this.addEventListener('ended', () => { e.secs = e.secs || (performance.now() - e.t) / 1000; e.long = e.long || this.duration; }, { once: true }); } return P.call(this); }; });
  await p.goto(`http://localhost:${port}/`); if (process.argv[3] === 'he') await p.click('#lang'); await p.click('#choose'); await p.waitForSelector('#list button'); await p.locator('#list button').nth(5).click(); await p.waitForSelector('#guide:not([hidden])');
  const t0 = Date.now(); while (Date.now() - t0 < 40000) { if (await p.locator('#next').isEnabled()) await p.click('#next'); await p.waitForTimeout(100); }
  const { log, phone } = await p.evaluate(() => ({ log: window.log, phone: window.phone })), done = log.slice(0, -1), bad = done.filter(e => !e.secs || Math.abs(e.secs - e.long) > 1);
  for (const e of done) console.log(`${e.secs ? e.secs.toFixed(2) : 'NOT PLAYED'}  ${e.text}`);
  console.log(`${done.length} clips, ${bad.length} not played to the end, the phone's own voice ${phone} times`); await b.close(); server.close(); process.exit(bad.length || phone || done.length < 5 ? 1 : 0);
})();
