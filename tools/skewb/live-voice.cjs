// The live Skewb app as a new reader opens it, on a phone, in both languages: a ready Skewb, then does the voice play, is each clip the one of its sentence, and does the speaker turn it off?
//   NODE_PATH=$(npm root -g) node tools/skewb/live-voice.cjs [folder for two screenshots]
const { chromium, devices } = require('playwright'), URL_ = 'https://boaznahum.github.io/cubes-solutions/apps/skewb/';
(async () => {
  const b = await chromium.launch({ args: ['--autoplay-policy=user-gesture-required'] });
  for (const lang of ['en', 'he']) {
    const c = await b.newContext({ ...devices['iPhone 13'] }), p = await c.newPage(), errors = [];
    p.on('pageerror', e => errors.push(e.message)); p.on('response', r => { if (r.status() >= 400) errors.push(r.status() + ' ' + r.url()); });
    await p.addInitScript(() => {
      window.log = []; const play = HTMLMediaElement.prototype.play;
      HTMLMediaElement.prototype.play = function () {
        const r = play.call(this); if (!/voice\//.test(this.src)) return r;
        const one = { clip: this.src.split('/voice/')[1], text: document.getElementById('subtitle').textContent, plays: null, ended: false }; window.log.push(one);
        this.addEventListener('ended', () => { one.ended = true; }, { once: true }); r.then(() => { one.plays = true; }, e => { one.plays = e.name; }); return r;
      };
    });
    await p.goto(URL_, { waitUntil: 'networkidle' }); if (lang === 'he') await p.click('#lang');
    await p.locator('button:visible', { hasText: lang === 'he' ? 'סקיוב מוכן' : 'Ready one' }).first().click(); await p.waitForTimeout(1500);
    await p.locator('button:visible', { hasText: lang === 'he' ? 'סקיוב שלם' : 'A whole Skewb' }).first().click(); await p.waitForTimeout(1500);
    const start = p.locator('button:visible', { hasText: lang === 'he' ? /^\s*התחלה\s*$/ : /^\s*Start\s*$/ }); if (await start.count()) await start.first().click();
    await p.waitForTimeout(25000);
    console.log(lang, '| speaker visible:', await p.isVisible('#sound'), '| errors:', errors.length ? errors : 'none');
    for (const x of await p.evaluate(() => window.log)) console.log('   ', x.plays === true ? 'plays' : x.plays, x.ended ? 'to its end' : '(not ended yet)', x.clip, '|', x.text);
    if (process.argv[2]) await p.screenshot({ path: `${process.argv[2]}/live-voice-${lang}.png` });
    await p.click('#sound'); const n = await p.evaluate(() => window.log.length); await p.waitForTimeout(6000);
    console.log('    speaker off: new clips', await p.evaluate(() => window.log.length) - n);
    await c.close();
  }
  await b.close();
})().catch(e => { console.error(e); process.exit(2); });
