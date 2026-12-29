// A large picture of all moves with their arrows, as the button "Moves" shows them.     NODE_PATH=$(npm root -g) node test/chart_look.cjs OUT.png [390x664]
const { open } = require('./site.cjs'), [width, height] = (process.argv[3] || '900x800').split('x').map(Number);
(async () => {
  const s = await open(''), p = await s.page({ viewport: { width, height }, deviceScaleFactor: 1.5, hasTouch: true }, { at: '' }); await p.click('#choose'); await p.click('#list button:nth-child(1)');
  await p.evaluate(big => { if (big) document.getElementById('chart').style.cssText = 'position:fixed;inset:0;z-index:99;padding:12px'; document.getElementById('movesBtn').click(); }, !process.argv[3]); await p.waitForTimeout(700); await p.screenshot({ path: process.argv[2] }); console.log(p.errors.join('; ') || 'ok'); await s.close();
})().catch(e => { console.error(e.message.split('\n')[0]); process.exit(1); });
