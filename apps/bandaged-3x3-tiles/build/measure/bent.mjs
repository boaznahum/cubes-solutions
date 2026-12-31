// How far photos bend from the nearest real cube, for good ones and for wrong ones: where the limits BENT and FAR (src/assemble.js) come from. node build/measure/bent.mjs good|swap|one|twice|turned N
const A='../../';
const { reader } = await import(A+'src/assemble.js'), { FACES } = await import(A+'src/cube.js'), { LINES, WAY, cell } = await import(A+'src/real.js'), { SOLVED, anyCube, random } = await import(A+'test/_solved.mjs');
const kind=process.argv[2], N=+process.argv[3]; const rnd=random(7), {assemble}=reader(SOLVED()), pick=n=>Math.floor(rnd()*n), some=(a,b)=>a+rnd()*(b-a);
const RGB={W:[208,208,190],B:[31,90,165],O:[226,100,35],Y:[205,206,40],G:[57,168,52],R:[190,52,51]};
const lin=v=>{v/=255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4},back=v=>Math.round(255*(v<=.0031308?v*12.92:1.055*Math.min(1,v)**(1/2.4)-.055));
const shoot=(cube,o={})=>[...FACES].map((f,p)=>{const long=cube.long(),way=WAY[pick(4)],id=k=>cell(f,way[k]),lamp=o.own?[some(.7,1.2),1,some(.6,1.1)].map(v=>v*some(.6,1.1)):[1,1,1];return{squares:way.map((_,k)=>{const b=some(.85,1.05),g=o.shine&&p===2&&k%3===0?some(.1,.4):0;return RGB[cube.colours[id(k)]].map((v,j)=>back(Math.min(1,lin(v)*b*lamp[j]+g)))}),joins:LINES.map(([a,b])=>[a,b,long[id(a)]===id(b)?.9:.05])}});
const res=[]; const say={sure:0,unsure:0,twice:0};
for(let i=0;i<N;i++){const c=anyCube(rnd);let ph;
 if(kind==='good')ph=shoot(c,{own:true,shine:true});
 if(kind==='swap'){const t=c.tiles,a=t[pick(20)],b=t.filter(x=>c.colours[x[0]]!==c.colours[a[0]])[pick(10)],x=c.copy();[x.colours[a[0]],x.colours[b[0]]]=[c.colours[b[0]],c.colours[a[0]]];[x.colours[a[1]],x.colours[b[1]]]=[c.colours[b[1]],c.colours[a[1]]];ph=shoot(x)}
 if(kind==='one'){const x=c.copy(),id=[...Object.keys(c.colours)].filter(d=>!c.long()[d]&&d.slice(1)!=='22')[pick(8)];x.colours[id]=[...'WBOYGR'].filter(q=>q!==c.colours[id])[pick(5)];ph=shoot(x)}
 if(kind==='twice'){ph=shoot(c);ph[1]=ph[0]}
 if(kind==='turned'){const x=c.copy();const m=[...'UDFBRL'].flatMap(f=>[f,f+"'",f+'2']).filter(m=>!c.blocked(m));x.turn(m[pick(m.length)]);const a=shoot(c),b=shoot(x);ph=a.map((p,k)=>k<3?p:b[k])}
 const r=assemble(ph); if(r.error){say.twice++;continue} res.push(r.bent); r.sure?say.sure++:say.unsure++; }
res.sort((a,b)=>a-b);const q=p=>res.length?res[Math.floor((res.length-1)*p)].toFixed(0):'-';console.log(kind,JSON.stringify(say),'bent min',q(0),'5%',q(.05),'50%',q(.5),'95%',q(.95),'max',q(1));
