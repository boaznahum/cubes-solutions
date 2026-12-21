const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2,viewport:{width:760,height:330}});
const n=process.argv[2];
require('fs').writeFileSync(`tools/bandaged-5x5/archive/prev/${n}.html`,`<html><body style="margin:0;background:#fff"><img src="${n}.svg" style="width:760px;display:block"></body></html>`);
await p.goto(`file://tools/bandaged-5x5/archive/prev/${n}.html`);await p.waitForTimeout(300);
await p.screenshot({path:`tools/bandaged-5x5/archive/prev/${n}.png`});await b.close();})();
