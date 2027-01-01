/* A picture of the black-and-white (or another) cheat sheet as it prints on A4, for the QA to look at.
 * Run: NODE_PATH=$(npm root -g) node tools/bandaged-3x3-tiles/sheet_shot.cjs OUT.png [guide folder] [sheet file]
 * The guide folder defaults to this repository's guides/bandaged-3x3-tiles (give a worktree's to see another commit). */
const path = require('path');
const { chromium } = require('playwright');
const [out, dir = path.join(__dirname, '../../guides/bandaged-3x3-tiles'), file = 'cheat-sheet-bw.html'] = process.argv.slice(2);
(async () => {
  if (!out) throw new Error('give the output picture');
  const b = await chromium.launch(), p = await (await b.newContext({ viewport: { width: 794, height: 1123 } })).newPage();
  await p.goto('file://' + path.resolve(dir, file));
  await p.emulateMedia({ media: 'print' });
  await p.waitForTimeout(1200);
  await p.screenshot({ path: out, fullPage: true });
  await b.close();
})();
