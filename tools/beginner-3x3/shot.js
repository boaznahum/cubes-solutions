// Screenshot pictures of the 3x3 beginner guide side by side on one sheet, to look at them after real3d_guide.py.
// Usage: NODE_PATH=$(npm root -g) node tools/beginner-3x3/shot.js OUT.png [--dark] name1 name2 ...
// Pictures come from guides/beginner-3x3/img/<name>.svg, or IMG_DIR/<name>.svg if IMG_DIR is set.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  let [out, ...names] = process.argv.slice(2);
  const dark = names.includes('--dark'); names = names.filter(n => n !== '--dark');
  const img = path.resolve(process.env.IMG_DIR || path.join(__dirname, '..', '..', 'guides', 'beginner-3x3', 'img'));
  const h = path.resolve(out + '.html');   // a file page: setContent can't load file:// pictures
  fs.writeFileSync(h, `<body style="margin:0;background:${dark ? '#17171a' : '#fff'}">` +
    names.map(n => `<img src="file://${img}/${n}.svg" style="width:49%">`).join('') + '</body>');
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 400 }, colorScheme: dark ? 'dark' : 'light' });
  await p.goto('file://' + h); await p.screenshot({ path: out, fullPage: true });
  await b.close(); fs.unlinkSync(h);
})();
