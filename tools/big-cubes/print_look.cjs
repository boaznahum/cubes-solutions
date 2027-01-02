// The big cubes page and its two cheat sheets as they print on A4 (15 mm margins), and as they look on a phone in the dark: to look at.
//
//     NODE_PATH=$(npm root -g) node tools/big-cubes/print_look.cjs OUTFOLDER        writes NAME.pdf and NAME-phone.png for index, cheat-sheet, cheat-sheet-bw
const { chromium } = require('playwright'), path = require('path'), out = process.argv[2];
(async () => {
  const b = await chromium.launch(), m = '15mm';
  await Promise.all(['index', 'cheat-sheet', 'cheat-sheet-bw'].map(async n => {
    const u = 'file://' + path.resolve(__dirname, '../../guides/big-cubes', n + '.html');
    const a = await b.newPage(); await a.goto(u); await a.pdf({ path: path.join(out, n + '.pdf'), format: 'A4', margin: { top: m, bottom: m, left: m, right: m } });
    const p = await b.newPage({ viewport: { width: 390, height: 800 }, colorScheme: 'dark' });
    await p.goto(u); await p.screenshot({ path: path.join(out, n + '-phone.png'), fullPage: n !== 'index', ...(n === 'index' ? { clip: { x: 0, y: 0, width: 390, height: 8000 }, fullPage: true } : {}) });
  }));
  await b.close();
})();
