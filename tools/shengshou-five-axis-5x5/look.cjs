// The guide's pictures on one white sheet, to look at a change; each with its name.
// NODE_PATH=$(npm root -g) node tools/shengshou-five-axis-5x5/look.cjs OUT.png COLUMNS a.svg [b.svg ...]
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:900}});
const [,,out,cols,...f]=process.argv;
await p.setContent('<body style="margin:0;background:#fff;display:grid;gap:8px;grid-template-columns:repeat('+cols+',1fr)">'+f.map(x=>'<div>'+x.split('/').pop()+'<img style="width:100%" src="data:image/svg+xml;base64,'+fs.readFileSync(x).toString('base64')+'"></div>').join(''));
await p.waitForTimeout(500);await p.screenshot({path:out,fullPage:true});await b.close()})()
