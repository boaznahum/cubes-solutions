// One picture of three cubes as apps/4x4/src/draw.js draws them: solved, mixed with outlines, an inner layer on its way. To look at after a change of render.js.   node tools/4x4/app_cubes.cjs OUT.png
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..', '..'), PAGE = `<!doctype html><body style="margin:0;background:#fff"><canvas id=a style="width:390px;height:400px"></canvas><canvas id=b style="width:390px;height:400px"></canvas><canvas id=c style="width:390px;height:400px"></canvas>
<script type=module>
import {Drawing} from '/apps/4x4/src/draw.js';import {Cube,SOLVED} from '/apps/4x4/src/cube.js';
const mk=(id,c,m,t,arr)=>{const d=new Drawing(document.getElementById(id));if(arr)d.arrows=arr;d.show(c,m,t);return d};
const c=new Cube(SOLVED).turn("R U2 f L' d r F2 u B l' D");
mk('a',new Cube(SOLVED),[]);mk('b',c,[{ids:['D22'],colour:'orange'},{ids:['F22'],colour:'cyan'},{at:'UF',colour:'orange'}]);mk('c',c,[],{axis:0,layers:[1],angle:.5});window.ok=1;
</script>`;
const server = http.createServer((q, r) => { const send = (b, t) => { r.writeHead(b ? 200 : 404, { 'content-type': t }); r.end(b || ''); }; if (q.url === '/') send(PAGE, 'text/html'); else fs.readFile(path.join(ROOT, q.url), (e, b) => send(e ? null : b, 'text/javascript')); });
(async () => {
  await new Promise(r => server.listen(0, r)); const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1180, height: 410 } }); p.on('pageerror', e => console.log(e.message));
  await p.goto(`http://localhost:${server.address().port}/`); await p.waitForFunction('window.ok', { timeout: 20000 }); await p.screenshot({ path: process.argv[2] }); await b.close(); server.close();
})();
