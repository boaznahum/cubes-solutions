// Some SVG pictures side by side in one PNG, to look at them together.
// Run:  NODE_PATH=$(npm root -g) node tools/2x2/side_by_side.cjs OUT.png PERCENT picture.svg ...     (PERCENT: the width of each, 24 = four in a row)
const { chromium } = require('playwright'), fs = require('fs');
(async () => {
  const [out, wide, ...files] = process.argv.slice(2), b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1700, height: 1000 } });
  await p.setContent('<body style="background:#fff">' + files.map(f => `<img style="width:${wide}%;border:1px solid #ccc" src="data:image/svg+xml;base64,${fs.readFileSync(f).toString('base64')}">`).join(''));
  await p.waitForTimeout(500);
  await p.screenshot({ path: out, fullPage: true });
  await b.close();
})();
