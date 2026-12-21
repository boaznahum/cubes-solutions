const { chromium } = require('playwright'); const fs=require('fs');
(async () => {
  const [,, out, width, ...files] = process.argv;
  const b = await chromium.launch(); const p = await b.newPage({viewport:{width:+width,height:400}, deviceScaleFactor:1});
  const html = '<body style="margin:8px;background:#fff">' + files.map(f=>`<div style="margin:6px 0"><img src="file://${f}" style="max-width:${width-20}px"></div>`).join('') + '</body>';
  fs.writeFileSync('tools/bandaged-5x5/archive/prev/_v.html', html);
  await p.goto('file://tools/bandaged-5x5/archive/prev/_v.html'); await p.waitForTimeout(400);
  await p.screenshot({path: out, fullPage: true}); await b.close();
})();
