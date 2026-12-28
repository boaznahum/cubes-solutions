// How long do the six photos of the real scrambled Skewb need on a slow phone?   NODE_PATH=$(npm root -g) node tools/skewb/slow-phone.cjs [how many times slower, 4]
const { devices } = require('playwright'), path = require('path'), { open } = require('../../apps/skewb/test/site.cjs'), slow = +process.argv[2] || 4;
(async () => {
  const site = await open('', false), p = await site.page('', devices['iPhone 13']), cdp = await p.context().newCDPSession(p); await cdp.send('Emulation.setCPUThrottlingRate', { rate: slow });
  const t = Date.now(), seen = []; await p.setInputFiles('#gallery, input[type=file]:not([capture])', ['white', 'yellow', 'blue', 'green', 'red', 'orange'].map(c => path.join(__dirname, 'photos', `scrambled-${c}.jpg`)));
  for (let was = ''; Date.now() - t < 200000;) { const s = await p.evaluate(() => document.querySelector('canvas.cube, #check, #confirm') && [...document.querySelectorAll('section, div, p, h2')].filter(e => e.checkVisibility() && !e.children.length && /Reading|Analy|Is this|Tap the red|corners|Hold it with/.test(e.textContent)).map(e => e.textContent.trim().slice(0, 70)).join(' / ')); if (s !== was) { seen.push(`${((Date.now() - t) / 1000).toFixed(1)} s: ${s}`); was = s; } if (/Is this|Tap the red/.test(s || '')) break; await p.waitForTimeout(100); }
  console.log(`${slow} times slower\n  ${seen.join('\n  ')}\n  errors: ${p.errors.length}`); await site.close();
})().catch(e => { console.error(e); process.exit(2); });
