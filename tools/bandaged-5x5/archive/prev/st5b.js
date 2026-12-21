const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2,viewport:{width:640,height:330}});
require('fs').writeFileSync('tools/bandaged-5x5/archive/prev/st5b.html','<html><body style="margin:0;background:#fff"><img src="steps5b-right.svg" style="width:625px"></body></html>');
await p.goto('file://tools/bandaged-5x5/archive/prev/st5b.html');await p.waitForTimeout(300);
await p.screenshot({path:'tools/bandaged-5x5/archive/prev/steps5b-right.png',fullPage:true});await b.close();})();
