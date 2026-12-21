"""Step 2 with only the yellow layer solved: get all 8 edge-half+X long tiles upright next to yellow."""
import pickle, random, sys, collections, itertools
from lib1 import *
from greedy2 import cur_bars, ntop
TOPF=[p for p in m.POSITIONS if m.kind(p) in ('corner','midge') and p[1]==2]+[(0,2,0)]
TOPF_ST=[i for p in TOPF for i in m.PIECE_ST[p]]
NONWX=[i for i in range(len(HOME)) if i not in WXI]
def top_ok(st): return all(st[i]==i for i in TOPF_ST)
def good_bars(b): return all(b[i]==HOME[i] for i in NONWX)
UA=[[],['Uw'],['Uw2'],["Uw'"]]; DB=[[],['Dw'],['Dw2'],["Dw'"]]
X=[s+t for s in 'rlfb' for t in ("","'")]
BOT=[[a] for a in ['D',"D'",'D2','d',"d'",'d2']]
CORES=[[x]+B+inv([x]) for x in X for B in BOT]
def candidates():
    for a in UA:
        for d in DB:
            for c in CORES:
                yield a+d+c+inv(a)
CANDS=list(candidates())
def step(st):
    b=cur_bars(st); n=ntop(b); best=None
    for seq in CANDS:
        nb=bseq(b,seq)
        if nb is None or ntop(nb)<=n or not good_bars(nb): continue
        s2=run_full(seq,st)
        if not top_ok(s2): continue
        if best is None or len(seq)<len(best[0]): best=(seq,s2)
    return best
def solve(st,maxit=20):
    used=[]
    for _ in range(maxit):
        if ntop(cur_bars(st))==8: return True,used,st
        r=step(st)
        if r is None: return False,used,st
        used.append(r[0]); st=r[1]
    return False,used,st
if __name__=="__main__":
    S=pickle.load(open('ylayer_states.pkl','rb'))
    assert all(top_ok(s) and good_bars(cur_bars(s)) for s in S)
    ok=0; stuck=collections.Counter()
    for s in S[:int(sys.argv[1])]:
        g,used,st=solve(s); ok+=g
        if not g: stuck[ntop(cur_bars(st))]+=1
    print('ok',ok,'stuck at',stuck)
