// A picture of one part of the Polaris guide at one width, and the names of all parts that stick out of the page there.
// Run:  NODE_PATH=$(npm root -g) node tools/polaris-cube/part_look.cjs OUT.png WIDTH SELECTOR [WHICH]
//       for example: ... table.png 320 table.tight      ... pair.png 1200 .grid2 -1     (WHICH: 0 the first, -1 the last)
const { chromium } = require('playwright');
const path = require('path');
const [out, width, selector, which] = process.argv.slice(2);
if (!selector) { console.error('say: OUT.png WIDTH SELECTOR [WHICH]'); process.exit(1); }
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +width, height: 800 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(__dirname, '../../guides/polaris-cube/index.html'), { waitUntil: 'networkidle' });
  const wide = await p.evaluate(() => [...document.querySelectorAll('main *')].filter(e => e.getBoundingClientRect().right > innerWidth + 1)
    .map(e => `${e.tagName} ${Math.round(e.getBoundingClientRect().right)} ${e.textContent.trim().slice(0, 50)}`));
  console.log(wide.length ? 'sticks out:\n' + wide.join('\n') : 'nothing sticks out');
  await (await p.$$(selector)).at(+(which || 0)).screenshot({ path: out });
  await b.close();
})();
