import pickle, io, contextlib, collections, itertools, sys
with contextlib.redirect_stdout(io.StringIO()):
    from lib1 import *
exec("\n".join(open('wx1class.py').read().split("\n")[3:30]))
FACE=[a+s for a in ["R","L","F","B","D","Rw","Lw","Fw","Bw","Dw","Uw"] for s in ("","'","2")]
SLC=[a+s for a in "rlfbd" for s in ("","'","2")]
As=[[a] for a in FACE]+[[a,b] for a in FACE for b in FACE if a[0]!=b[0]]
Ss=[[a] for a in SLC]+[[a,b] for a in SLC for b in SLC if a[0]!=b[0]]+[[a,b,c] for a in SLC for b in SLC for c in SLC if a[0]!=b[0] and b[0]!=c[0]]
found={}
for A in As:
    ba=bseq(HOME,A)
    if ba is None: continue
    for S in Ss:
        seq=A+S+inv(A)
        p=pos_of(seq)
        if p is None or p==tuple(range(8)): continue
        cyc=cycles(p)
        key=tuple(sorted(tuple(NAMES[k] for k in c) for c in cyc))
        if key not in found or len(seq)<len(found[key]): found[key]=seq
def classes(key): return {n[-1] for c in key for n in c}
print('total',len(found))
for k,v in sorted(found.items(),key=lambda kv:(len(classes(kv[0])),len(kv[1]))):
    ok=frame_ok(run_full(v))
    print(k,'|',' '.join(v), '' if ok else 'FRAME BROKEN')
pickle.dump(found,open('wxconj.pkl','wb'))
