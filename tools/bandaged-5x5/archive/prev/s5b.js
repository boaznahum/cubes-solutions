const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2,viewport:{width:980,height:400}});
const d='file://guides/bandaged-5x5/img/';
require('fs').writeFileSync('tools/bandaged-5x5/archive/prev/s5b.html',`<html><body style="margin:0;background:#fff;display:flex;flex-wrap:wrap;align-items:flex-start;gap:6px;padding:6px"><img src="${d}goal5b.svg?r=${Date.now()}" style="width:200px"><div><img src="${d}s5b-right.svg?r=1" style="width:470px;display:block"><img src="${d}s5b-left.svg?r=1" style="width:470px;display:block"></div></body></html>`);
await p.goto('file://tools/bandaged-5x5/archive/prev/s5b.html');await p.waitForTimeout(300);
await p.screenshot({path:'tools/bandaged-5x5/archive/prev/s5b.png',fullPage:true});await b.close();})();
