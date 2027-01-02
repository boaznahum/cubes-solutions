// One stretch of the page on a phone, to look at: node tools/bandaged-3x3-tiles/part_shot.cjs OUT.png FROM-ID TO-ID   (ids of headings), cut in columns
const { chromium } = require('playwright'), path = require('path');
(async () => {
  const [out, a, z] = process.argv.slice(2), b = await chromium.launch(), p = await b.newPage({ viewport: { width: 390, height: 844 } });
  await p.goto('file://' + path.resolve(__dirname, '../../guides/bandaged-3x3-tiles/index.html')); await p.waitForLoadState('load');
  const [y0, y1] = await p.evaluate(ids => ids.map(i => document.getElementById(i).getBoundingClientRect().top + scrollY), [a, z]), H = 1700, shots = [];
  for (let y = y0; y < y1; y += H) shots.push((await p.screenshot({ fullPage: true, clip: { x: 0, y, width: 390, height: Math.min(H, y1 - y) } })).toString('base64'));
  await p.setViewportSize({ width: 400 * shots.length, height: H });
  await p.setContent('<body style="margin:0;display:flex;gap:10px;align-items:flex-start">' + shots.map(s => `<img src="data:image/png;base64,${s}">`).join(''));
  await p.screenshot({ path: out }); await b.close();
})();
