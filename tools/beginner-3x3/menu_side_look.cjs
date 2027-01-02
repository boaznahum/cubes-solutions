// Review of 3x3 app 1.45 (#272): on a phone held sideways, does the menu with Settings scroll, and can About be tapped?
// From the repository root:   NODE_PATH=$(npm root -g) node tools/beginner-3x3/menu_side_look.cjs
const {open}=require(process.cwd()+'/apps/beginner-3x3/test/site.cjs');
(async()=>{const s=await open('');const p=await s.page('',{viewport:{width:740,height:340},hasTouch:true,isMobile:true});await p.click('#menuBtn');await p.click('#menu [data-part=settings]');
console.log(await p.evaluate(()=>{const m=document.getElementById('menu');return [...m.querySelectorAll('*'),m].filter(e=>e.scrollHeight>e.clientHeight+2&&/auto|scroll/.test(getComputedStyle(e).overflowY)).map(e=>e.id||e.className)}));
await p.click('#menu [data-part=about]').then(()=>console.log('About can be tapped'),e=>console.log(e.message));await s.close();})();
