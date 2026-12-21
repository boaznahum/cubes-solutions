const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for (const [w,scheme,out] of [[900,'light','p5-desk.png'],[390,'dark','p5-phone.png']]){
const p=await b.newPage({viewport:{width:w,height:900},deviceScaleFactor:1,colorScheme:scheme});
await p.goto('file://guides/bandaged-5x5/index.html#step5b');await p.waitForTimeout(500);
const r=await p.evaluate(()=>{const a=document.getElementById('step5b').getBoundingClientRect(),z=document.getElementById('sources').getBoundingClientRect();return [a.top+scrollY,z.top+scrollY]});
await p.screenshot({path:out,fullPage:true,clip:{x:0,y:r[0]-10,width:w,height:Math.min(r[1]-r[0],w<500?2600:1800)}});await p.close();}
await b.close();})();
