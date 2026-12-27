// The top of the 2x2 page with its photo, as pictures: phone (light, dark), small phone, computer.
// It also prints the size of the photo and the width of the page (wider than the screen = something sticks out).
//   NODE_PATH=$(npm root -g) node tools/2x2/top.js OUTDIR
const path = require('path');
const { chromium } = require('playwright');

const out = process.argv[2];
if (!out) { console.error('usage: node tools/2x2/top.js OUTDIR'); process.exit(2); }
const page = 'file://' + path.resolve(__dirname, '../../guides/2x2/index.html');

(async () => {
  const browser = await chromium.launch();
  for (const [width, colorScheme] of [[390, 'light'], [390, 'dark'], [320, 'light'], [1200, 'light']]) {
    const p = await browser.newPage({ viewport: { width, height: 844 }, colorScheme });
    await p.goto(page, { waitUntil: 'load' });
    const [w, h, all] = await p.evaluate(() => {
      const r = document.querySelector('img[src*="photo.png"]').getBoundingClientRect();
      return [r.width, r.height, document.documentElement.scrollWidth];
    });
    console.log(`${width} ${colorScheme}: photo ${Math.round(w)} x ${Math.round(h)}, page ${all} wide${all > width ? '  STICKS OUT' : ''}`);
    await p.screenshot({ path: path.join(out, `top-${width}-${colorScheme}.png`), clip: { x: 0, y: 0, width, height: 1300 }, fullPage: true });
  }
  await browser.close();
})();
