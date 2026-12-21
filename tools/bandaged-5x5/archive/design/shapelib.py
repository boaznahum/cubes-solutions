"""Commutators legal from the solved shape that keep frame, CW/MT pairs and all WX pairs in top slots."""
from lib1 import *
import pickle, collections
def effect(seq):
    b=bseq(HOME,seq)
    if b is None: return None
    if any(b[i]!=HOME[i] for i in range(len(HOME)) if i not in WXI): return None
    if any(slot(b[i]) not in TOP_SLOTS for i in WXI): return None
    st=run_full(seq)
    if not frame_ok(st): return None
    loc=m.where(st)
    moved=[p for p in m.POSITIONS if loc[p]!=p]
    if not moved: return None
    wx_moved=any(b[i]!=HOME[i] for i in WXI)
    kinds=collections.Counter(m.kind(p) for p in moved)
    return wx_moved, dict(kinds)
if __name__=="__main__":
    lib=collections.defaultdict(list)
    L1=ALL; L2=[[a,b] for a in ALL for b in ALL if a[0].lower()!=b[0].lower()]
    cands=[]
    for A in [[a] for a in ALL]:
        for B in [[b] for b in ALL]+L2:
            cands.append(A+B+inv(A)+inv(B))
    for A in L2:
        for B in [[b] for b in ALL]:
            cands.append(A+B+inv(A)+inv(B))
    print(len(cands),flush=True)
    seen=set()
    for seq in cands:
        e=effect(seq)
        if e is None: continue
        wx,k=e
        key=('wx' if wx else '')+'|'+','.join(f'{a}{b}' for a,b in sorted(k.items()))
        lib[key].append(seq)
    pickle.dump(dict(lib),open('shapelib.pkl','wb'))
    for k,v in sorted(lib.items(), key=lambda t:-len(t[1]))[:40]: print(len(v),k,' '.join(v[0]))
    