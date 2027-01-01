// Probe of the signs on the pieces of the 3x3 app (#266), from the review of 1.45: do the locks sit only on pieces that fit?
// Run from apps/beginner-3x3 of a version that has src/signs.js:   node ../../tools/beginner-3x3/signs_probe.mjs
const R=process.cwd()+'/';
const fs=await import('node:fs');
const {signs}=await import(R+'src/signs.js'),{script}=await import(R+'src/guide.js'),{Cube,SOLVED,squares,square}=await import(R+'src/cube.js'),{readPage}=await import(R+'src/page.js'),{simple}=await import(R+'src/simple.js');
const {cases}=readPage(fs.readFileSync(R+'../../guides/beginner-3x3/index.html','utf8')),rules={beginner:simple(cases),advanced:cases};
let seed=7;const rnd=k=>(seed=(seed*48271)%2147483647)%k,F='UDFBRL';const stat={};let ex={};
const fits=(c,p)=>[...p].every(f=>c.see(p,f)===c.colours[f+'22']);
for(let i=0;i<200;i++){const mix=Array.from({length:25},()=>F[rnd(6)]+['',"'",'2'][rnd(3)]).join(' '),way=i%2?'advanced':'beginner',l=script(new Cube(SOLVED).turn('z2 '+mix),rules[way],way,{from:'bank'});
 l.forEach((s,k)=>{for(const [w,c] of [['start',s.cube],['end',s.after]]){const g=signs(s.stage,c);for(const x of g){const p=['UB','UR','UF','UL','UBR','UFR','UFL','UBL'].find(p=>square(p,'U')===x.id);if(x.kind==='safe'&&!fits(c,p)){const key=`lock not fitting ${s.stage} ${w} ${way}`;stat[key]=(stat[key]||0)+1;ex[key]||={mix,page:k,title:s.title,n:l.length}}}}});}
console.log(stat,ex);
const b=script(new Cube(SOLVED).turn('z2 '+"R U R' U' F2 L D B' R2 U F' L2 D' R U2 B L' F D2 R' U' B2"),rules.beginner,'beginner',{from:'bank'});
b.forEach((s,k)=>{if(['up','sides','places','twist'].includes(s.stage))console.log(k,s.stage,JSON.stringify(s.title),s.turn.join(' '),'|',signs(s.stage,s.cube).map(x=>x.kind[0]).join(''),'->',signs(s.stage,s.after).map(x=>x.kind[0]).join(''))});
