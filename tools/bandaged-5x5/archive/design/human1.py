from greedy2 import *
import random, sys, collections
UA=[[],['Uw'],['Uw2'],["Uw'"]]; DB=[[],['Dw'],['Dw2'],["Dw'"]]
EXTRA=[[]]
def try_insert(st, extra_setups=EXTRA):
    b=cur_bars(st); n=ntop(b)
    best=None
    for X in extra_setups:
        bX=bseq(b,X)
        if bX is None: continue
        for a in UA:
            for d in DB:
                S=X+a+d
                bS=bseq(b,S)
                for (src,dst),seq in TOOLS.items():
                    if not any(slot(bS[i])==src for i in WXI): continue
                    nb=bseq(bS,seq)
                    if nb is None: continue
                    nb=bseq(nb,inv(S))
                    if ntop(nb)<=n: continue
                    if any(nb[i]!=HOME[i] for i in range(len(HOME)) if i not in WXI): continue
                    full=S+seq+inv(S)
                    if best is None or len(full)<len(best): best=full
        if best: return best
    return None
def step2(st, extra=EXTRA, maxit=30):
    used=[]
    for it in range(maxit):
        if ntop(cur_bars(st))==8: return st,used,True
        q=try_insert(st, extra)
        if q is None: return st,used,False
        st=run_full(q,st); assert frame_ok(st); used.append(q)
    return st,used,False
if __name__=="__main__":
    rng=random.Random(5); N=int(sys.argv[1]); ok=0; stuck=collections.Counter()
    for t in range(N):
        s=m.Solver(m.scramble(rng,bars=m.BARS),bars=m.BARS); s.frame()
        st,used,good=step2(s.st)
        ok+=good
        if not good: stuck[ntop(cur_bars(st))]+=1
    print('ok',ok,'of',N,'stuck at',stuck)
