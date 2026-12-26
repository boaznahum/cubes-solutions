// Never the phone's own voice (Boaz, 2026-12-25), and as long as there is no recorded one (#150): no sound at all, no speaker on the page, and the guiding goes on.   NODE_PATH=$(npm root -g) node test/one_voice.cjs
// When the clips come: the test of the 3x3 app (apps/beginner-3x3/test/one_voice.cjs), clips that come late, never, or are missing.
const { devices } = require('playwright'), fs = require('fs'), path = require('path'), { open, ready, next } = require('./site.cjs'), src = path.join(__dirname, '../src');
(async () => {
  let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
  const code = fs.readdirSync(src).filter(f => /speechSynthesis/.test(fs.readFileSync(path.join(src, f), 'utf8').replace(/\/\/.*|\/\*[^]*?\*\//g, ''))); ok(!code.length, `the phone's own voice is not in the code ${code}`);
  const site = await open(), p = await site.page('', devices['iPhone 13'], p => p.addInitScript(() => { window.sounds = 0; if (window.speechSynthesis) speechSynthesis.speak = () => { window.sounds++; }; HTMLMediaElement.prototype.play = async function () { if (!/^data:audio\/wav;base64,.{0,80}$/.test(this.src)) window.sounds++; };      /* a silent clip of one sample: it only opens the sound of an iPhone */ const S = window.AudioBufferSourceNode; if (S) { const start = S.prototype.start; S.prototype.start = function (...a) { if (this.buffer && this.buffer.length > 1) window.sounds++; return start.apply(this, a); }; } }));
  await ready(p, 5); for (let k = 0; k < 3; k++) await next(p);
  const speaker = await p.locator('#sound').isVisible(), at = await p.evaluate(() => JSON.parse(localStorage.getItem('skewb')).at);
  if (speaker) ok(false, 'there is a speaker now: take the test of the 3x3 app, with clips'); else ok(at >= 3 && !(await p.evaluate(() => window.sounds)), `no speaker, ${await p.evaluate(() => window.sounds)} sounds, and the guiding went on to page ${at}`);
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
