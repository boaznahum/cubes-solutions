"""How near are two photos of the same face, and two of different faces? For each pair, the better way round: lines that differ, how far the 7th, 8th and 9th nearest square is, the tint of the light between them. For alike() in src/assemble.js.
    python3 build/measure/same_face_pairs.py      40 seconds"""
import json, os, random, subprocess, sys, tempfile  # noqa: E401
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../test"))
from photos import *
from concurrent.futures import ThreadPoolExecutor
S=os.path.join(HERE,"../../beginner-3x3/test/sets")
js='''import fs from 'node:fs';import {findFace,readFace} from '%s/../src/photos.js';import {WAY} from '%s/../src/real.js';import {linear,under,labOf,far} from '%s/../../shared/light.js';
const fs6=process.argv.slice(1).map(f=>{const b=fs.readFileSync(f),im={data:b.subarray(8),w:b.readUInt32LE(0),h:b.readUInt32LE(4)};return readFace(im,findFace(im).q)});
const med=l=>l.sort((a,b)=>a-b)[4];const out=[];
for(let i=0;i<fs6.length;i++)for(let j=0;j<i;j++){const a=fs6[j],b=fs6[i],p=a.squares.map(linear),q=b.squares.map(linear),line=Object.fromEntries(b.joins.map(([x,y,g])=>[Math.min(x,y)+'-'+Math.max(x,y),g>.45]));let best=null;for(const w of WAY){const L=[0,1,2].map(c=>Math.max(.01,med(p.map((v,k)=>v[c]/Math.max(.004,q[w[k]][c])))));const tint=Math.abs(Math.log(L[0]/L[1]))+Math.abs(Math.log(L[2]/L[1]));const ds=p.map((v,k)=>far(labOf(under(v,L)),labOf(q[w[k]]))).sort((a,b)=>a-b);const bends=a.joins.filter(([x,y,g])=>g>.45!==line[Math.min(w[x],w[y])+'-'+Math.max(w[x],w[y])]).length;const s=bends*8+ds[6]+ds[7]+tint*8;if(!best||s<best[0])best=[s,bends,ds[6].toFixed(0),ds[7].toFixed(0),ds[8].toFixed(0),tint.toFixed(2)]}out.push([j+1,i+1,...best.slice(1)].join(' '))}
console.log(out.join(' | '))'''%(HERE,HERE,HERE)
def go(j):
    name,files=j; rnd=random.Random(5)
    with tempfile.TemporaryDirectory() as d:
        o=[]
        for i,(f,ks) in enumerate(files):
            im=ImageOps.exif_transpose(Image.open(f)).convert("RGB")
            for k in ks: im=KINDS[k](im,rnd)
            o.append(d+'/'+str(i)); raw(im,o[-1])
        return name,subprocess.run(["node","--input-type=module","-e",js,*o],capture_output=True,text=True)
J=[]
P=[os.path.join(TOOLS,"photos",f"scrambled-{m}.jpg") for m in MIDDLES]
for f,m in zip(P,MIDDLES):
    J.append(("TWICE "+m,[(f,[]),(f,["dark","turned"])])); J.append(("TWICE warm "+m,[(f,[]),(f,["warm"])])); J.append(("TWICE side "+m,[(f,["cold"]),(f,["from the side"])]))
J.append(("six scrambled",[(f,[]) for f in P]))
for s in ("black-shine","white-shine"):
    for h in ([],["warm"]): J.append((s+str(h),[(os.path.join(S,s,f"{i}.jpg"),h) for i in range(1,7)]))
with ThreadPoolExecutor(4) as p:
    for n,r in p.map(go,J): print(n,'::',r.stdout.strip() or r.stderr[-300:])
