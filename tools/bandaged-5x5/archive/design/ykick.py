from ylib import *
from ylib2 import orbit, TF, TR
import pickle
def search_kick(src, maxd=4):
    # pair currently at flat-top src; all other WX pairs upright in top slots except one empty slot? We take:
    # the pair k homed at a top slot is moved to src; goal: it leaves the top (any non-top, non-flat-top slot), rest kept.
    best=None
    for t in TOP_SLOTS:
        if src not in orbit(t): continue
        k=[i for i in WXI if slot(HOME[i])==t][0]
        b0=list(HOME); b0[k]=src; b0=tuple(b0); f0=tuple(TOPF_ST)
        frontier=[((b0,f0),[])]; seen={(b0,f0)}
        for d in range(maxd):
            nxt=[]
            for (b,f),seq in frontier:
                for mv in MOVES:
                    if seq and seq[-1][0]==mv[0]: continue
                    nb=bmove(b,mv)
                    if nb is None: continue
                    nf=tuple(PM[mv][i] for i in f); s=(nb,nf)
                    if s in seen: continue
                    seen.add(s); s2=seq+[mv]
                    if nf==f0 and all(nb[i]==HOME[i] for i in range(len(HOME)) if i!=k) and slot(nb[k])[0][1]<=0 and slot(nb[k])[1][1]<=0:
                        return s2
                    nxt.append((s,s2))
            frontier=nxt
    return None
if __name__=="__main__":
    res={}
    for s in SLOTS:
        if case(s)!='flat-top': continue
        r=search_kick(s); res[s]=r; print(s, r and ' '.join(r), flush=True)
    pickle.dump(res,open('ykick.pkl','wb'))
