// A part of the 2x2 page at phone width (390), from one heading to another, cut into 4 columns in one PNG.
// Run from the repository root:  NODE_PATH=$(npm root -g) node tools/2x2/part.cjs OUT.png one orient     (the ids of the two headings)
const { chromium } = require('playwright'), path = require('path');
(async () => {
  const [out, from, to] = process.argv.slice(2), N = 4, b = await chromium.launch(), p = await b.newPage({ viewport: { width: 390, height: 844 } });
  await p.goto('file://' + path.resolve('guides/2x2/index.html'));
  await p.waitForTimeout(800);
  const [y0, y1] = await p.evaluate(ids => ids.map(i => document.getElementById(i).getBoundingClientRect().top + scrollY), [from, to]);
  await p.setViewportSize({ width: 390, height: Math.ceil(y1) });
  const h = Math.ceil((y1 - y0) / N), cut = [];
  for (let i = 0; i < N; i++) cut.push((await p.screenshot({ fullPage: true, clip: { x: 0, y: y0 + i * h, width: 390, height: h } })).toString('base64'));
  await p.setViewportSize({ width: 1600, height: h });
  await p.setContent('<body style="margin:0;display:flex;gap:10px">' + cut.map(x => `<img src="data:image/png;base64,${x}">`).join(''));
  await p.waitForTimeout(300);
  await p.screenshot({ path: out });
  await b.close();
})();
