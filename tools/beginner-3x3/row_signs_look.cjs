// Review of 3x3 app 1.45 (#259, #266): pictures of a row page and of the signs, on three phone sizes.
// From the repository root:   NODE_PATH=$(npm root -g) node tools/beginner-3x3/row_signs_look.cjs OUTDIR
const {open}=require(process.cwd()+'/apps/beginner-3x3/test/site.cjs'),{devices}=require('playwright'),out=process.argv[2];
(async()=>{const site=await open('');
for(const [w,h,lang] of [[390,664,'en'],[320,568,'he'],[740,340,'en']]){const p=await site.page('',{...devices['iPhone 13'],viewport:{width:w,height:h},deviceScaleFactor:2});if(lang==='he')await p.click('#lang');
 // row page
 await p.evaluate(()=>{location.hash='#ready=c06&step=4a'});await p.waitForSelector('#guide:not([hidden])');await p.waitForTimeout(800);
 let found=null;const seen=[];
 for(let i=0;i<14&&!found;i++){const t=await p.textContent('#title');const n=t.trim().split(/\s+/).length;seen.push(t);if(n>=4&&/[RUF]/.test(t)){found=t;break;}
   await p.click('#next').catch(()=>{});await p.waitForTimeout(250);if(await p.isEnabled('#next')){}await p.waitForTimeout(600);}
 const said=new Set();const snap=[];for(let i=0;i<25;i++){said.add(await p.textContent('#subtitle'));if(i%5==0){await p.screenshot({path:`${out}/row-${w}-${i}.png`});}await p.waitForTimeout(500);}
 console.log(w,found,seen.length,[...said]);
 await p.click('#menuBtn');await p.screenshot({path:`${out}/menu-${w}.png`});await p.click('#menu [data-part=settings]');await p.waitForTimeout(300);await p.screenshot({path:`${out}/set-${w}.png`});await p.click('#menu [data-set=signs]');await p.screenshot({path:`${out}/setoff-${w}.png`});await p.keyboard.press('Escape');await p.waitForTimeout(500);await p.screenshot({path:`${out}/off-${w}.png`});console.log(p.errors);await p.context().close();}
await site.close();})();
