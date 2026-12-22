// Screenshot pictures of the bandaged 5x5 guide, to look at them after figures.py (light mode, 880 px wide).
// Usage (from the repository root): NODE_PATH=$(npm root -g) node tools/bandaged-5x5/shot.js OUTDIR goal4 swapL-fb ...
// Writes OUTDIR/<name>.png for each guides/bandaged-5x5/img/<name>.svg (or IMG_DIR/<name>.svg if IMG_DIR is set,
// e.g. the realistic pictures of real3d_guide.py).
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const [out, ...names] = process.argv.slice(2);
  const img = process.env.IMG_DIR ? path.resolve(process.env.IMG_DIR) : path.resolve(__dirname, '..', '..', 'guides', 'bandaged-5x5', 'img');
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 900, height: 400 } });
  for (const n of names) {
    const h = path.resolve(out, '_shot.html');   // a file page: setContent can't load file:// pictures
    fs.writeFileSync(h, `<body style="margin:0;background:#fff"><img id=i src="file://${img}/${n}.svg" style="width:880px"></body>`);
    await p.goto('file://' + h); await p.waitForTimeout(300);
    await p.locator('#i').screenshot({ path: path.resolve(out, n + '.png') });
  }
  await b.close();
})();
