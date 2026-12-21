from greedy2 import *
import random, sys
WM=WIDE+MID
SETUPS=[[]]+[[a] for a in WM]+[[a,b] for a in WM for b in WM if a[0]!=b[0]]
CORES=list(TOOLS.values())
def step2(st, maxsetup=2, maxit=30):
    used=[]
    for it in range(maxit):
        b=cur_bars(st); n=ntop(b)
        if n==8: return st,used,True
        best=None
        for S in SETUPS:
            if len(S)>maxsetup: continue
            bS=bseq(b,S)
            for core in CORES:
                nb=bseq(bS,core)
                if nb is None: continue
                nb=bseq(nb,inv(S))
                if ntop(nb)<=n: continue
                if any(nb[i]!=HOME[i] for i in range(len(HOME)) if i not in WXI): continue
                seq=S+core+inv(S)
                if best is None or len(seq)<len(best): best=seq
            if best is not None and len(S)<maxsetup: pass
        if best is None: return st,used,False
        st=run_full(best,st); assert frame_ok(st); used.append(' '.join(best))
    return st,used,False
if __name__=="__main__":
    rng=random.Random(11); ok=0; stuck=[]; lens=[]
    N=int(sys.argv[1]) if len(sys.argv)>1 else 10
    for t in range(N):
        s=m.Solver(m.scramble(rng,bars=m.BARS),bars=m.BARS); s.frame()
        st,used,good=step2(s.st)
        ok+=good; lens.append(len(used))
        if not good: stuck.append(ntop(cur_bars(st)))
        print(t,good,len(used),flush=True)
    print('solved',ok,'of',N,'stuck at',collections.Counter(stuck))
