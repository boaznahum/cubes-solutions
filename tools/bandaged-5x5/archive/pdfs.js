const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  for (const [src, out] of [['index.html','bandaged-5x5-guide-preview.pdf'],['cheat-sheet.html','bandaged-5x5-cheat-sheet-preview.pdf']]) {
    await p.goto('file://guides/bandaged-5x5/' + src);
    await p.waitForTimeout(300);
    await p.pdf({path:'tools/bandaged-5x5/archive/' + out, format:'A4', printBackground:true});
  }
  await b.close();
})();
