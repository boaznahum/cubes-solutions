// Pictures of the apps as they are on a phone, for a new design, and where their parts stand (x, y, width, height).
//   python3 -m http.server 8123 &      in the root of the repository; end it afterwards
//   node tools/designer/app_look.cjs FOLDER      -> FOLDER/g390.png ...: g: the 3x3 in the guiding, h: its first screen, p: "Turn it" of the Polaris; the number is the width
const { chromium }=require('playwright');(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']});const S=process.argv[2];
const go=async(n,w,h,url,f)=>{const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1,hasTouch:true,isMobile:true});await p.goto('http://localhost:8123/apps/'+url);await p.waitForTimeout(3500);if(f)await f(p);await p.waitForTimeout(3000);await p.screenshot({path:`${S}/${n}.png`});
console.log(n,JSON.stringify(await p.evaluate(()=>['cubebox','cube','bar','rolled','live','buttons'].map(i=>{const e=document.getElementById(i);if(!e||!e.offsetWidth)return null;const r=e.getBoundingClientRect();return [i,Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)]}).filter(Boolean))));await p.close()};
const q='beginner-3x3/index.html#ready=c06&step=2.2';
await go('g390',390,760,q);await go('g667',667,331,q);await go('g320',320,568,q);
const pl=async p=>{await p.click('#free')};await go('p390',390,760,'polaris-cube/index.html',pl);await go('p667',667,331,'polaris-cube/index.html',pl);
await go('h390',390,760,'beginner-3x3/index.html');
await b.close()})()
