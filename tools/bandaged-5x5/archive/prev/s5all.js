const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:1,viewport:{width:960,height:1000}});
const d='file://guides/bandaged-5x5/img/';
const n=['x-row4-R','x-row4-L','x-white','t-row4','t-row3-R','t-row3-L','t-white'];
require('fs').writeFileSync('tools/bandaged-5x5/archive/prev/s5all.html','<html><body style="margin:0;background:#fff;display:flex;flex-wrap:wrap;align-items:flex-start"><img src="'+d+'goal5a.svg" style="width:200px">'+n.map(x=>`<img src="${d}s5a-${x}.svg" style="width:470px">`).join('')+'</body></html>');
await p.goto('file://tools/bandaged-5x5/archive/prev/s5all.html');await p.waitForTimeout(300);
await p.screenshot({path:'tools/bandaged-5x5/archive/prev/s5all.png',fullPage:true});await b.close();})();
