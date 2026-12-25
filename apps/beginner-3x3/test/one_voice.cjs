// Only the recorded voice, never the phone's own (Boaz, 2026-12-25).   NODE_PATH=$(npm root -g) node test/one_voice.cjs
// The list of the clips comes late, comes never, or a clip is missing: what is said, and does the guide go on?
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = path.join(__dirname, '../../..');
const TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json' }, wav = (() => { const n = 1200, b = Buffer.alloc(44 + n * 2); b.write('RIFF', 0); b.writeUInt32LE(36 + n * 2, 4); b.write('WAVEfmt ', 8); b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(1, 22); b.writeUInt32LE(8000, 24); b.writeUInt32LE(16000, 28); b.writeUInt16LE(2, 32); b.writeUInt16LE(16, 34); b.write('data', 36); b.writeUInt32LE(n * 2, 40); return b; })();
const server = http.createServer((q, r) => { let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream' }); r.end(fs.readFileSync(f)); });
server.listen(0, async () => {
  const b = await chromium.launch(), index = JSON.parse(fs.readFileSync(path.join(__dirname, '../voice/index.json'))); let bad = 0;
  await Promise.all(['late', 'never', 'some missing'].map(async how => {
    const p = await (await b.newContext(devices['iPhone 13'])).newPage(), ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${how}: ${what}`); if (!is) bad++; };
    await p.addInitScript(() => { window.phone = 0; window.clips = 0; if (window.speechSynthesis) speechSynthesis.speak = () => { window.phone++; }; const play = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { if (/m4a$/.test(this.src)) window.clips++; return play.call(this); }; });
    await p.route('**/voice/*.m4a', r => r.fulfill({ contentType: 'audio/wav', body: wav }));
    await p.route('**/voice/index.json', async r => { if (how === 'never') return r.abort(); if (how === 'late') await new Promise(x => setTimeout(x, 5000)); r.fulfill({ json: how === 'some missing' ? Object.fromEntries(Object.entries(index).filter((_, i) => i % 2)) : index }).catch(() => {}); });
    await p.goto(`http://localhost:${server.address().port}/apps/beginner-3x3/`); await p.click('#choose'); await p.waitForSelector('#list button'); await p.locator('#list button').nth(5).click(); await p.waitForTimeout(1500);
    if (how !== 'some missing') ok(/loading/.test(await p.textContent('#subtitle')), 'the page says that the voice is loading');
    for (let k = 0; k < 3; k++) { await p.waitForFunction(() => !document.querySelector('#next').disabled, null, { timeout: 45000 }); await p.click('#next'); }
    const { phone, clips } = await p.evaluate(() => ({ phone: window.phone, clips: window.clips }));
    ok(!phone, `the phone's own voice spoke ${phone} times`); ok(how === 'never' ? !clips : clips > 1, `${clips} clips played, and the guide went on`);
  }));
  await b.close(); server.close(); process.exit(bad ? 1 : 0);
});
