from lib1 import *
import random, pickle
TOOLS=pickle.load(open('ins.pkl','rb'))
def cur_bars(st):
    loc=m.where(st); return tuple((loc[p],loc[q]) for p,q in m.BARS)
def ntop(b): return sum(slot(b[i]) in TOP_SLOTS for i in WXI)
def step2(st, maxit=40):
    used=[]
    for it in range(maxit):
        b=cur_bars(st); n=ntop(b)
        if n==8: return st,used,True
        best=None
        for (src,dst),seq in TOOLS.items():
            if not any(slot(b[i])==src for i in WXI): continue
            nb=bseq(b,seq)
            if nb is None: continue
            if ntop(nb)<=n: continue
            if any(nb[i]!=HOME[i] for i in range(len(HOME)) if i not in WXI): continue
            ns=run_full(seq,st)
            if not frame_ok(ns): continue
            if best is None or len(seq)<len(best[1]): best=(ns,seq)
        if best is None: return st,used,False
        st=best[0]; used.append(' '.join(best[1]))
    return st,used,False
if __name__=="__main__":
    rng=random.Random(11); ok=0; stuck=[]
    for t in range(100):
        s=m.Solver(m.scramble(rng,bars=m.BARS),bars=m.BARS); s.frame()
        st,used,good=step2(s.st)
        ok+=good
        if not good: stuck.append(ntop(cur_bars(st)))
    print('solved',ok,'of 100; stuck at',collections.Counter(stuck))
