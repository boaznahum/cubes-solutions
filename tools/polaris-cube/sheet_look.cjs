// Both Polaris cheat sheets as they print on A4: a PDF and a PNG of each, to look at. (One page or more: tools/cheat-sheet-fit.js.)
// NODE_PATH=$(npm root -g) node tools/polaris-cube/sheet_look.cjs OUTDIR
const {chromium} = require('playwright'), {execFileSync} = require('child_process'), path = require('path');
(async () => {
  const out = process.argv[2], b = await chromium.launch();
  for (const n of ['cheat-sheet', 'cheat-sheet-bw']) {
    const p = await b.newPage(), pdf = path.join(out, n + '.pdf');
    await p.goto('file://' + path.join(__dirname, '../../guides/polaris-cube', n + '.html'));
    await p.pdf({path: pdf, format: 'A4', printBackground: true});
    execFileSync('pdftoppm', ['-r', '90', '-png', pdf, path.join(out, n)], {stdio: 'ignore'});
  }
  await b.close();
})();
