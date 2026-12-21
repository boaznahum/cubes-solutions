"""Bidirectional search for insert algorithms that avoid D and d (blocked by standing tiles)."""
import sys, pickle
from ylib import *
from cases import case
MV=[f+s for f in "RLFB" for s in ("","'","2")]+[f+s for f in "rlfb" for s in ("","'","2")]+\
   [f+"w"+s for f in "UDRLFB" for s in ("","'","2")]+[f+s for f in "MES" for s in ("","'","2")]
PMv={mv:m.perm(mv) for mv in MV}
INV={mv:inv([mv])[0] for mv in MV}
def layer(start, depth):
    seen={start:[]}; frontier=[start]
    for d in range(depth):
        nxt=[]
        for s in frontier:
            b,f=s; seq=seen[s]
            for mv in MV:
                if seq and seq[-1][0]==mv[0]: continue
                nb=bmove(b,mv)
                if nb is None: continue
                nf=tuple(PMv[mv][i] for i in f); t=(nb,nf)
                if t in seen: continue
                seen[t]=seq+[mv]; nxt.append(t)
        frontier=nxt
    return seen
def search(src, target, d1=3, d2=3):
    k=[i for i in WXI if slot(HOME[i])==target][0]
    b0=list(HOME); b0[k]=src; b0=tuple(b0); f0=tuple(TOPF_ST)
    fw=layer((b0,f0),d1)
    # backward: from goal, apply moves; a path goal->X with seq S means X->goal is inv(S)
    # the frame tracking backward: we track positions of frame stickers; going backward from identity
    bw=layer((HOME,f0),d2)
    sols=[]
    for s,seq in fw.items():
        if s in bw: sols.append(seq+inv(bw[s]))
    sols.sort(key=len)
    return sols
if __name__=="__main__":
    TF=((1,2,2),(1,1,2))
    for src in [((-2,-2,-1),(-2,-1,-1)), ((2,-2,1),(2,-1,1)), ((-1,-2,2),(-1,-1,2))]:
        sols=search(src,TF)
        print(case(src),src,len(sols)); 
        for s in sols[:12]: print('   ',' '.join(s))
