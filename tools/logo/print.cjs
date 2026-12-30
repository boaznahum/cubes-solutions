// Both cheat sheets of a guide as they print, A4 with 15 mm margins: OUTDIR/cheat-sheet.pdf and OUTDIR/cheat-sheet-bw.pdf, to look at the logo on paper.
// Run from the repository root:  NODE_PATH=$(npm root -g) node tools/logo/print.cjs OUTDIR polaris-cube      then: pdftoppm -r 60 -png FILE.pdf NAME
const {chromium} = require('playwright');
const path = require('path');
const [out, guide] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  for (const f of ['cheat-sheet', 'cheat-sheet-bw']) {
    const p = await b.newPage();
    await p.goto('file://' + path.resolve('guides', guide, f + '.html'));
    await p.pdf({path: path.join(out, f + '.pdf'), format: 'A4', margin: {top: '15mm', bottom: '15mm', left: '15mm', right: '15mm'}});
  }
  await b.close();
})();
