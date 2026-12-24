// Screenshot a page as it prints, in greyscale (Boaz prints in black and white), to preview a cheat sheet.
// Run from the repository root:  NODE_PATH=$(npm root -g) node tools/print-preview.js guides/<puzzle>/cheat-sheet.html OUT.png
const { chromium } = require('playwright'), path = require('path');
(async () => {
  const [file, out] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 680, height: 900 }, deviceScaleFactor: 2 });  // 680 px = A4 minus 15 mm margins
  await page.emulateMedia({ media: 'print', colorScheme: 'light' });
  await page.goto('file://' + path.resolve(file), { waitUntil: 'networkidle' });
  await page.addStyleTag({ content: 'html{filter:grayscale(1)}' });
  await page.screenshot({ path: out, fullPage: true });
  await browser.close();
})();
