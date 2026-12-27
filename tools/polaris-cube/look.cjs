// Pictures of the Polaris guide to look at: its main parts on a phone (dark) and a desktop (light), and both cheat sheets
// as A4 PDF. Says which images are missing and how wide the page is (more than the screen: something sticks out).
// Run:  NODE_PATH=$(npm root -g) node tools/polaris-cube/look.cjs OUT_FOLDER
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const out = process.argv[2];
if (!out) { console.error('say the folder for the pictures'); process.exit(1); }
const guide = 'file://' + path.resolve(__dirname, '../../guides/polaris-cube') + '/';
const PARTS = ['corners', 'stars-the-algorithm', 'stars-solving-all-six-stars', 'leaves-the-elevator', 'leaves-up-twist-down-twist'];
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  for (const [name, o] of [['phone', { viewport: { width: 390, height: 844 }, colorScheme: 'dark' }], ['desk', { viewport: { width: 1000, height: 900 } }]]) {
    const p = await b.newPage(o);
    await p.goto(guide + 'index.html', { waitUntil: 'networkidle' });
    console.log(name, await p.evaluate(() => ({ missing: [...document.images].filter(i => !i.naturalWidth).map(i => i.src), width: document.documentElement.scrollWidth })));
    for (const id of PARTS) {
      const y = await p.evaluate(i => document.getElementById(i).getBoundingClientRect().top + scrollY, id);
      await p.screenshot({ path: path.join(out, `${name}-${id}.png`), fullPage: true, clip: { x: 0, y, width: o.viewport.width, height: 2000 } });
    }
  }
  const p = await b.newPage(), m = '15mm';
  for (const f of ['cheat-sheet', 'cheat-sheet-bw']) {
    await p.goto(guide + f + '.html', { waitUntil: 'networkidle' });
    await p.pdf({ path: path.join(out, f + '.pdf'), format: 'A4', margin: { top: m, bottom: m, left: m, right: m } });
  }
  await b.close();
})();
