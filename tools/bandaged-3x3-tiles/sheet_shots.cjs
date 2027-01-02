// Both cheat sheets to look at: node tools/bandaged-3x3-tiles/sheet_shots.cjs OUTDIR
// -> cheat-sheet.pdf, cheat-sheet-bw.pdf (A4), and as a phone shows them: ...-390-light.png, ...-320-dark.png. Says so when one is too wide.
const { chromium } = require('playwright'), path = require('path');
(async () => {
  const out = path.resolve(process.argv[2]), b = await chromium.launch();
  for (const n of ['cheat-sheet', 'cheat-sheet-bw']) {
    const url = 'file://' + path.resolve(__dirname, '../../guides/bandaged-3x3-tiles', n + '.html');
    for (const [w, colorScheme] of [[390, 'light'], [320, 'dark']]) {
      const p = await b.newPage({ viewport: { width: w, height: 900 }, colorScheme });
      await p.goto(url); await p.waitForLoadState('load');
      const wide = await p.evaluate(() => document.documentElement.scrollWidth);
      console.log(`${n} ${w}: ${wide > w ? 'TOO WIDE: ' + wide : 'ok'}`);
      await p.screenshot({ path: `${out}/${n}-${w}-${colorScheme}.png`, fullPage: true });
      if (w === 390) await p.pdf({ path: `${out}/${n}.pdf`, format: 'A4', printBackground: true });
      await p.close();
    }
  }
  await b.close();
})();
