const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2,viewport:{width:960,height:340}});
for (const n of process.argv.slice(2)){await p.goto('file://tools/bandaged-5x5/archive/prev/'+n+'.svg');
await p.screenshot({path:'tools/bandaged-5x5/archive/prev/'+n+'.png',fullPage:true});}
await b.close();})();
