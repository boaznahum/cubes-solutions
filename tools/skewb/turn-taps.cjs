/* What does a reader see who taps Next again and again? For the first pages of a ready cube: how many turns there were, and how many were seen as a movement (3 pictures or more).
     NODE_PATH=$(npm root -g) node tools/skewb/turn-taps.cjs [skewb|beginner-3x3] [seconds between taps, 2]                                            */
const { chromium, devices } = require('playwright'), { open } = require('../../apps/skewb/test/site.cjs'), app = process.argv.includes('beginner-3x3') ? 'beginner-3x3' : 'skewb', every = +(process.argv.slice(2).find(a => /^[\d.]+$/.test(a)) || 2);
(async () => {
  const site = await open(''), b = await chromium.launch(), p = await (await b.newContext(devices['iPhone 13'])).newPage();
  // each picture that is drawn: is a turn going on in it? (the app draws the hidden faces pale then: globalAlpha .3)
  await p.addInitScript(() => { window.seen = 0; const d = Object.getOwnPropertyDescriptor(CanvasRenderingContext2D.prototype, 'globalAlpha'); Object.defineProperty(CanvasRenderingContext2D.prototype, 'globalAlpha', { get() { return d.get.call(this); }, set(v) { if (v < .5 && this.canvas.id === 'cube') window.seen++; d.set.call(this, v); } }); });
  await p.goto(site.url.replace('skewb', app)); await p.waitForTimeout(1200); await p.click('#choose'); await p.locator('#list button').nth(4).click(); await p.waitForSelector('#guide:not([hidden])');
  const cube = () => p.evaluate(k => { const x = JSON.parse(localStorage.getItem(k)); return x.look.split(' ').pop() + '|' + x.at; }, app); let turns = 0, moved = 0, taps = 0, off = 0;
  for (let i = 0; i < 16; i++) { const a = await cube(), s = await p.evaluate(() => window.seen); await p.waitForTimeout(every * 1000); if (await p.locator('#next').isDisabled()) { off++; continue; } await p.click('#next'); taps++; await p.waitForTimeout(60); const c = await cube(), n = await p.evaluate(() => window.seen) - s; if (a.split('|')[1] !== '0' && c.split('|')[0] !== a.split('|')[0] || n > 2) { turns++; if (n > 2) moved++; } }
  console.log(`${app}, a tap every ${every} s: ${taps} taps${off ? `, Next was off ${off} times` : ''}; the cube changed on ${turns} pages, on ${moved} of them it was seen turning`);
  await b.close(); await site.close();
})().catch(e => { console.error(e); process.exit(2); });
