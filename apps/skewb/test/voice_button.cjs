// The speaker at the top (#163, #150): it is there, every sentence has its clip, off and on in the middle, while the voice is loading, and it is kept.   NODE_PATH=$(npm root -g) node test/voice_button.cjs [OUTDIR for pictures]
// Until the clips are recorded VOICE in src/app.js is false: here it is switched on, and every sentence gets a short made-up clip in place of the recorded one. So this test also runs unchanged with the real ones.
const { devices } = require('playwright'), path = require('path'), fs = require('fs'), { open, ready } = require('./site.cjs'), out = process.argv[2];
const wav = (() => { const n = 1600, b = Buffer.alloc(44 + n * 2); b.write('RIFF', 0); b.writeUInt32LE(36 + n * 2, 4); b.write('WAVEfmt ', 8); b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(1, 22); b.writeUInt32LE(8000, 24); b.writeUInt32LE(16000, 28); b.writeUInt16LE(2, 32); b.writeUInt16LE(16, 34); b.write('data', 36); b.writeUInt32LE(n * 2, 40); return b; })();
(async () => {
  const { sentences } = await import('../build/sentences.mjs'), { he } = await import('../src/he.js'), all = sentences(), site = await open(); let bad = 0;
  const phone = async (name, { width = 390, height = 664, list = l => l, late = 0 } = {}) => {
    const ok = (is, what) => { console.log(`${is ? 'ok   ' : 'WRONG'} ${name}: ${what}`); if (!is) bad++; };
    const p = await site.page('', { ...devices['iPhone 13'], viewport: { width, height } }, async p => {
      await p.addInitScript(() => { window.heard = []; window.phone = 0; if (window.speechSynthesis) speechSynthesis.speak = () => { window.phone++; }; const play = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { const m = /voice\/(he\/)?(\d+)\.m4a$/.exec(this.src); if (m) window.heard.push([m[1] ? 'he' : 'en', +m[2], document.getElementById('subtitle').textContent]); return play.call(this); }; });
      await p.route('**/src/app.js*', async r => { const a = await r.fetch(); return r.fulfill({ response: a, body: (await a.text()).replace('VOICE = false', 'VOICE = true') }); });
      await p.route('**/pace.js*', async r => { const a = await r.fetch(); return r.fulfill({ response: a, body: (await a.text()).replace(/^( *(?:turn|wholeTurn|halfTurn|afterTurn|outline|arrow|firstWords|beforeMoves): )[\d.]+/gm, '$130') }); });
      await p.route('**/voice/**/*.m4a', r => r.fulfill({ contentType: 'audio/wav', body: wav })); await p.route('**/voice/*.m4a', r => r.fulfill({ contentType: 'audio/wav', body: wav }));
      await p.route(/voice\/(he\/)?index\.json/, async r => { if (late) await new Promise(x => setTimeout(x, late)); return r.fulfill({ json: Object.fromEntries(list(all.map((t, i) => [t, `${i}.m4a`]))) }).catch(() => {}); });
    });
    return { p, ok, heard: () => p.evaluate(() => window.heard), over: () => p.waitForFunction(() => !document.getElementById('next').disabled, null, { timeout: 30000 }), done: async () => { ok(!p.errors.length && !await p.evaluate(() => window.phone), `no error, and never the phone's own voice ${p.errors}`); await p.context().close(); } };
  };
  const muted = p => p.evaluate(() => document.getElementById('sound').className === 'muted');
  await Promise.all([
    ...[['English', 390, 664, false], ['Hebrew, small', 320, 568, true]].map(async ([name, width, height, hebrew]) => {
      const { p, ok, heard, over, done } = await phone(name, { width, height }); if (hebrew) await p.click('#lang'); await ready(p, 5);
      const b = await p.locator('#sound').boundingBox(), l = await p.locator('#lang2').boundingBox(); ok(b && b.width >= 44 && b.height >= 44 && Math.abs(b.y - l.y) < 2 && b.x >= 0 && b.x + b.width <= width, 'the speaker is at the top, beside the language, big enough for a finger'); ok(!await muted(p), 'the voice is on for a new reader');
      ok(await p.evaluate(h => /[א-ת]/.test(document.getElementById('sound').getAttribute('aria-label')) === h, hebrew), 'its name is in the language of the page'); if (out) { fs.mkdirSync(out, { recursive: true }); await p.screenshot({ path: path.join(out, name + '.png') }); }
      for (let k = 0; k < 4; k++) { await over(); await p.click('#next'); } await over(); const h = await heard(), wrong = h.filter(([lang, i, shown]) => lang !== (hebrew ? 'he' : 'en') || shown !== (hebrew ? he(all[i]) : all[i])); ok(h.length > 6 && !wrong.length, `${h.length} clips, each with its own sentence on the screen ${wrong.slice(0, 2)}`);
      await p.click('#sound'); ok(await muted(p), 'a tap: off'); const n = (await heard()).length; await p.click('#next'); await p.waitForTimeout(2500); ok((await heard()).length === n && (await p.textContent('#rolled')).trim(), 'off: no clip, the text goes on');
      await p.reload(); await p.waitForSelector('#guide:not([hidden])'); ok(await muted(p), 'a reload: still off');
      await p.click('#sound'); await p.waitForTimeout(1500); ok(!await muted(p) && (await heard()).length > 0, 'a tap: on, and it speaks again'); await done();
    }),
    (async () => { const { p, ok, heard, done } = await phone('in the middle'); await ready(p, 5); await p.waitForFunction(() => window.heard.length > 1); await p.click('#sound'); await p.click('#sound'); const n = (await heard()).length; await p.waitForFunction(n => window.heard.length > n, n, { timeout: 8000 }).catch(() => {}); ok((await heard()).length > n, 'off and on in the middle of the page: it speaks on'); await done(); })(),
    (async () => { const { p, ok, heard, over, done } = await phone('late', { late: 5000 }); await ready(p, 5); await p.waitForTimeout(1200); ok(/loading/.test(await p.textContent('#subtitle')), 'the page says that the voice is loading'); await p.click('#sound'); await p.waitForTimeout(500); ok(!/loading/.test(await p.textContent('#subtitle')) && !(await heard()).length, 'off while it is loading: the text goes on at once'); await p.click('#sound'); await p.waitForFunction(() => window.heard.length, null, { timeout: 20000 }).catch(() => {}); ok((await heard()).length, 'on again: it speaks when it is there'); await over(); await done(); })(),
    (async () => { const { p, ok, heard, over, done } = await phone('half of the clips missing', { list: l => l.filter((_, i) => i % 2) }); await ready(p, 5); for (let k = 0; k < 3; k++) { await over(); await p.click('#next'); } await over(); ok((await heard()).length > 1, `${(await heard()).length} clips, and the guiding goes on past the sentences without one`); await done(); })(),
  ]);
  await site.close(); console.log(bad ? `${bad} wrong` : 'all right'); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
