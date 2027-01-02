// Opens the page on a phone size, plays every sound and a made-up recording, and looks for errors. node check.cjs OUTPUT-FOLDER
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), http = require('http'), { turnSound, clicksIn, KINDS, CLICK_AT } = require('./sound.js');
(async () => {
  const to = process.argv[2], wav = d => { const b = Buffer.alloc(44 + d.length * 2); b.write('RIFF'); b.writeUInt32LE(36 + d.length * 2, 4); b.write('WAVEfmt ', 8); b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(1, 22); b.writeUInt32LE(44100, 24); b.writeUInt32LE(88200, 28); b.writeUInt16LE(2, 32); b.writeUInt16LE(16, 34); b.write('data', 36); b.writeUInt32LE(d.length * 2, 40); d.forEach((v, i) => b.writeInt16LE(Math.round(v * 32000), 44 + i * 2)); return b; };
  for (const k in KINDS) for (const ms of [1417, 850, 654, 500, 283]) {
    const d = turnSound(k, ms), i = d.reduce((m, v, j) => Math.abs(v) > Math.abs(d[m]) ? j : m, 0) / 44.1, tail = Math.max(...d.slice(-200).map(Math.abs));
    if (d.some(Number.isNaN) || Math.abs(i - ms * CLICK_AT) > 30 || tail > .02) console.log('BAD', k, ms, i, tail);
    if (ms === 850) fs.writeFileSync(path.join(to, k + '.wav'), wav(d));
  }
  const rec = new Float32Array(44100 * 5); for (let c = 0; c < 4; c++) turnSound('classic', 500, c + 1).forEach((v, i) => { rec[22050 + c * 44100 + i] = v * .5; }); fs.writeFileSync(path.join(to, 'rec.wav'), wav(rec));
  console.log('clicks found, 4 wanted:', clicksIn(rec, 44100).length, '| in silence, 0 wanted:', clicksIn(new Float32Array(44100), 44100).length);
  const srv = http.createServer((q, r) => { const f = path.join(__dirname, q.url === '/' ? 'index.html' : path.basename(q.url)); fs.existsSync(f) ? r.end(fs.readFileSync(f)) : (r.statusCode = 404, r.end()); }).listen(0);
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
  for (const [w, h, scheme] of [[390, 844, 'light'], [320, 640, 'dark'], [844, 390, 'light']]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, colorScheme: scheme }); p.on('pageerror', e => console.log('ERROR', e.message)); p.on('console', m => m.type() === 'error' && !/fonts|ERR_/.test(m.text()) && console.log('console', m.text()));
    await p.goto(`http://localhost:${srv.address().port}/`); console.log(w, 'sideways scroll:', await p.evaluate(() => document.documentElement.scrollWidth - innerWidth));
    if (w === 390) {
      for (const k of Object.keys(KINDS)) { await p.click(`[data-k=${k}]`); await p.waitForTimeout(400); }
      await p.screenshot({ path: path.join(to, 'turning.png') });
      await p.click('#talk'); await p.waitForTimeout(500); await p.click('[data-v="3"]'); await p.waitForTimeout(4200);
      console.log('over by itself:', await p.locator('[data-k][aria-pressed=true]').count() === 0);
      await p.setInputFiles('#file', path.join(to, 'rec.wav')); await p.waitForTimeout(600); console.log(await p.textContent('#said'), await p.locator('[data-k=own][aria-pressed=true]').count());
      fs.writeFileSync(path.join(to, 'bad.txt'), 'x'); await p.setInputFiles('#file', path.join(to, 'bad.txt')); await p.waitForTimeout(300); console.log(await p.textContent('#said')); await p.click('#stop');
    }
    await p.screenshot({ path: path.join(to, `page-${w}.png`), fullPage: w === 390 });
  }
  await b.close(); srv.close();
})();
