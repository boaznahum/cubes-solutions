// What src/assemble.js of the 2x2x3 app makes of the colours that photo_rules.py kept: right, asked (new photos) or WRONG; how far the photos were bent, and the cost of the light.
//   node tools/2x2x3/photo_rules.mjs FILE.jsonl ...      ALL=1: the right ones too
import fs from 'node:fs'; import { Worker, isMainThread, parentPort, workerData } from 'node:worker_threads';
const A = '../../apps/2x2x3/src/';
if (isMainThread) {
  const sets=process.argv.slice(2).flatMap(f=>fs.readFileSync(f,'utf8').trim().split('\n').map(JSON.parse)), N=4, res=[]; let left=N;
  for(let n=0;n<N;n++) new Worker(new URL(import.meta.url),{workerData:sets.filter((_,i)=>i%N===n)}).on('message',m=>{res.push(...m); if(!--left){ const c={}; for(const r of res) c[r.how]=(c[r.how]||0)+1; for(const r of res.filter(r=>r.how!=='right'||process.env.ALL)) console.log(JSON.stringify(r)); console.log(JSON.stringify(c)); }});
} else {
  const { assemble, oneName } = await import(A+'assemble.js');
  parentPort.postMessage(workerData.map(s=>{ if(!s.faces) return {id:s.id,how:'noface'}; const r=assemble(s.faces.map((q,i)=>({cols:s.kind[i]==='lies'?3:2,squares:q,glare:s.glare?.[i]}))), t=oneName(s.truth), how=r.error||r.solvable===false?'asked':r.cubes.some(c=>oneName(c.colours)===t)?'right':'WRONG'; return {id:s.id,light:s.light,how,err:r.error,bend:r.bend&&+r.bend.toFixed(1),cost:r.cost&&+r.cost.toFixed(0),gap:r.gap&&+r.gap.toFixed(1),rival:r.rival===undefined?undefined:+r.rival.toFixed(1),hard:r.unsure?.length,shine:r.shine||undefined}; }));
}
