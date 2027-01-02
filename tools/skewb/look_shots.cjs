/** Pictures of the live guide (whole page, and dark) and of the live app (first screen, and each step) on a phone, to look at by eye.
 *  Run:  NODE_PATH=$(npm root -g) node tools/skewb/look_shots.cjs OUTDIR */
const {chromium,devices}=require('playwright');const S=process.argv[2];
(async()=>{const b=await chromium.launch();const U='https://boaznahum.github.io/cubes-solutions/';
const job=async(name,url,opt,f)=>{const c=await b.newContext(opt),p=await c.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));try{await p.goto(url,{waitUntil:'load',timeout:30000});await p.waitForTimeout(800);await f(p);}catch(e){er.push(e.message.slice(0,150))}console.log(name,er.join('|')||'ok');await c.close()};
const ph={viewport:{width:390,height:664},deviceScaleFactor:1,hasTouch:true,isMobile:true};
await Promise.all([
job('guide',U+'guides/skewb/',ph,async p=>{const h=await p.evaluate(()=>document.body.scrollHeight);console.log('guide h',h,'wide',await p.evaluate(()=>document.documentElement.scrollWidth));for(let y=0;y<h;y+=1500)await p.evaluate(y=>scrollTo(0,y),y),await p.waitForTimeout(60);await p.screenshot({path:S+'/g.png',fullPage:true})}),
job('guide-dark',U+'guides/skewb/',{...ph,colorScheme:'dark'},async p=>{await p.evaluate(()=>document.querySelector('#step4')?.scrollIntoView());await p.screenshot({path:S+'/gd.png'})}),
job('app',U+'apps/skewb/',ph,async p=>{await p.screenshot({path:S+'/a0.png'})}),
...[['c05','1.3'],['c05','2'],['c05','3'],['c02','4']].map(([c,s],i)=>job('app '+c+' '+s,U+`apps/skewb/#ready=${c}&step=${s}`,ph,async p=>{await p.waitForSelector('#guide:not([hidden])');await p.waitForTimeout(700);await p.screenshot({path:S+`/a${i+1}a.png`});for(let k=0;k<2;k++){await p.click('#next');await p.waitForTimeout(1500)}await p.screenshot({path:S+`/a${i+1}b.png`})}))]);
await b.close()})()
