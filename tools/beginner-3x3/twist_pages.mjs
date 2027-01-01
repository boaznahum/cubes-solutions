// Review of 3x3 app 1.45 (#259): the titles of the (R' D' R D) pages over 60 mixes.
// Run from apps/beginner-3x3:   node ../../tools/beginner-3x3/twist_pages.mjs
const R=process.cwd()+'/';const fs=await import('node:fs');
const {script}=await import(R+'src/guide.js'),{Cube,SOLVED}=await import(R+'src/cube.js'),{readPage}=await import(R+'src/page.js'),{simple}=await import(R+'src/simple.js');
const {cases}=readPage(fs.readFileSync(R+'../../guides/beginner-3x3/index.html','utf8')),rules={beginner:simple(cases),advanced:cases};
let seed=7;const rnd=k=>(seed=(seed*48271)%2147483647)%k,F='UDFBRL',q={};
for(let i=0;i<60;i++){const mix=Array.from({length:25},()=>F[rnd(6)]+['',"'",'2'][rnd(3)]).join(' ');for(const s of script(new Cube(SOLVED).turn('z2 '+mix),rules.beginner,'beginner',{from:'bank'}))if(s.stage==='twist'&&s.title.startsWith("R' D'"))q[`${s.turn.length} turns | ${s.title} | ${s.sum}`]=(q[`${s.turn.length} turns | ${s.title} | ${s.sum}`]||0)+1;}
console.log(q);
