// A look at the live app on a phone: the first pages of a ready cube at each step, as text, and every second one as a picture. To be looked at by eye.
//   NODE_PATH=$(npm root -g) node tools/bandaged-5x5/app_walk.cjs OUTDIR
const {chromium,devices}=require('playwright');const S=process.argv[2];
(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 13'],deviceScaleFactor:1,reducedMotion:'reduce'});
await Promise.all(['ready=c23&step=1.1','ready=c08&step=2.1','ready=c16&step=3.1','ready=c18&step=4.1','ready=c20&step=5.1','ready=c22&step=6.1'].map(async s=>{const q=await c.newPage();await q.goto('https://boaznahum.github.io/cubes-solutions/apps/bandaged-5x5-step2/#'+s);await q.waitForTimeout(2500);const out=[];let pics=0;const n=s.replace(/\W/g,'');
await q.click('#sound').catch(()=>{});
for(let i=0;i<11;i++){const t=await q.evaluate(()=>{const a=document.querySelector('main')||document.body;return a.innerText.replace(/\s+/g,' ')});out.push(t.replace(/^.*?Advanced/,'').slice(0,210));if(i%2==1&&pics<5)await q.screenshot({path:`${S}/w_${n}_${pics++}.png`});
await q.click('#fast',{timeout:1500}).catch(()=>{});await q.waitForTimeout(500);await q.click('#next',{timeout:1500}).catch(()=>{});await q.waitForTimeout(900)}
console.log('\n## '+s+'\n'+out.join('\n'))}));await b.close()})()
