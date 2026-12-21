from lib1 import *
import pickle, sys
from multiprocessing import Pool
SL=[slot(HOME[i]) for i in WXI]
L2=[[a,b] for a in ALL for b in ALL if a[0].lower()!=b[0].lower()]
L1=[[a] for a in ALL]
def perm_of(b):
    pos=[SL.index(slot(b[i])) if slot(b[i]) in SL else -1 for i in WXI]
    return pos
def work(Ai):
    A=AS[Ai]; res=[]
    bA=bseq(HOME,A)
    if bA is None: return res
    for B in BS:
        bAB=bseq(bA,B)
        if bAB is None: continue
        b=bseq(bAB,inv(A))
        if b is None: continue
        b=bseq(b,inv(B))
        if b is None: continue
        if any(b[i]!=HOME[i] for i in range(len(HOME)) if i not in WXI): continue
        pos=perm_of(b)
        if -1 in pos: continue
        mv=[(i,pos[k]) for k,i in enumerate(range(8)) if pos[k]!=k]
        if not mv: continue
        bad={frozenset({0,7}),frozenset({3,4}),frozenset({1,6}),frozenset({2,5})}
        if len(mv)==2 and frozenset(x for x,_ in mv) in bad: continue
        if len(mv)==4:
            # double opposite swap
            s=set(frozenset({a,c}) for a,c in mv)
            if s<=bad: continue
        seq=A+B+inv(A)+inv(B)
        st=run_full(seq)
        if not frame_ok(st): continue
        res.append((tuple(pos),seq))
    return res
AS=L1+L2; BS=L1+L2
if __name__=="__main__":
    out=[]
    with Pool() as pool:
        for i,r in enumerate(pool.imap_unordered(work, range(len(AS)), chunksize=8)):
            out+=r
            if r: print(len(out), r[0][0], ' '.join(r[0][1]), flush=True)
    pickle.dump(out,open('wxops.pkl','wb')); print('done',len(out))
