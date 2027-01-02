// Prints every case of the 4x4's own part that the app reads from the guides, with its moves, for both ways.   node tools/4x4/app_cases.mjs
import fs from 'fs';const R = new URL('../../', import.meta.url).pathname;
const {readPages}=await import(R+'apps/4x4/src/page.js');const {rulesOf}=await import(R+'apps/4x4/src/simple.js');
const rd=n=>fs.readFileSync(R+`guides/${n}/index.html`,'utf8');
const p=readPages({'4x4':rd('4x4'),'big-cubes':rd('big-cubes'),'beginner-3x3':rd('beginner-3x3')});
for(const w of ['beginner','advanced']){const r=rulesOf(p,w);console.log(w);for(const c of r.cases)console.log(JSON.stringify(c));console.log(r.cases3.length, w==='beginner'?JSON.stringify(r.cases3[0]):'')}
