// Only the recorded voice, never the phone's own (Boaz, 2026-12-25).   NODE_PATH=$(npm root -g) node test/one_voice.cjs
// The list of the clips never comes, or every second clip doesn't load: what is said, and does the guiding go on? A list that comes late: voice_button.cjs
const { devices } = require('playwright'), fs = require('fs'), path = require('path'), { open, ready } = require('./site.cjs'), src = path.join(__dirname, '../src');
(async () => {
  let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
  const code = [src, path.join(__dirname, '../../shared')].flatMap(d => fs.readdirSync(d).filter(f => f.endsWith('.js')).map(f => path.join(d, f))).filter(f => /speechSynthesis/.test(fs.readFileSync(f, 'utf8').replace(/\/\/.*|\/\*[^]*?\*\//g, ''))); ok(!code.length, `the phone's own voice is not in the code ${code}`);
  const site = await open();
  await Promise.all(['the list never comes', 'every second clip fails'].map(async how => {
    let asked = 0; const p = await site.page('', devices['iPhone 13'], async p => {
      await p.addInitScript(() => { window.phone = 0; window.played = 0; if (window.speechSynthesis) speechSynthesis.speak = () => { window.phone++; }; addEventListener('DOMContentLoaded', () => 0); const play = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { if (/m4a$/.test(this.src)) { this.playbackRate = 6; this.addEventListener('ended', () => { window.played++; }, { once: true }); } return play.call(this); }; });
      if (how === 'the list never comes') await p.route('**/voice/index.json', r => r.abort()); else await p.route('**/voice/*.m4a', r => (parseInt(r.request().url().match(/(\w)\.m4a$/)[1], 16) % 2 ? r.abort() : (asked++, r.continue())));
    });
    await ready(p, 5); for (let k = 0; k < 3; k++) { await p.waitForFunction(() => !document.getElementById('next').disabled, null, { timeout: 60000 }); await p.click('#next'); } await p.waitForFunction(() => !document.getElementById('next').disabled, null, { timeout: 60000 });
    const { phone, played } = await p.evaluate(() => ({ phone: window.phone, played: window.played })), at = await p.evaluate(() => JSON.parse(localStorage.getItem('redi-barrel')).at);
    ok(!phone && at >= 3 && (how === 'the list never comes' ? !played : played > 1), `${how}: ${played} clips heard, the phone's own voice ${phone} times, and the guiding went on to page ${at}`);
  }));
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
