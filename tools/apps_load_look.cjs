// Opens every app on a phone-size page, prints its errors and saves a picture of it and of its menu.
// From the repository root:   NODE_PATH=$(npm root -g) node tools/apps_load_look.cjs OUTDIR
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),root=process.cwd(),out=process.argv[2];
if(!out){console.error("usage: node tools/apps_load_look.cjs OUTDIR");process.exit(1);}
const T={html:'text/html',js:'text/javascript',css:'text/css',svg:'image/svg+xml',json:'application/json'};
(async()=>{const s=http.createServer((q,r)=>{let f=path.join(root,decodeURIComponent(q.url.split('?')[0]));if(f.endsWith('/'))f+='index.html';if(!fs.existsSync(f)){r.writeHead(404);return r.end();}r.writeHead(200,{'content-type':T[f.split('.').pop()]||'application/octet-stream'});r.end(fs.readFileSync(f));});await new Promise(r=>s.listen(0,r));const b=await chromium.launch();
for(const a of ['polaris-cube','2x2','skewb','bandaged-5x5-step2','bandaged-3x3-tiles','beginner-3x3']){const p=await(await b.newContext({viewport:{width:390,height:664},hasTouch:true,isMobile:true})).newPage(),e=[];p.on('pageerror',x=>e.push(x.message));p.on('console',m=>{if(m.type()==='error')e.push(m.text())});p.on('response',r=>{if(r.status()>=400)e.push(r.status()+' '+r.url())});
await p.goto(`http://localhost:${s.address().port}/apps/${a}/`);await p.waitForTimeout(3500);await p.screenshot({path:`${out}/${a}.png`});await p.click('#menuBtn');await p.waitForTimeout(500);await p.screenshot({path:`${out}/${a}-menu.png`});console.log(a,e.join(' | ')||'no errors',await p.locator('#menu .m-row').count());await p.context().close();}
await b.close();s.close();})();
