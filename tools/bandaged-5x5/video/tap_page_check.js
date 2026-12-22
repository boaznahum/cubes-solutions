// Taps the example cube, one tile at a time, on tap-page.html as on a phone; checks the line it writes and the
// messages for mistakes, and takes screenshots.
//   NODE_PATH=$(npm root -g) node tap_page_check.js OUTDIR
const { chromium, devices } = require('playwright');
const path = require('path');
const assert = require('assert');
(async () => {
  const out = process.argv[2], b = await chromium.launch();
  const c = await b.newContext({ ...devices['iPhone 13'], defaultBrowserType: undefined });
  const p = await c.newPage(), errors = [];
  p.on('pageerror', e => errors.push(e.message));
  await p.goto('file://' + path.join(__dirname, 'tap-page.html'));
  const say = () => p.textContent('#say'), tap = s => p.locator(`rect[data-s="${s}"]`).last().tap();
  await p.screenshot({ path: path.join(out, 'tap1.png') });
  const cube = [['B', 'B12 R14'], ['R', 'B14 R12'], ['G', 'L14 R54'], ['O', 'F12 D14']];
  for (const [col, spots] of cube) {
    await p.locator(`button[data-c="${col}"]`).tap();
    for (const s of spots.split(' ')) await tap(s);
    if (col === 'R') await p.screenshot({ path: path.join(out, 'tap2.png') });
  }
  assert(!(await p.locator('#done').isHidden()));
  const line = await p.inputValue('#line');
  await p.screenshot({ path: path.join(out, 'tap3.png'), fullPage: true });
  await tap('D14');                       // take one away: not ready any more
  assert(await p.locator('#done').isHidden());
  await p.locator('#clear').tap();        // two blue tiles left of centre: the cube has only one
  await tap('F12'); await tap('R12');
  assert((await say()).includes("can't both be right"));
  await p.locator('#example').tap();
  assert(!(await p.locator('#done').isHidden()));
  assert(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  assert.deepStrictEqual(errors, []);
  console.log(line);
  await b.close();
})();
