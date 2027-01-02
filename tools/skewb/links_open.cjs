/** Opens every link of the guide into the app on the live site (#219), phone size: prints what the page says, and one sheet of pictures.
 *  Run:  NODE_PATH=$(npm root -g) node tools/skewb/links_open.cjs OUT.png */
const {chromium}=require('playwright'),fs=require('fs');(async()=>{
const h=[...new Set([...fs.readFileSync(require('path').join(__dirname,'../../guides/skewb/index.html'),'utf8').matchAll(/apps\/skewb\/(#ready=[^"]*)">([^<]*)/g)].map(m=>m[1].replace('&amp;','&')+'~'+m[2]))];
const b=await chromium.launch(process.env.HTTPS_PROXY?{proxy:{server:process.env.HTTPS_PROXY}}:{});const pics=[];
await Promise.all([0,1,2].map(async k=>{for(let i=k;i<h.length;i+=3){const [u,t]=h[i].split('~');const c=await b.newContext({viewport:{width:390,height:780},hasTouch:true,isMobile:true});const p=await c.newPage();await p.goto('https://boaznahum.github.io/cubes-solutions/apps/skewb/'+u);await p.waitForTimeout(6000);const txt=(await p.evaluate(()=>document.body.innerText)).replace(/\s+/g,' ');pics[i]=[u+' '+t,(await p.screenshot()).toString('base64'),txt.slice(0,260)];await c.close()}}));
pics.forEach(x=>console.log(x[0],'=>',x[2]));
const p=await b.newPage({viewport:{width:1500,height:900}});await p.setContent('<body style="margin:4px;font:11px sans-serif">'+pics.map(x=>`<div style="display:inline-block;width:240px;margin:3px">${x[0]}<img style="width:240px;display:block" src="data:image/png;base64,${x[1]}"></div>`).join(''));await p.screenshot({path:process.argv[2],fullPage:true});await b.close()})()
