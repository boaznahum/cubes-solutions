// The speaker at the top (Boaz, issue 8): off is silent at once and the step goes on with subtitles, on says the step again, and the choice holds for another cube and after a reload.
//   NODE_PATH=$(npm root -g) node test/sound.cjs [OUTDIR]      OUTDIR: for pictures. The clips are real ones, but the test browser may not play them: then a clip counts as played when it is asked for
const path = require('path'), { devices } = require('playwright'), { open, ready, next } = require('./site.cjs'), out = process.argv[2];
(async () => {
  const site = await open(), p = await site.page('?he'); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; }, shot = n => out && p.screenshot({ path: path.join(out, n + '.png') });
  const wav = Buffer.concat([Buffer.from('524946460000000057415645666d74201000000001000100401f0000803e0000020010006461746100000000', 'hex'), Buffer.alloc(16000 * 6)]); wav.writeUInt32LE(wav.length - 8, 4); wav.writeUInt32LE(wav.length - 44, 40);
  await p.route('**/voice/**/*.m4a', r => r.fulfill({ contentType: 'audio/wav', body: wav })); await p.route('**/voice/*.m4a', r => r.fulfill({ contentType: 'audio/wav', body: wav }));      // each sentence takes six seconds
  await p.addInitScript(() => { const play = HTMLMediaElement.prototype.play; window.played = []; HTMLMediaElement.prototype.play = function () { window.media = this; if (/m4a/.test(this.src)) window.played.push(this.src); return play.call(this); }; });
  await p.reload(); await p.waitForTimeout(500); await shot('first');
  const state = () => p.evaluate(() => ({ quiet: !window.media || window.media.paused, n: window.played.length, text: document.getElementById('subtitle').textContent, at: JSON.parse(localStorage.getItem('beginner-3x3')).at, name: document.getElementById('sound').getAttribute('aria-label'), wide: document.documentElement.scrollWidth - innerWidth }));
  await ready(p, 5); await p.waitForTimeout(1500); await shot('on'); const a = await state(); ok(!a.quiet && a.n === 1, `it speaks: "${a.text}"`);
  await p.click('#sound'); await p.waitForTimeout(150); const b = await state(); ok(b.quiet && b.text === a.text && b.at === a.at, 'off: silent at once, the same sentence stays to be read'); await shot('off');
  await p.waitForFunction(t => document.getElementById('subtitle').textContent !== t, a.text, { timeout: 9000 }); const c = await state(); ok(c.quiet && c.n === 1, `the step goes on without the voice: "${c.text}"`);
  await next(p); await p.waitForTimeout(500); await p.click('#restart'); await ready(p, 6); await p.waitForTimeout(800); const d = await state(); ok(d.quiet && d.n === 1 && /on$/.test(d.name), 'another cube: still off');
  await p.reload(); await p.waitForTimeout(700); const e = await state(); ok(/on$/.test(e.name), 'after a reload: still off'); const at = e.at;
  await p.click('#sound'); await p.waitForTimeout(1200); const f = await state(); ok(!f.quiet && f.n === 1 && f.at === at && /off$/.test(f.name), `on: the step is said again: "${f.text}"`); ok(f.wide <= 0, 'nothing is wider than the screen');
  await p.click('#lang2'); await p.waitForTimeout(1200); const g = await state(); ok(!g.quiet && g.at === at && /[א-ת]/.test(g.text), `the other language: the same step, said again: "${g.text}"`); await shot('hebrew');
  await p.goto(site.url); await p.waitForTimeout(500); ok(await p.locator('#lang').isVisible() && await p.evaluate(() => document.documentElement.lang) === 'he', 'without ?he in the address: this phone remembers the button and the language');
  const desk = await site.page('', { viewport: { width: 1200, height: 800 } }), camera = async q => q.locator('#camera').isVisible(); ok(!(await camera(desk)), 'a computer has only one button for photos'); ok(await camera(p), 'a phone has the camera and the gallery');
  const android = await site.page('', devices['Pixel 7']); ok(!(await android.locator('#lang').isVisible()), 'a phone that never used ?he has no language button'); ok(await camera(android) && await android.locator('#files').count() === 1, 'an Android phone has both'); if (out) await android.screenshot({ path: path.join(out, 'android.png') });
  ok(!p.errors.length, `no errors ${p.errors}`); await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
