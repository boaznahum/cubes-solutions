import pickle, io, contextlib, collections, itertools, sys
with contextlib.redirect_stdout(io.StringIO()):
    from lib1 import *
exec("\n".join(open('wx1class.py').read().split("\n")[3:30]))
Xs=[[a,b,c] for a in XM for b in XM for c in XM if a[0]!=b[0] and b[0]!=c[0]]
Ys=[[a] for a in YM]
found={}
for X in Xs:
    bx=bseq(HOME,X)
    if bx is None: continue
    for Y in Ys:
        for seq in (X+Y+inv(X)+inv(Y),):
            p=pos_of(seq)
            if p is None or p==tuple(range(8)): continue
            st=run_full(seq)
            if not frame_ok(st): continue
            cyc=cycles(p)
            key=tuple(sorted(tuple(NAMES[k] for k in c) for c in cyc))
            if key not in found or len(seq)<len(found[key]): found[key]=seq
def classes(key): return {n[-1] for c in key for n in c}
print('total',len(found))
for k,v in sorted(found.items(),key=lambda kv:(len(classes(kv[0])),len(kv[1]))): print(k,'|',' '.join(v))
pickle.dump(found,open('wx1b.pkl','wb'))
