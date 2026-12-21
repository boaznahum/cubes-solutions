const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport:{width:1000,height:800}});
  for (const f of process.argv.slice(2)) {
    const html = 'tools/bandaged-5x5/archive/wrap.html';
    fs.writeFileSync(html, `<body style="margin:0;background:#fff"><img src="file://${f}" style="width:900px">`);
    await p.goto('file://' + html);
    await p.waitForTimeout(150);
    await p.screenshot({path: f.replace(/.*\//,'tools/bandaged-5x5/archive/shot-').replace('.svg','.png'), fullPage:true});
  }
  await b.close();
})();
