// Review of 3x3 app 1.45 (#259): the titles of the (R' D' R D) pages over 30 mixes.
// Run from apps/beginner-3x3:   node ../../tools/beginner-3x3/twist_titles.mjs
const R=process.cwd()+'/';const fs=await import('node:fs');
const {script}=await import(R+'src/guide.js'),{Cube,SOLVED}=await import(R+'src/cube.js'),{readPage}=await import(R+'src/page.js'),{simple}=await import(R+'src/simple.js');
const {cases}=readPage(fs.readFileSync(R+'../../guides/beginner-3x3/index.html','utf8')),rules={beginner:simple(cases),advanced:cases};
let seed=7;const rnd=k=>(seed=(seed*48271)%2147483647)%k,F='UDFBRL';let q={};
for(let i=0;i<30;i++){const mix=Array.from({length:25},()=>F[rnd(6)]+['',"'",'2'][rnd(3)]).join(' ');const l=script(new Cube(SOLVED).turn('z2 '+mix),rules.beginner,'beginner',{from:'bank'});l.forEach(s=>{if(s.stage==='twist'&&s.turn.join(' ').startsWith("R' D'")){q[s.turn.length+' '+s.title+' | '+(s.name||'')+' | '+(s.sum||'')]=1}});
 const one=l.filter(s=>s.stage==='cross'); }
console.log(Object.keys(q));
