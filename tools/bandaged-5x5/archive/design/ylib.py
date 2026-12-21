"""Insertion algorithms for step 2 (only the yellow layer kept): BFS in a clean context."""
import pickle, collections, sys
from lib1 import *
from cases import case
MOVES=[f+s for f in "DRLFB" for s in ("","'","2")]+[f+s for f in "drlfb" for s in ("","'","2")]+["Dw","Dw'","Dw2"]
PM={mv:m.perm(mv) for mv in MOVES+["Uw","Uw'","Uw2"]}
TOPF=[p for p in m.POSITIONS if m.kind(p) in ('corner','midge') and p[1]==2]+[(0,2,0)]
TOPF_ST=[i for p in TOPF for i in m.PIECE_ST[p]]
NONWX=[i for i in range(len(HOME)) if i not in WXI]
TS=sorted(TOP_SLOTS)
# clean context: all WX pairs upright in top slots; then move one pair i to source slot by swapping positions
def all_slots():
    out=set()
    for p in m.POSITIONS:
        if m.kind(p)!='wing': continue
        for q in m.POSITIONS:
            if m.kind(q)=='x' and sum(abs(a-b) for a,b in zip(p,q))==1: out.add((p,q))
    cw={q for p,q in HOME if m.kind(p)=='corner'}
    return sorted(s for s in out if s[0] not in cw)
SLOTS=all_slots()
def search(src, target, maxd=5):
    """BFS: bars = HOME with WX pair 'k' (the one homed at target) moved to src. Find seqs putting it in target,
    keeping top frame stickers, other bars."""
    k=[i for i in WXI if slot(HOME[i])==target][0]
    b0=list(HOME); w,x=src; b0[k]=(w,x)
    b0=tuple(b0)
    f0=tuple(TOPF_ST)
    start=(b0,f0)
    def goal(b,f):
        return f==f0 and all(b[i]==HOME[i] for i in range(len(HOME)) if i!=k) and slot(b[k])==target
    frontier=[(start,[])]; seen={start}; found=[]
    for d in range(maxd):
        nxt=[]
        for (b,f),seq in frontier:
            for mv in MOVES:
                if seq and seq[-1][0]==mv[0]: continue
                nb=bmove(b,mv)
                if nb is None: continue
                P=PM[mv]; nf=tuple(P[i] for i in f)
                st=(nb,nf)
                if st in seen: continue
                seen.add(st)
                s2=seq+[mv]
                if goal(nb,nf): found.append(s2)
                nxt.append((st,s2))
        if found: return found
        frontier=nxt
    return found
if __name__=="__main__":
    target=((1,2,2),(1,1,2))   # front face, right of centre
    res={}
    srcs=[s for s in SLOTS if s not in TOP_SLOTS]
    for s in srcs:
        f=search(s,target,4)
        res[s]=f
        print(case(s) if True else '', s, len(f), [' '.join(x) for x in f[:4]], flush=True)
    pickle.dump(res,open('ylib.pkl','wb'))
