// The Bandaged 3x3 guide as a computer shows it (1280 wide), the whole page in one picture, with the place of every heading,
// so that a changed step can be cut out and looked at. For the QA, before "approved". Run it on the checked-out commit:
//
//     NODE_PATH=$(npm root -g) node tools/bandaged-3x3-tiles/computer_shot.cjs OUT.png
const { chromium } = require('playwright'), path = require('path');
const out = process.argv[2], page = path.join(__dirname, '..', '..', 'guides', 'bandaged-3x3-tiles', 'index.html');
if (!out) { console.error('usage: node computer_shot.cjs OUT.png'); process.exit(2); }

(async () => {
  const browser = await chromium.launch(), p = await browser.newPage({ viewport: { width: 1280, height: 800 } });
  await p.goto('file://' + page);
  await p.evaluate(() => document.querySelectorAll('img').forEach(i => i.loading = 'eager'));
  await p.waitForLoadState('load'); await p.waitForTimeout(1500);
  const heads = await p.$$eval('h2,h3,h4', h => h.map(e => `${e.textContent.trim().slice(0, 60)} @${Math.round(e.getBoundingClientRect().top + scrollY)}`));
  console.log(heads.join('\n'));
  await p.screenshot({ path: out, fullPage: true });
  await browser.close();
})();
