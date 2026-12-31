// The voice is off: the text rolls, and the pace can be set (Boaz, issue 95; with the voice: auto.cjs, #212): node test/pace.cjs
const http = require('http'), fs = require('fs'), path = require('path'), { chromium } = require('playwright'), root = path.join(__dirname, '../../..'), own = path.join(__dirname, '..');
const TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json', svg: 'image/svg+xml' };
// every clip is a silent sound of 1.5 seconds; one sentence has none
const n = 12000, wav = Buffer.alloc(44 + n * 2); wav.write('RIFF', 0); wav.writeUInt32LE(36 + n * 2, 4); wav.write('WAVEfmt ', 8); wav.writeUInt32LE(16, 16); wav.writeUInt16LE(1, 20); wav.writeUInt16LE(1, 22); wav.writeUInt32LE(8000, 24); wav.writeUInt32LE(16000, 28); wav.writeUInt16LE(2, 32); wav.writeUInt16LE(16, 34); wav.write('data', 36); wav.writeUInt32LE(n * 2, 40);
const NONE = 'We solve it in three steps.';
(async () => {
  const { PACE, timeFor } = await import('../src/pace.js'), { sentences } = await import('../build/voice_list.mjs'), { CASES } = await import('./solve.mjs'), clips = Object.fromEntries(sentences(CASES).map((t, i) => [t, i + '.m4a']));      // a stand-in for every clip, also before the voice is there
  const server = http.createServer((q, a) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); if (f.endsWith('.m4a')) { a.writeHead(200, { 'content-type': 'audio/wav', 'content-length': wav.length }); a.end(wav); return; } fs.readFile(f, (e, d) => { if (!e && f.endsWith('voice/index.json')) { const l = { ...clips }; delete l[NONE]; d = JSON.stringify(l); } a.writeHead(e ? 404 : 200, { 'content-type': TYPE[f.split('.').pop()] || 'text/plain' }); a.end(d); }); }).listen(0); await new Promise(r => server.once('listening', r));
  const browser = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] }); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
  /** A new phone at the cube you chose, the voice on or off; window.said: [when, sentence]. */
  const open = async (on, kept = {}) => {
    const c = await browser.newContext({ viewport: { width: 390, height: 664 }, hasTouch: true }), p = await c.newPage(); p.on('pageerror', e => ok(false, 'error: ' + e.message));
    await p.addInitScript(k => { for (const [a, b] of Object.entries(k)) if (localStorage.getItem(a) === null) localStorage.setItem(a, b); }, { '2x2-sound': JSON.stringify({ time: 1, on }), ...kept });
    await p.goto(`http://localhost:${server.address().port}/apps/2x2/`); await p.click('#choose'); await p.waitForSelector('#list button');
    await p.evaluate(() => { window.said = []; const s = document.getElementById('subtitle'); new MutationObserver(() => window.said.push([performance.now(), s.textContent])).observe(s, { childList: true, characterData: true, subtree: true }); });
    await p.locator('#list button').nth(8).click(); await p.waitForSelector('#guide:not([hidden])'); return p;
  };
  const said = (p, k) => p.waitForFunction(x => window.said.length >= x, k, { timeout: 30000 }).then(() => p.evaluate(() => window.said)), at = p => p.evaluate(() => JSON.parse(localStorage.getItem('2x2')).at), near = (a, b) => Math.abs(a - b) < 260;
  const state = p => p.evaluate(() => { const b = document.getElementById('rolled'), s = document.getElementById('subtitle').getBoundingClientRect(), r = b.getBoundingClientRect(); return { old: [...b.querySelectorAll('.old')].map(e => e.textContent), text: document.getElementById('subtitle').textContent, low: Math.round(r.bottom - s.bottom), next: !document.getElementById('next').disabled, choice: document.getElementById('speed').checkVisibility(), pressed: document.getElementById('speed').dataset.now }; });
  await Promise.all([
    async () => {                                                      // how long each sentence waits, at three speeds
      await Promise.all(['slow', 'normal', 'quick', 'fast'].map(async pace => {
        const p = await open(false, { '2x2-pace': JSON.stringify({ time: 1, pace }) }), l = await said(p, 3), wants = [timeFor(l[0][1]) + PACE.beforeMoves, timeFor(l[1][1])].map(t => t / PACE.reader[pace]), took = [l[1][0] - l[0][0], l[2][0] - l[1][0]], s = await state(p);
        ok(near(took[0], wants[0]) && near(took[1], wants[1]) && s.pressed === pace, `${pace}, kept from the last visit: sentences waited ${took.map(Math.round)} ms, the settings say ${wants.map(Math.round)}`); await p.close();
      }));
    },
    async () => {                                                      // it rolls, and the reader scrolls back
      const p = await open(false); await said(p, 2); await p.waitForTimeout(700); const a = await state(p);
      ok(a.old.length === 1 && Math.abs(a.low) <= 1 && a.text && a.choice, `the newest at the bottom (${a.low} px), the older one above it: ${JSON.stringify(a.old)} / ${a.text}`);
      const c = await p.context().newCDPSession(p), box = await p.locator('#rolled').boundingBox(), touch = (type, y) => c.send('Input.dispatchTouchEvent', { type, touchPoints: type === 'touchEnd' ? [] : [{ x: box.x + 90, y }] });
      await touch('touchStart', box.y + 10); for (let k = 1; k <= 6; k++) await touch('touchMove', box.y + 10 + k * 9); const top = await p.evaluate(() => document.getElementById('rolled').scrollTop); await p.waitForTimeout(6000); const b = await state(p);
      ok(b.text === a.text, 'a finger on the text: after 6 seconds still the same sentence'); await p.waitForTimeout(10); ok(top < await p.evaluate(() => { const r = document.getElementById('rolled'); return r.scrollHeight - r.clientHeight; }), 'and it is scrolled back');
      await touch('touchEnd'); await said(p, 3); await p.waitForTimeout(700); const d = await state(p); ok(Math.abs(d.low) <= 1 && d.old.length === 2, 'let go: it goes on, the newest at the bottom');
      await p.close();
    },
    async () => {                                                      // Next at any moment; back: a new text
      const p = await open(false); await said(p, 1); const a = await state(p), from = await at(p); await p.click('#next'); await p.waitForTimeout(150); const b = await state(p); ok(a.next && await at(p) === from + 1, 'Next works while the text rolls'); ok(b.old.length === 1, 'the next page goes on with the same text');
      for (let k = 0; k < 25; k++) { const was = await at(p); await p.click('#next'); await p.waitForTimeout(k % 3 * 160); if (!(await p.waitForFunction(was => JSON.parse(localStorage.getItem('2x2')).at > was, was, { timeout: 25000 }).then(() => true, () => false))) { ok(false, 'Next did nothing at page ' + was); break; } }      // the turns of the page come first (issue 157)
      const i = await at(p); await p.click('#back'); await p.waitForTimeout(150); ok(await at(p) === i - 1 && !(await state(p)).old.length, 'Back: the text begins anew');
      await p.click('#fast'); await p.waitForFunction(() => !document.querySelector('#fast.on'), null, { timeout: 20000 }); ok(await at(p) >= i, '">>" works too'); await p.close();
    },
    async () => {                                                      // the voice off and on in the middle
      const p = await open(true); await said(p, 1); await p.waitForTimeout(300); const a = await state(p); await p.click('#sound'); await p.waitForTimeout(200); const b = await state(p); ok(!a.next && a.choice && b.next && b.choice && b.text === a.text, 'turned off in the middle: the same sentence, now Next is on; the speed is there before and after (#212)');
      const l = await said(p, 2); await p.waitForTimeout(200); await p.click('#sound'); await p.waitForTimeout(150); const c = await state(p), plays = await p.evaluate(() => window.said.length); ok(c.text === l[1][1] && !c.next && c.choice && plays === 2, 'turned on in the middle: the same sentence, not the page from its start');
      const m = await said(p, 3), k = m.findIndex(x => x[1] === NONE); ok(k > 0, 'the sentence without a clip comes'); const g = await said(p, k + 2); ok(near(g[k + 1][0] - g[k][0], timeFor(NONE)) || g[k + 1][0] - g[k][0] > timeFor(NONE), `a sentence without a clip waits as without the voice: ${Math.round(g[k + 1][0] - g[k][0])} ms, ${timeFor(NONE)}`); await p.close();
    },
    async () => {                                                      // the choice is kept
      const p = await open(false); await p.click('#speed'); await p.reload(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(300); ok((await state(p)).pressed === 'quick', 'the choice is kept after a reload'); await p.close();
    },
  ].map(f => f().catch(e => ok(false, 'stopped: ' + e.message.split('\n')[0]))));
  // no other file has a time of its own
  for (const f of ['app.js', 'voice.js', 'draw.js']) for (const [, name, t] of fs.readFileSync(path.join(own, f === 'voice.js' ? '../shared' : 'src', f), 'utf8').matchAll(/\b(clock|later|wait)\((\d+)\)/g)) if (!(f === 'voice.js' && t === '400')) ok(false, `${f}: a time in the code: ${name}(${t})`);
  await browser.close(); server.close(); console.log(bad ? `${bad} WRONG` : 'all right'); process.exit(bad ? 1 : 0);
})();
