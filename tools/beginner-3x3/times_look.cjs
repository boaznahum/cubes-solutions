// To look at the pictures with a number at each place (#285): each with its caption as on a phone, and both cheat sheets as an A4 print.
//   NODE_PATH=$(npm root -g) node tools/beginner-3x3/times_look.cjs OUT      (OUT: a folder for the PNG and PDF files)
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
const out = process.argv[2], guide = 'file://' + path.resolve(__dirname, '../../guides/beginner-3x3') + '/';
if (!out) { console.error('say where: times_look.cjs OUT'); process.exit(1); }
fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
  await p.goto(guide + 'index.html');
  for (const n of ['times-round', 'times-twist']) {
    const f = p.locator(`figure:has(img[src*="${n}"])`);
    await f.scrollIntoViewIfNeeded();
    await p.waitForTimeout(300);
    await f.screenshot({ path: path.join(out, n + '.png') });
  }
  for (const s of ['cheat-sheet', 'cheat-sheet-bw']) {
    await p.goto(guide + s + '.html', { waitUntil: 'load' });
    await p.pdf({ path: path.join(out, s + '.pdf'), format: 'A4' });
  }
  await b.close();
  console.log('ok: 2 pictures, 2 sheets in ' + out);
})();
