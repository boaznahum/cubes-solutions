const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:1,viewport:{width:1000,height:420}});
await p.setContent(`<html><body style="margin:0;background:#fff"><img src="file://guides/bandaged-5x5/img/${process.argv[2]}" style="width:980px"></body></html>`);
await p.goto('file://guides/bandaged-5x5/img/'+process.argv[2]);
await p.screenshot({path:process.argv[3]});await b.close();})();
