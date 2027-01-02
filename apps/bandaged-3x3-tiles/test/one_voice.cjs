// The voice and its button (#251), with short made-up clips: each sentence on the page (but the small notice "This is an example.", silent in all apps) is heard, with the clip of exactly its words, through a whole cube, in both languages; the speaker off and on in the middle, kept after a reload; a list that is late, that never comes, and clips that don't load; never the phone's own voice; the click of a turn only while the speaker is on.   NODE_PATH=$(npm root -g) node test/one_voice.cjs [live]
const { open } = require('./site.cjs'), fs = require('fs'), path = require('path'); let bad = 0;
const wav = (() => { const n = 800, b = Buffer.alloc(44 + n * 2); b.write('RIFF', 0); b.writeUInt32LE(36 + n * 2, 4); b.write('WAVEfmt ', 8); b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(1, 22); b.writeUInt32LE(8000, 24); b.writeUInt32LE(16000, 28); b.writeUInt16LE(2, 32); b.writeUInt16LE(16, 34); b.write('data', 36); b.writeUInt32LE(n * 2, 40); return b; })();
const LIST = { en: '', he: 'he/' }, index = l => JSON.parse(fs.readFileSync(path.join(__dirname, '../voice', LIST[l], 'index.json')));
(async () => {
  const app = await open(process.argv.includes('live') ? 'live' : ''), says = name => (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${name}: ${what}`); if (!is) bad++; };
  const quick = p => p.evaluate(async () => { const { PACE } = await import(new URL('src/pace.js', location.href.split(/[?#]/)[0]).href); Object.assign(PACE, { sentence: 60, letter: 0, shortest: 60, longest: 60, autoLook: 50, beforeMoves: 30, firstWords: 10, outlineNamed: 20, arrow: 30, turn: 40, halfTurn: 40, afterTurn: 5, zoom: 20, flash: 30, nextPage: 10 }); });
  /** clips: what happens to a clip, list: to the list */
  const start = async (hash, { clip = r => r.fulfill({ body: wav, contentType: 'audio/wav' }), list = null, he = false, w = 390, h = 664 } = {}) => {
    const p = await app.page(w, h, { voice: true, before: async p => {
      await p.addInitScript(() => { window.heard = []; window.phone = 0; window.shown = []; addEventListener('DOMContentLoaded', () => new MutationObserver(l => l.forEach(m => m.addedNodes.forEach(e => e.className !== 'loading' && window.shown.push(e.textContent)))).observe(document.getElementById('told'), { childList: true })); if (window.speechSynthesis) speechSynthesis.speak = () => { window.phone++; }; const play = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { const m = /voice\/((?:he\/)?\w+\.m4a)/.exec(this.src); if (m) window.heard.push([m[1], [...document.querySelectorAll('#told p')].at(-1)?.textContent]); return play.call(this); }; });
      if (he) await p.addInitScript(() => localStorage.setItem('bandaged-3x3-tiles-lang', 'he')); await p.route('**/voice/**/*.m4a', clip); if (list) await p.route('**/voice/**/index.json*', list);
    } });
    await quick(p); await p.evaluate(h => { location.hash = h; }, hash); await p.waitForSelector('#guide:not([hidden])'); return p;
  };
  const end = p => p.evaluate(() => /solved!|פתורה!/.test(document.getElementById('told').textContent)), heard = p => p.evaluate(() => window.heard), free = p => p.waitForFunction(() => !document.getElementById('next').disabled, null, { timeout: 20000 });
  const through = async p => { for (let k = 0; k < 90 && !await end(p); k++) { await free(p); if (!await end(p)) await p.click('#next'); await p.waitForTimeout(30); } await p.waitForTimeout(300); };
  await Promise.all([
    ...[['en', 'ready=ybr-ufl&step=1', 390, 664], ['he', 'ready=long&step=1', 320, 568], ['en', 'ready=middle&way=advanced', 667, 331]].map(async ([l, hash, w, h]) => {
      const ok = says(`${l}, ${hash}`), p = await start(hash, { he: l === 'he', w, h }), list = index(l); await through(p); const got = await heard(p), wrong = got.filter(([f, t]) => LIST[l] + list[t] !== f), shown = await p.evaluate(() => window.shown), silent = shown.filter(t => !/^(This is an example|זאת דוגמה)\.$/.test(t) && !got.some(g => g[1] === t));
      ok(await end(p) && shown.length > 5 && !silent.length && !wrong.length, `${shown.length} sentences shown to the solved cube, ${silent.length} of them silent, ${wrong.length} with another clip ${JSON.stringify([...silent, ...wrong].slice(0, 3))}`);
      const room = await p.evaluate(() => { const a = document.getElementById('head'), b = [...a.querySelectorAll('button')]; return [document.documentElement.scrollWidth - innerWidth, a.scrollWidth - a.clientWidth, ...b.map(e => e.scrollWidth - e.clientWidth)]; }); ok(room.every(x => x <= 1), `the speaker has room beside the language ${room}`); ok(!await p.evaluate(() => window.phone) && !p.errors.length, `never the phone's voice, no errors ${p.errors}`); await p.context().close();
    }),
    (async () => {      // off and on
      const ok = says('the speaker'), p = await start('ready=long&step=2', { clip: r => setTimeout(() => r.fulfill({ body: wav, contentType: 'audio/wav' }).catch(() => {}), 150) }), name = () => p.getAttribute('#sound', 'aria-label'); ok(await name() === 'Turn the voice off', 'it is on at first'); await p.waitForFunction(() => window.heard.length > 1); await p.click('#sound'); const n = (await heard(p)).length, at = () => p.evaluate(() => +location.hash.split('.')[1]);
      await p.waitForTimeout(1200); ok((await heard(p)).length === n && await name() === 'Turn the voice on' && await p.isEnabled('#next'), 'off in the middle: no clip any more, and Next is free'); const was = await at(); await p.click('#next'); await p.waitForTimeout(700); ok(await at() !== was && (await heard(p)).length === n, 'and the guiding goes on');
      await p.reload(); await p.waitForSelector('#guide:not([hidden])'); await quick(p); ok(await name() === 'Turn the voice on', 'still off after a reload'); await p.click('#next'); await p.waitForTimeout(600); ok(!(await heard(p)).length, 'and silent'); await p.click('#sound'); await p.waitForTimeout(500); ok((await heard(p)).length > 0 && await name() === 'Turn the voice off', 'on again: it speaks'); ok(!p.errors.length, `no errors ${p.errors}`); await p.context().close();
    })(),
    ...['en', 'he'].map(async l => {      // the recorded files themselves, six times as fast
      const ok = says(`${l}, the real clips`), p = await start('ready=ybr-ufl&step=2.3', { he: l === 'he', clip: r => r.continue() }); await p.evaluate(() => { window.ended = 0; const play = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { this.playbackRate = 6; if (/voice\//.test(this.src)) this.addEventListener('ended', () => { window.ended++; }, { once: true }); return play.call(this); }; });
      await through(p); await p.waitForTimeout(1500); const n = (await heard(p)).length, done = await p.evaluate(() => window.ended); ok(n >= 5 && done >= n - 1, `${done} of ${n} files played to their end`); await p.context().close();
    }),
    (async () => {      // the list is late
      let give; const late = new Promise(r => { give = r; }), ok = says('a late list'), p = await start('ready=ybr-ufl&step=2.3', { list: async r => { await late; await r.continue(); } }); await p.waitForTimeout(900); const loading = () => p.evaluate(() => document.getElementById('told').textContent.includes('The voice is loading')); ok(await loading() && !(await heard(p)).length, 'it says "The voice is loading …"'); give(); await p.waitForFunction(() => window.heard.length > 0, null, { timeout: 8000 }); ok(!await loading(), 'then the first sentence comes with its clip, in place of these words'); await p.context().close();
    })(),
    (async () => {      // off while it is loading
      const ok = says('off while it is loading'), p = await start('ready=ybr-ufl&step=2.3', { list: () => {} }); await p.waitForTimeout(900); await p.click('#sound'); await p.waitForTimeout(700); ok(await p.evaluate(() => { const t = document.getElementById('told').textContent; return !t.includes('loading') && t.includes('The corner is'); }), 'the sentences come at once'); await p.context().close();
    })(),
    (async () => {      // no list, or clips that don't load
      const ok = says('no list'), p = await start('ready=ybr-ufl&step=2.3', { list: r => r.fulfill({ status: 404, body: '' }) }); await p.waitForTimeout(5000); await through(p); ok(await end(p) && !(await heard(p)).length && !await p.evaluate(() => window.phone), 'the text alone, to the solved cube'); await p.context().close();
    })(),
    (async () => { const ok = says('clips that fail'), p = await start('ready=ybr-ufl&step=2.3', { clip: r => r.abort() }); await through(p); ok(await end(p) && !await p.evaluate(() => window.phone), 'the text alone, to the solved cube'); await p.context().close(); })(),
    (async () => {      // the click goes with the speaker
      const ok = says('the click'), p = await start('ready=long&step=2.1'), turned = async () => { await p.evaluate(() => { window.clicks = 0; if (!window.counted) { window.counted = true; const s = AudioBufferSourceNode.prototype.start; AudioBufferSourceNode.prototype.start = function (...a) { window.clicks++; return s.apply(this, a); }; } }); for (let k = 0; k < 4; k++) { await free(p); await p.click('#next'); } await free(p); return p.evaluate(() => window.clicks); };
      const on = await turned(); await p.click('#sound'); const off = await turned(); ok(on > 0 && off === 0, `${on} sounds of turns with the speaker on, ${off} with it off`); await p.context().close();
    })(),
  ]);
  await app.close(); console.log(bad ? `${bad} wrong` : 'ok'); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e.message.slice(0, 600)); process.exit(2); });
