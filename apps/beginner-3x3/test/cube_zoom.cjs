// A corner of the cube, many times bigger, drawn large and as small as on a phone: to look for specks and cracks in the nets.   NODE_PATH=$(npm root -g) node test/cube_zoom.cjs OUT.png
const { open } = require('./site.cjs');
(async()=>{ const site=await open(''); const p=await site.page('',{viewport:{width:2000,height:1000},deviceScaleFactor:1});
await p.evaluate(async()=>{ const {Drawing}=await import('./src/draw.js'),{Cube,SOLVED}=await import('./src/cube.js'); document.body.replaceChildren(); document.body.style.cssText='margin:0;max-width:none;display:flex;image-rendering:pixelated;background:#fff';
 for (const w of [1600,320]) { const c=document.createElement('canvas'); c.style.width=w+'px'; document.body.append(c); c.style.flex='none'; const d=new Drawing(c); d.show(new Cube(SOLVED));
  const o=document.createElement('canvas'); o.width=o.height=1000; const g=o.getContext('2d'); g.imageSmoothingEnabled=false; const k=w/1600, z=420*k; g.drawImage(c,800*k,560*k,z,z,0,0,1000,1000); c.replaceWith(o); } });
await p.screenshot({path:process.argv[2]}); await site.close(); process.exit(0)})();
