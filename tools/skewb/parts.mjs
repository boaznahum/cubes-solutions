// What does each address of the app open: the case of the guide and its moves (#219)? To choose the link for a picture.   node tools/skewb/parts.mjs
const R=new URL('../../apps/skewb/',import.meta.url).pathname;const fs=await import('node:fs');
const {ready}=await import(R+'src/bank.js');const {readPage}=await import(R+'src/page.js');const {first,made}=await import(R+'src/way.js');const {pageOf}=await import(R+'src/link.js');
const bank=JSON.parse(fs.readFileSync(R+'cubes.json'));const {cases}=readPage(fs.readFileSync(R+'../../guides/skewb/index.html','utf8'));
console.log('rules',JSON.stringify(cases[0]));
for(const c of bank){const st=made([first(ready(c).colours,'beginner')],{beginner:cases,advanced:cases},'bank');
 for(const a of [1,2,3,4])for(let k=1;;k++){const i=pageOf(st,`${a}.${k}`);if(i<0)break;let next=pageOf(st,`${a}.${k+1}`);if(next<0){next=i;while(st[next]&&st[next].round===st[i].round&&st[next].stage===st[i].stage&&!st[next].done)next++}
  const g=st.slice(i,next);console.log(`${c.id} ${a}.${k} [${st[i].title}] `+g.map(s=>(s.rule?'<'+[s.rule.case,s.rule.at||'',s.rule.shows||''].join(' ')+'>':'')+(s.turn||[]).join(' ')).join(' | '))}}
