// A trial, not a test: each sticker is one of the cube's own six centre colours, darker or lighter, plus white shine. The app does it since 1.6 (`shining` in src/assemble.js, issue 134); this was the first try.
// 2026-12-26, test/sets/white-shine: every square right with the first two settings, not with the others. Not tried on the other sets.
//   node test/glare_shine.mjs POINTS.json      POINTS.json: from test/glare.cjs DIR POINTS.json
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path';
const src = new URL('../src/', import.meta.url).pathname, tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'shine-'));      // a copy of src that also exports what is inside assemble.js
fs.cpSync(src, tmp + '/apps/x/src', { recursive: true }); fs.cpSync(src + '../../shared', tmp + '/apps/shared', { recursive: true }); fs.writeFileSync(tmp + '/package.json', '{"type":"module"}'); fs.appendFileSync(tmp + '/apps/x/src/assemble.js', '\nexport { judged, labOf, linear };\n');
const A = await import(tmp + '/apps/x/src/assemble.js'); fs.rmSync(tmp, { recursive: true });
const { seen, points } = JSON.parse(fs.readFileSync(process.argv[2])), Q=[6,3,0,7,4,1,8,5,2], around=s=>[0,1,2,3].reduce(l=>[...l,Q.map(i=>l[l.length-1][i]).join('')],[s]).slice(0,4), CS=[...'YWBGRO'];
const med=a=>a.slice().sort((x,y)=>x-y)[a.length>>1], inner=l=>l.filter((_,n)=>Math.abs((n/13|0)-6)<5&&Math.abs(n%13-6)<5), m3=l=>[0,1,2].map(k=>med(l.map(p=>p[k])));
const least=(l,part)=>m3(l.slice().sort((a,b)=>Math.min(...a)-Math.min(...b)).slice(0,Math.ceil(l.length*part)));
const D=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2]);
const a0=A.assemble(points.map(g=>({squares:g.map(l=>m3(inner(l)))})));
for (const part of [1,.5,.25]) for (const [PA,PG] of [[4,10],[8,20],[12,40],[20,60]]) {
  const sq=points.map(g=>g.map(l=>A.linear(least(inner(l),part)))), centre=seen.map(s=>s[4]);
  let ref=Object.fromEntries(CS.map(c=>[c,sq[centre.indexOf(c)][4]])); const top=Math.max(...ref.W), W=ref.W.map(v=>v/top);
  const dist=(v,c)=>{ let b=45; for(let la=-1.2;la<=1.21;la+=.15){const a=Math.exp(la);for(let g=0;g<=.81;g+=.04){const p=[0,1,2].map(k=>Math.min(1,ref[c][k]*a+g*W[k]*(1)));const d=D(A.labOf(v),A.labOf(p))+PA*Math.abs(la)+(c==='W'?0:PG*g);if(d<b)b=d;}}return b;};
  const look=sq.map((g,i)=>g.map((v,k)=>Object.fromEntries(CS.map(c=>[c,k===4?(c===centre[i]?0:45):dist(v,c)]))));
  const alone=look.map((g,i)=>g.map((d,k)=>k===4?centre[i]:CS.reduce((a,b)=>d[b]<d[a]?b:a)).join('')), a=A.judged([[look,centre]]);
  const ok=(a.cubes||[]).map(c=>[...'UDFBRL'].filter(F=>{const s=[1,2,3].flatMap(r=>[1,2,3].map(k=>c.colours[F+r+k])).join('');return !around(s).includes(seen.find(x=>x[4]===s[4]));}).join('')||'right');
  console.log(part,PA,PG,a.error||'',ok.length,'cubes:',[...new Set(ok)].join('|'),'cost',a.cost?.toFixed(0),'strain',a.strain,'alone wrong',alone.map((s,i)=>[...s].map((c,k)=>c!==seen[i][k]?`${i+1}.${k+1}${seen[i][k]}>${c}`:'').filter(Boolean).join(' ')).filter(Boolean).join(' '));
}
