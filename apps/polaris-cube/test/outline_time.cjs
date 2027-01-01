// How long one picture of the puzzle takes with 0, 1, 4 and 8 outlines (Step 1, #284), in milliseconds: [outlines, ms]. Without a graphics card a picture takes about a second.
//   NODE_PATH=$(npm root -g) node test/outline_time.cjs
const { open } = require('./site.cjs');
(async()=>{const site=await open('');const p=await site.page({viewport:{width:390,height:780},deviceScaleFactor:1,isMobile:true,hasTouch:true},{at:'',voice:false});
await p.click('#choose');await p.waitForSelector('#list button');await p.click('#list button');await p.waitForFunction(()=>globalThis.app&&app.steps.length);
console.log(await p.evaluate(async()=>{const i=app.steps.findIndex(s=>s.title==='The goal of Step 1'),s=app.steps[i],m=s.acts[0].marks;app.go(i);await new Promise(r=>setTimeout(r,300));const d=app.drawing,o=[];
const T=(n,l)=>{const t=performance.now();d.show(s.picture,l);d.g.getImageData(0,0,1,1);o.push([n,Math.round(performance.now()-t)]);};
for(let k=0;k<2;k++){T('0',[]);T('1',m.slice(0,1));T('4',m.slice(0,4));T('8',m);T('8 alpha0',m.map(x=>({...x,alpha:0})));}return JSON.stringify(o);}));process.exit(0);})();
