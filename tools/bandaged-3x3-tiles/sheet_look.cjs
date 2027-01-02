// Both cheat sheets as an A4 PDF, and as a phone and a computer show them, to look at.   NODE_PATH=$(npm root -g) node tools/bandaged-3x3-tiles/sheet_look.cjs FOLDER
const { chromium } = require('playwright'), path = require('path'), out = process.argv[2];
(async () => {
  const b = await chromium.launch();
  await Promise.all(['cheat-sheet', 'cheat-sheet-bw'].map(async n => {
    const u = 'file://' + path.join(__dirname, '../../guides/bandaged-3x3-tiles', n + '.html');
    const p = await b.newPage({ viewport: { width: 1280, height: 800 } }); await p.goto(u);
    await p.screenshot({ path: `${out}/${n}-pc.png`, fullPage: true }); await p.pdf({ path: `${out}/${n}.pdf`, format: 'A4', printBackground: true });
    const m = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); await m.goto(u); await m.screenshot({ path: `${out}/${n}-ph.png`, fullPage: true });
  }));
  await b.close();
})();
