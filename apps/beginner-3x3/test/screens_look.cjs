// Pictures to look at: the first screen and the guiding, on a 390 px phone in English and a 320 px one in Hebrew.   NODE_PATH=$(npm root -g) node test/screens_look.cjs FOLDER [live]
// Only for the eyes of the one who tests (one picture pixel for each page pixel); the pictures go to FOLDER, never to git.
const { open, ready } = require('./site.cjs'), { devices } = require('playwright'), fs = require('fs'), path = require('path'), [folder, address] = process.argv.slice(2);
if (!folder) { console.error('node test/screens_look.cjs FOLDER [live]'); process.exit(2); }
(async () => {
  const { page, close } = await open(address); fs.mkdirSync(folder, { recursive: true });
  for (const [width, height, he] of [[390, 664, 0], [320, 568, 1]]) {
    const p = await page('', { ...devices['iPhone 13'], viewport: { width, height }, deviceScaleFactor: 1 }), shot = name => p.screenshot({ path: path.join(folder, `${width}-${name}.png`) });
    if (he) await p.click('#lang'); await p.waitForTimeout(500); await shot('first'); await ready(p, 5); await p.waitForTimeout(800); await shot('guiding');
  }
  await close();
})();
