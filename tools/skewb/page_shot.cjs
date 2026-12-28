// A picture of a local page or SVG, 900 x 900, to look at it.   NODE_PATH=$(npm root -g) node tools/skewb/page_shot.cjs /whole/path/FILE OUT.png
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 900, height: 900 } }); await p.goto('file://' + process.argv[2]); await p.waitForTimeout(500); await p.screenshot({ path: process.argv[3] }); await b.close(); })();
