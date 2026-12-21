const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2,viewport:{width:460,height:320}});
const d='file://guides/bandaged-5x5/img/';
require('fs').writeFileSync('tools/bandaged-5x5/archive/prev/g5b.html',`<html><body style="margin:0;background:#fff;display:flex;gap:20px;padding:10px"><img src="${d}goal5a.svg" style="width:200px"><img src="${d}goal5b.svg" style="width:200px"></body></html>`);
await p.goto('file://tools/bandaged-5x5/archive/prev/g5b.html');await p.waitForTimeout(300);
await p.screenshot({path:'tools/bandaged-5x5/archive/prev/goal5b.png',fullPage:true});await b.close();})();
