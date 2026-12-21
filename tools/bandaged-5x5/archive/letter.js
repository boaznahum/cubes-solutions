const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://guides/bandaged-5x5/cheat-sheet.html');
  await p.addStyleTag({content: '@page { margin: 15mm !important; }'});
  await p.pdf({path:'tools/bandaged-5x5/archive/letter.pdf', format:'Letter', printBackground:true});
  await b.close();
})();
