// One picture as a sharp PNG, 720 wide at double size, to send to Boaz in the chat.
// NODE_PATH=$(npm root -g) node tools/shengshou-five-axis-5x5/one_picture.cjs IN.svg OUT.png
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:720,height:500},deviceScaleFactor:2});
await p.setContent('<body style="margin:8px;background:#fff"><img style="width:100%" src="data:image/svg+xml;base64,'+fs.readFileSync(process.argv[2]).toString('base64')+'">');await p.waitForTimeout(400);await p.screenshot({path:process.argv[3],fullPage:true});await b.close()})()
