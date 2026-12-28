// Pictures side by side on one sheet, on a light and on a dark page, to look at after a change.
//   NODE_PATH=$(npm root -g) node tools/cube-infra/pictures_look.cjs OUT WIDTH FILE.svg ...      makes OUT-light.png and OUT-dark.png
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
(async () => { const [out, w, ...files] = process.argv.slice(2), b = await chromium.launch(), shots = [];
  for (const scheme of ['light', 'dark']) { const p = await b.newPage({ viewport: { width: 1400, height: 200 }, colorScheme: scheme }); fs.writeFileSync(out + '.html', `<body style="margin:0;display:flex;flex-wrap:wrap;background:${scheme === 'dark' ? '#16171a' : '#fff'}">` + files.map(f => `<img src="file://${path.resolve(f)}" style="width:${w}px;margin:4px">`).join('')); await p.goto('file://' + out + '.html'); await p.waitForTimeout(500); await p.screenshot({ path: `${out}-${scheme}.png`, fullPage: true }); }
  await b.close(); })();
