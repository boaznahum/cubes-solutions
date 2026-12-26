// Only the recorded voice, never the phone's own (Boaz, 2026-12-25).   NODE_PATH=$(npm root -g) node test/one_voice.cjs [OUTDIR]
// The list of the clips comes late, at the third try, never, or a clip is missing: what is said, and does the guide go on?   (from the beginner 3x3 app)
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = path.join(__dirname, '../../..'), out = process.argv[2];
const TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json' }, wav = (() => { const n = 1200, b = Buffer.alloc(44 + n * 2); b.write('RIFF', 0); b.writeUInt32LE(36 + n * 2, 4); b.write('WAVEfmt ', 8); b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(1, 22); b.writeUInt32LE(8000, 24); b.writeUInt32LE(16000, 28); b.writeUInt16LE(2, 32); b.writeUInt16LE(16, 34); b.write('data', 36); b.writeUInt32LE(n * 2, 40); return b; })();
const server = http.createServer((q, r) => { let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream' }); r.end(fs.readFileSync(f)); });
server.listen(0, async () => {
  const b = await chromium.launch(), index = JSON.parse(fs.readFileSync(path.join(__dirname, '../voice/index.json'))); let bad = 0;
  const ok = (how, is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${how}: ${what}`); if (!is) bad++; };
  const src = fs.readdirSync(path.join(__dirname, '../src')).filter(f => /speechSynth|SpeechSynth|phone\(/.test(fs.readFileSync(path.join(__dirname, '../src', f), 'utf8'))); ok('the code', !src.length, `no word of the phone's voice ${src}`);
  await Promise.all(['late', 'third try', 'never', 'some missing', 'sound off'].map(async how => { try {
    const p = await (await b.newContext(devices['iPhone 13'])).newPage(); let tries = 0, looked; const seen = new Promise(x => { looked = x; }); p.on('pageerror', e => ok(how, false, e.message));
    await p.addInitScript(() => { window.phone = 0; window.clips = 0; window.said = []; if (window.speechSynthesis) speechSynthesis.speak = () => { window.phone++; }; const play = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { if (/m4a$/.test(this.src)) window.clips++; return play.call(this); };
      document.addEventListener('DOMContentLoaded', () => new MutationObserver(() => window.said.push([document.querySelector('#subtitle').textContent, window.clips])).observe(document.querySelector('#subtitle'), { childList: true, characterData: true, subtree: true })); });
    await p.route('**/voice/*.m4a', r => r.fulfill({ contentType: 'audio/wav', body: wav }));
    await p.route('**/voice/index.json', async r => { tries++; if (how === 'never' || how === 'sound off' || how === 'third try' && tries < 3) return r.abort(); if (how === 'late') await seen;      /* the list comes only after the test has looked, also on a busy computer */ r.fulfill({ json: how === 'some missing' ? Object.fromEntries(Object.entries(index).filter((_, i) => i % 2)) : index }).catch(() => {}); });
    await p.goto(`http://localhost:${server.address().port}/apps/bandaged-5x5-step2/`); await p.click('#choose'); await p.waitForSelector('#list button'); await p.locator('#list button').nth(1).click(); if (how === 'sound off') await p.click('#sound'); await p.waitForTimeout(1200);
    const now = await p.textContent('#subtitle');
    if (how === 'some missing' || how === 'sound off') ok(how, !/loading/.test(now), `no waiting: "${now}"`); else { ok(how, /loading/.test(now), `after 1.2 s: "${now}"`); if (out && how === 'late') await p.screenshot({ path: path.join(out, 'voice-loading.png') }); }
    looked();
    for (let k = 0; k < 2; k++) { await p.waitForFunction(() => !document.querySelector('#next').disabled, null, { timeout: 45000 }); await p.click('#next'); }
    const { phone, clips, said } = await p.evaluate(() => ({ phone: window.phone, clips: window.clips, said: window.said })), first = said.map(s => s[0]).filter(s => s && !/loading/.test(s))[0];
    ok(how, !phone, `the phone's own voice spoke ${phone} times`); ok(how, how === 'never' || how === 'sound off' ? !clips : clips > 1, `${clips} clips played, and the guide went on`); ok(how, first === 'This is the cube you chose.', `the first sentence is not lost: "${first}"`);
    if (how === 'never' || how === 'third try') ok(how, tries === 3, `the list was asked for ${tries} times`);
  } catch (e) { ok(how, false, e.message); } }));
  await b.close(); server.close(); process.exit(bad ? 1 : 0);
});
