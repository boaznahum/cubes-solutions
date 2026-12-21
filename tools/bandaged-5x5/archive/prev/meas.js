const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:703,height:942}});
await p.emulateMedia({media:'print'});
await p.goto('file://guides/bandaged-5x5/cheat-sheet.html');await p.waitForTimeout(500);
const r=await p.evaluate(()=>{const mm=x=>(x/96*25.4).toFixed(1);const out=[];
for(const e of document.querySelectorAll('h1,.cheat-card')){const r=e.getBoundingClientRect();out.push((e.querySelector('h2')||e).textContent.slice(0,20)+' top '+mm(r.top)+' h '+mm(r.height));}
out.push('main '+mm(document.querySelector('main').getBoundingClientRect().bottom));return out.join('\n')});
console.log(r);await b.close();})();
