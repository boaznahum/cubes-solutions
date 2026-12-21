import pickle, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from lib1 import *
SL=[slot(HOME[i]) for i in WXI]
def name(s):
    (x,y,z),_=s
    if z==2: f,side='blue', 'L' if x<0 else 'R'
    elif z==-2: f,side='green','L' if x>0 else 'R'
    elif x==2: f,side='red','L' if z>0 else 'R'
    else: f,side='orange','L' if z<0 else 'R'
    return f+'-'+side
print([name(s) for s in SL])
ops=pickle.load(open('wxops.pkl','rb'))
def cycles(pos):
    seen=set(); out=[]
    for i in range(8):
        if i in seen or pos[i]==i: continue
        c=[i]; j=pos[i]; seen.add(i)
        while j!=i: c.append(j); seen.add(j); j=pos[j]
        out.append(c)
    return out
res={}
for pos,seq in ops:
    cyc=cycles(pos)
    key=tuple(tuple(name(SL[k]) for k in c) for c in cyc)
    s=' '.join(seq)
    if key not in res or len(seq)<len(res[key].split()): res[key]=s
for k,v in sorted(res.items(), key=lambda kv:(len(kv[0]),sum(len(c) for c in kv[0]),len(kv[1]))):
    print(k, '|', v)
