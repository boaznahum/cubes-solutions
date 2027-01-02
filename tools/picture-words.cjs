// How large are the words inside the pictures (SVG) of a guide on a phone, 390 px wide? On the live site. It only measures: groups by size in px, with the commonest words (#287).
//   NODE_PATH=$(npm root -g) node tools/picture-words.cjs bandaged-5x5 [other-guide ...]
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
for(const g of process.argv.slice(2)){await p.goto('https://boaznahum.github.io/cubes-solutions/guides/'+g+'/');
const r=await p.evaluate(async()=>{const o=[];for(const i of document.querySelectorAll('img[src*=".svg"]')){const t=await(await fetch(i.src)).text();const d=new DOMParser().parseFromString(t,'image/svg+xml').documentElement;const vb=(d.getAttribute('viewBox')||'').split(/[ ,]+/).map(Number);const w=i.getBoundingClientRect().width;const k=w/(vb[2]||parseFloat(d.getAttribute('width')));
for(const x of d.querySelectorAll('text')){const f=parseFloat(x.getAttribute('font-size')||x.style.fontSize||(x.parentNode.getAttribute&&x.parentNode.getAttribute('font-size'))||d.getAttribute('font-size'));if(f&&x.textContent.trim())o.push([+(f*k).toFixed(1),x.textContent.trim().slice(0,24),i.src.split('/').pop().split('?')[0]])}}return o});
const by={};for(const [f,t,s] of r){const k=f<6?'<6':f<8?'6-8':f<10?'8-10':'10+';(by[k]=by[k]||{n:0,w:{},s:new Set()});by[k].n++;by[k].w[t]=(by[k].w[t]||0)+1;by[k].s.add(s)}
console.log('##',g,r.length);for(const k in by)console.log(k,by[k].n,'in',by[k].s.size,'pictures',Object.entries(by[k].w).sort((a,b)=>b[1]-a[1]).slice(0,7).join(' | '))}
await b.close()})()
