// How many sentences of the app have no recorded clip yet, in English and Hebrew, and what recording them would cost: all, the introduction, the rest.   node tools/polaris-cube/voice_missing.mjs
import fs from 'fs'; import crypto from 'crypto';
const A='/home/user/cubes-solutions/apps/polaris-cube/';
const {sentences}=await import(A+'build/sentences.mjs'), {he,spoken}=await import(A+'src/he.js'), {lesson}=await import(A+'src/lesson.js'), {SAY}=await import(A+'src/say.js');
const h=t=>crypto.createHash('sha256').update(t).digest('hex').slice(0,10), has=d=>new Set(fs.readdirSync(A+d).map(f=>f.split('.')[0])), en=has('voice'), hb=has('voice/he'), l=sentences();
const moves=new Set([SAY.intro,...lesson('puzzle').flatMap(s=>s.acts.map(a=>a.say||a))]);
for (const [n,f] of [['all',()=>1],['introduction',t=>moves.has(t)],['the rest',t=>!moves.has(t)]]) { const L=l.filter(f), a=L.filter(t=>!en.has(h(t))), b=L.map(t=>spoken(he(t))).filter(t=>!hb.has(h(t))), c=x=>x.reduce((s,t)=>s+t.length,0); console.log(n,L.length,'missing',a.length,b.length,'letters',c(a),c(b),'$',((c(a)+c(b))*30/1e6).toFixed(3)); }
