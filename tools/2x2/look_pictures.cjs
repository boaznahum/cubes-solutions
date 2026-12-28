// Pictures of the 2x2 guide side by side, once in light and once in dark, to look at after a change of figures.py.
// Run:  NODE_PATH=$(npm root -g) node tools/2x2/look_pictures.cjs OUTDIR notation cycle-1 cheat-swap ...
// Writes OUTDIR/look-light.png and OUTDIR/look-dark.png. The names are those in guides/2x2/img/, without .svg.
const { chromium } = require('playwright'), path = require('path'), { pathToFileURL } = require('url');
const [out, ...names] = process.argv.slice(2), guide = path.join(__dirname, '../../guides/2x2');
if (!out || !names.length) { console.error('which folder, which pictures?'); process.exit(1); }
(async () => {
  const b = await chromium.launch();
  await Promise.all(['light', 'dark'].map(async mode => {
    const p = await b.newPage({ viewport: { width: 1500, height: 900 }, colorScheme: mode });
    await p.goto(pathToFileURL(path.join(guide, 'index.html')).href);        // a page of the folder, so that its files may load
    await p.setContent(`<body style="background:${mode === 'dark' ? '#16161a' : '#fff'};margin:4px">` + names.map(n => `<img src="${pathToFileURL(path.join(guide, 'img', n + '.svg')).href}" style="height:430px;margin:3px">`).join(''));
    await p.waitForFunction(() => [...document.images].every(i => i.complete));
    const bad = await p.evaluate(() => [...document.images].filter(i => !i.naturalWidth).map(i => i.src));
    if (bad.length) { console.error('not found:', bad); process.exitCode = 1; }
    await p.screenshot({ path: path.join(out, `look-${mode}.png`), fullPage: true });
  }));
  await b.close();
})();
