// The guide's pictures as on a phone (338 or 358 px wide), from a folder of SVGs, on one page each of up to N pictures: to look at their words by eye (#289).
//   NODE_PATH=$(npm root -g) node tools/bandaged-5x5/pictures_look.cjs IMG_DIR OUT.png [dark] name.svg[:WIDTH] ...
const { chromium } = require('playwright'), path = require('path');
const [dir, out, ...rest] = process.argv.slice(2), dark = rest[0] === 'dark' && rest.shift();
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1140, height: 800 }, deviceScaleFactor: 2, colorScheme: dark ? 'dark' : 'light' });
  await p.goto('file://' + path.resolve(dir) + '/');
  await p.setContent(`<base href="file://${path.resolve(dir)}/"><body style="margin:6px;background:${dark ? '#1b1b19' : '#fff'};display:flex;flex-wrap:wrap;gap:12px;align-items:flex-start">`
    + rest.map(r => { const [n, w] = r.split(':'); return `<img src="${n}" style="width:${w || (n.startsWith('s2l') ? 338 : 358)}px;outline:1px solid #ccc">`; }).join(''));
  await p.evaluate(() => Promise.all([...document.images].map(i => i.decode()))); await p.screenshot({ path: out, fullPage: true }); await b.close();
})();
