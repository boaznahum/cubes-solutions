// A trial, not a test: does it help to take only the points of a sticker without the reflection? Not enough by itself (2026-12-26, test/sets/white-shine).
//   node test/glare_skip.mjs POINTS.json      POINTS.json: from test/glare.cjs DIR POINTS.json
import fs from 'node:fs'; import * as A from '../src/assemble.js';
const { seen, points } = JSON.parse(fs.readFileSync(process.argv[2])), Q=[6,3,0,7,4,1,8,5,2], around=s=>[0,1,2,3].reduce(l=>[...l,Q.map(i=>l[l.length-1][i]).join('')],[s]).slice(0,4);
const med=a=>a.slice().sort((x,y)=>x-y)[a.length>>1], lin=v=>(v/=255)<=.04045?v/12.92:((v+.055)/1.055)**2.4, un=v=>255*(v<=.0031308?v*12.92:1.055*v**(1/2.4)-.055);
const inner=l=>l.filter((_,n)=>Math.abs((n/13|0)-6)<5&&Math.abs(n%13-6)<5), m3=l=>[0,1,2].map(k=>med(l.map(p=>p[k])));
const low=(l,part)=>l.slice().sort((a,b)=>Math.min(...a)-Math.min(...b)).slice(0,Math.ceil(l.length*part));
const ways={ now:l=>m3(inner(l)), low50:l=>m3(low(inner(l),.5)), low25:l=>m3(low(inner(l),.25)), low10:l=>m3(low(inner(l),.1)), wide25:l=>m3(low(l,.25)), wide10:l=>m3(low(l,.1)), 
 sat25:l=>{const s=p=>Math.min(...p)/Math.max(1,Math.max(...p));return m3(inner(l).sort((a,b)=>s(a)-s(b)).slice(0,20));}, sat10w:l=>{const s=p=>Math.min(...p)/Math.max(1,Math.max(...p));return m3(l.slice().sort((a,b)=>s(a)-s(b)).slice(0,17));} };
for(const [n,f] of Object.entries(ways)){ const faces=points.map(g=>({squares:g.map(f)})), a=A.assemble(faces), sn=A.seen(faces);
 const ok=(a.cubes||[]).map(c=>[...'UDFBRL'].filter(F=>{const s=[1,2,3].flatMap(r=>[1,2,3].map(k=>c.colours[F+r+k])).join('');return !around(s).includes(seen.find(x=>x[4]===s[4]));}).join('')||'right');
 console.log(n.padEnd(8),(a.error||'').padEnd(7),'cubes',ok.join(' | '),' cost',a.cost?.toFixed(0),'moved',a.moved?.length||0,'unsure',a.unsure?.length,' alone wrong:',sn?sn.reduce((t,s,i)=>t+[...s].filter((c,k)=>c!==seen[i][k]).length,0):'-'); }
