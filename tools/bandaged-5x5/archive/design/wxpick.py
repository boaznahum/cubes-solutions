import pickle, io, contextlib, collections, itertools, sys
with contextlib.redirect_stdout(io.StringIO()):
    from lib1 import *
exec("\n".join(open('wx1class.py').read().split("\n")[3:30]))
MV=[a+s for a in ["R","L","F","B","D","Dw","Uw","Rw","Lw","Fw","Bw"] for s in ("","'","2")]
SLC=[a+s for a in "rlfbd" for s in ("","'","2")]
def al(mv): return mv.rstrip("'2")
As=[[a,b,c] for a in MV for b in MV for c in MV if al(a)!=al(b) and al(b)!=al(c)]+[[a,b] for a in MV for b in MV if al(a)!=al(b)]
res=collections.defaultdict(list)
for A in As:
    if bseq(HOME,A) is None: continue
    for s in SLC:
        seq=A+[s]+inv(A)
        p=pos_of(seq)
        if p is None or p==tuple(range(8)): continue
        cyc=cycles(p)
        if len(cyc)!=1 or len(cyc[0])!=2: continue
        key=tuple(sorted(NAMES[k] for k in cyc[0]))
        if key[0][-1]!=key[1][-1]: continue
        if not frame_ok(run_full(seq)): continue
        res[key].append(' '.join(seq))
for k in sorted(res): 
    print(k,len(res[k]))
    for s in sorted(res[k],key=len)[:12]: print('   ',s)
pickle.dump(dict(res),open('wxpick.pkl','wb'))
