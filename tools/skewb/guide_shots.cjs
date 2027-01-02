/** Pictures of the guide of this checkout for a QA's look by eye: the page at 390 dark (g390.png) and 320 light (g320.png), both cheat sheets (c0.png colour, c1.png black and white).
 *  Run:  NODE_PATH=$(npm root -g) node tools/skewb/guide_shots.cjs OUTDIR */
const { chromium } = require('playwright'), path = require('path'), { serve } = require('../../apps/shared/test/cubes.cjs'), out = process.argv[2];
(async () => {
  const s = await serve(path.join(__dirname, '../..')), b = await chromium.launch();
  const shot = async (file, name, look) => { const c = await b.newContext(look), p = await c.newPage(); await p.goto(`http://localhost:${s.address().port}/guides/skewb/${file}`); await p.waitForTimeout(1500); await p.screenshot({ path: path.join(out, name), fullPage: true }); await c.close(); };
  for (const [width, colorScheme] of [[390, 'dark'], [320, 'light']]) await shot('', `g${width}.png`, { viewport: { width, height: 800 }, colorScheme });
  for (const [i, file] of ['cheat-sheet.html', 'cheat-sheet-bw.html'].entries()) await shot(file, `c${i}.png`, { viewport: { width: 800, height: 1130 } });
  await b.close(); s.close();
})();
