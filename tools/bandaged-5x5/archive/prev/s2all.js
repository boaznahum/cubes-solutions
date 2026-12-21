const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:1,viewport:{width:960,height:1000}});
const d='file://guides/bandaged-5x5/img/';
const n=['standing-R','standing-L','lying-R','lying-L','flat-R','flat-L'];
require('fs').writeFileSync('tools/bandaged-5x5/archive/prev/s2all.html','<html><body style="margin:0;background:#fff;display:grid;grid-template-columns:1fr 1fr">'+n.map(x=>`<img src="${d}s2-${x}.svg" style="width:470px">`).join('')+'</body></html>');
await p.goto('file://tools/bandaged-5x5/archive/prev/s2all.html');await p.waitForTimeout(300);
await p.screenshot({path:'tools/bandaged-5x5/archive/prev/s2all.png',fullPage:true});await b.close();})();
