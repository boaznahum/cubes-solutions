// Which lines are read wrong on the faces of hard_faces.py (a black line seen as a long tile, or the other way), with their colours; and how bright the darkest long tile and the brightest black lines are.   node build/measure/lines.mjs FACES.json
import fs from 'node:fs';
import { reader } from '../../src/assemble.js';
import { FACES } from '../../src/cube.js';
import { WAY, cell } from '../../src/real.js';
import { SOLVED } from '../../test/_solved.mjs';
const {assemble}=reader(SOLVED()); let L=[],D=[];
for(const {kind,cube,i,faces} of JSON.parse(fs.readFileSync(process.argv[2]))){const r=assemble(faces);if(!r.cube)continue;const long=r.cube.long();
 for(const f of FACES){const ph=r.seen[f].photo,F=faces[ph],w=WAY[r.ways[f]];F.joins.forEach(([a,b,v],l)=>{const is=long[cell(f,w[a])]===cell(f,w[b]);(is?L:D).push(v);if(is!==(v>.45))console.log(kind,cube,i,f,`${a}-${b}`,v.toFixed(2),is?'LONG':'line',F.squares[a].join(),F.squares[b].join(),'mid',F.squares[4].join())})}}
L.sort((a,b)=>a-b);D.sort((a,b)=>b-a);console.log('long lowest',L.slice(0,8).map(x=>x.toFixed(2)).join(' '),'of',L.length);console.log('line highest',D.slice(0,50).map(x=>x.toFixed(2)).join(' '),'of',D.length);
