// The PNG files of the logo, from render.html that make_logo.py wrote:
//   node tools/logo/render.cjs guides/assets/logo
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const dir = path.resolve(process.argv[2]);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 2600, height: 2600 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(dir, 'render.html'));
  await p.evaluate(() => document.fonts.ready);
  const shots = { square: 'logo-gmail.png', round: 'logo-documents.png',
    wide: 'logo-wide.png', 'wide-white': 'logo-wide-white.png' };
  for (const [id, file] of Object.entries(shots))
    await p.locator('#' + id).screenshot({ path: path.join(dir, file), omitBackground: true });
  await b.close();
  fs.unlinkSync(path.join(dir, 'render.html'));
})();
