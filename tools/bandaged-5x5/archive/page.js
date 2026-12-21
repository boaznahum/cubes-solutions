const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [name, w, dark] of [['phone', 390, false], ['dark', 390, true]]) {
    const p = await b.newPage({viewport:{width:w,height:800}, colorScheme: dark?'dark':'light'});
    await p.goto('file://guides/bandaged-5x5/index.html');
    await p.waitForTimeout(400);
    await p.screenshot({path:`tools/bandaged-5x5/archive/page-${name}.png`, fullPage:true});
  }
  const p = await b.newPage({viewport:{width:900,height:800}});
  await p.goto('file://guides/bandaged-5x5/cheat-sheet.html');
  await p.emulateMedia({media:'print'});
  await p.pdf({path:'tools/bandaged-5x5/archive/cheat.pdf', format:'A4', margin:{top:'15mm',bottom:'15mm',left:'15mm',right:'15mm'}});
  await b.close();
})();
