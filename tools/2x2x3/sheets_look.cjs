// Both cheat sheets as they print (A4 without its margins, above) and on a phone (below), and the guide page on a computer: three images to look at.
// Run from the repository root:  NODE_PATH=$(npm root -g) node tools/2x2x3/sheets_look.cjs OUTDIR
const {chromium} = require('playwright'), path = require('path');
const out = process.argv[2], dir = 'file://' + path.resolve('guides/2x2x3') + '/';
(async () => {
  const b = await chromium.launch();
  const shot = async (page, file, width, media, scheme = 'light') => {
    const p = await b.newPage({viewport: {width, height: 900}, deviceScaleFactor: media === 'print' ? 1.6 : 1, colorScheme: scheme});
    await p.emulateMedia({media});
    await p.goto(dir + page, {waitUntil: 'networkidle'});
    await p.screenshot({path: path.join(out, file), fullPage: true});
  };
  await Promise.all([shot('cheat-sheet.html', 'sheet-print.png', 680, 'print'), shot('cheat-sheet-bw.html', 'sheet-bw-print.png', 680, 'print'),
    shot('cheat-sheet.html', 'sheet-phone.png', 390, 'screen', 'dark'), shot('cheat-sheet-bw.html', 'sheet-bw-phone.png', 390, 'screen')]);
  await b.close();
})();
