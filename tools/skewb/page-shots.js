/* The whole Skewb guide at phone width (390), as pictures side by side on one sheet: for the QA, to read the page as a phone shows it.
 *
 *     export NODE_PATH=$(npm root -g)
 *     node tools/skewb/page-shots.js OUT.png [PAGE.html]      # PAGE: default guides/skewb/index.html
 */
const path = require('path');
const { chromium } = require('playwright');

const WIDTH = 390, HEIGHT = 3000;
const out = process.argv[2];
if (!out) { console.error('node tools/skewb/page-shots.js OUT.png [PAGE.html]'); process.exit(2); }
const page = path.resolve(process.argv[3] || path.join(__dirname, '../../guides/skewb/index.html'));

(async () => {
  const browser = await chromium.launch();
  const phone = await browser.newPage({ viewport: { width: WIDTH, height: 844 } });
  await phone.goto('file://' + page);
  await phone.waitForTimeout(500);
  const full = await phone.screenshot({ fullPage: true });
  const height = await phone.evaluate(() => document.documentElement.scrollHeight);
  const n = Math.ceil(height / HEIGHT);
  const sheet = await browser.newPage({ viewport: { width: n * (WIDTH + 10), height: HEIGHT } });
  const src = 'data:image/png;base64,' + full.toString('base64');
  await sheet.setContent('<body style="margin:0;display:flex;gap:10px;background:#888">' + Array.from({ length: n }, (_, i) =>
    `<div style="width:${WIDTH}px;height:${HEIGHT}px;overflow:hidden;flex:none"><img src="${src}" style="margin-top:${-i * HEIGHT}px"></div>`).join(''));
  await sheet.screenshot({ path: out });
  console.log(`${out}: ${n} columns, the page is ${height} px high`);
  await browser.close();
})();
