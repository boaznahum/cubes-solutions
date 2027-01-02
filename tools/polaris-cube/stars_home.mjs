// Step 2, one ready cube (p07): which star is on which face, where each belongs, and what the engine answers when white is brought home first.   node tools/polaris-cube/stars_home.mjs
import fs from 'fs';
const A='/home/user/cubes-solutions/apps/polaris-cube/src/';
const {starsStep}=await import(A+'engine.js');const w=await import(A+'way.js');const b=await import(A+'bank.js');const {look}=await import(A+'see.js');const {step,CORNERS,nameOf}=await import(A+'cube.js');
const c=b.ready(JSON.parse(fs.readFileSync(A+'../cubes.json')).find(x=>x.id==='p07'));
const s=look(step(c,w.OPEN).next),F=[...'UDFBRL'],col=f=>{const l=CORNERS.map(nameOf).filter(n=>n.includes(f)).map(n=>[...n].map(x=>s[n+'.'+x]));return l[0].filter(x=>l.every(p=>p.includes(x)))};
console.log(F.map(f=>f+': star '+s[f]+', home of '+col(f)).join('\n'));
const home=Object.fromEntries(F.map(f=>[f,F.find(g=>col(g)[0]===s[f])]));console.log(home,starsStep(home,{white:F.find(f=>col(f)[0]==='W')}));
