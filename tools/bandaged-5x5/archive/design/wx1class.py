import pickle, io, contextlib, collections, itertools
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
NAMES=[name(s) for s in SL]
XM=[a+s for a in "RrLlFfBbMS" for s in ("","'","2")]
YM=[a+s for a in ["Uw","Dw","d","D","E"] for s in ("","'","2")]
def pos_of(seq):
    b=bseq(HOME,seq)
    if b is None: return None
    if any(b[i]!=HOME[i] for i in range(len(HOME)) if i not in WXI): return None
    try: pos=tuple(SL.index(slot(b[i])) for i in WXI)
    except ValueError: return None
    return pos
def cycles(pos):
    seen=set(); out=[]
    for i in range(8):
        if i in seen or pos[i]==i: continue
        c=[i]; j=pos[i]; seen.add(i)
        while j!=i: c.append(j); seen.add(j); j=pos[j]
        out.append(c)
    return out
Xs=[[a] for a in XM]+[[a,b] for a in XM for b in XM if a[0]!=b[0]]
Ys=[[a] for a in YM]+[[a,b] for a in YM for b in YM if a[:2]!=b[:2] and a[0]!=b[0]]
found={}
for X in Xs:
    for Y in Ys:
        for seq in (X+Y+inv(X)+inv(Y),):
            p=pos_of(seq)
            if p is None or p==tuple(range(8)): continue
            st=run_full(seq)
            if not frame_ok(st): continue
            cyc=cycles(p)
            key=tuple(sorted(tuple(NAMES[k] for k in c) for c in cyc))
            if key not in found or len(seq)<len(found[key]): found[key]=seq
pickle.dump(found,open('wx1.pkl','wb'))
def classes(key):
    return {n[-1] for c in key for n in c}
single=[(k,v) for k,v in found.items() if len(classes(k))==1]
print('total',len(found),'single-class',len(single))
for k,v in sorted(single,key=lambda kv:len(kv[1]))[:30]: print(k,'|',' '.join(v))
print('--- some double')
for k,v in sorted(found.items(),key=lambda kv:len(kv[1]))[:15]: print(k,'|',' '.join(v))
