const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2,viewport:{width:960,height:700}});
const d='file://guides/bandaged-5x5/img/';
require('fs').writeFileSync('tools/bandaged-5x5/archive/prev/s5one.html','<html><body style="margin:0;background:#fff;display:flex;flex-wrap:wrap">'+['x-row4-L','t-row3-R','t-row3-L'].map(x=>`<img src="${d}s5a-${x}.svg" style="width:470px">`).join('')+["x-row4-R","t-row4"].map(x=>`<img src="${d}cheat-s5a-${x}.svg" style="width:390px">`).join("")+'</body></html>');
await p.goto('file://tools/bandaged-5x5/archive/prev/s5one.html');await p.waitForTimeout(300);
await p.screenshot({path:'tools/bandaged-5x5/archive/prev/s5one.png',fullPage:true});await b.close();})();
