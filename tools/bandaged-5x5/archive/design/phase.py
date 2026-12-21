from greedy2 import *
from cases import case
import random, sys, collections
ORDER=['up-bottom','side-bottom','flat-bottom','flat-top']
def setups():
    out=[]
    for a in range(4):
        for b in range(4):
            S=(['Uw']*a if a<3 else ["Uw'"])+(['Dw']*b if b<3 else ["Dw'"])
            S=[x for x in S]
            out.append(S)
    return out
SET=setups()
BYSRC=collections.defaultdict(list)
for (src,dst),seq in TOOLS.items(): BYSRC[src].append(seq)
def options(st, i):
    """sequences that put pair i into a top slot, frame kept, CW/MT/up-top pairs kept."""
    b=cur_bars(st); n=ntop(b); res=[]
    for S in SET:
        bS=bseq(b,S); s=slot(bS[i])
        for core in BYSRC.get(s,[]):
            nb=bseq(bS,core)
            if nb is None: continue
            nb=bseq(nb,inv(S))
            if slot(nb[i]) not in TOP_SLOTS: continue
            if any(nb[k]!=HOME[k] for k in range(len(HOME)) if k not in WXI): continue
            if any(slot(b[k]) in TOP_SLOTS and slot(nb[k]) not in TOP_SLOTS for k in WXI): continue
            res.append(S+core+inv(S))
    return res
def run_phases(st, log=None):
    for it in range(40):
        b=cur_bars(st)
        stray=[(ORDER.index(case(b[i])),i) for i in WXI if case(b[i])!='up-top']
        if not stray: return st,True
        stray.sort(); ph=stray[0][0]
        cands=[i for p,i in stray if p==ph]
        done=False
        for i in cands:
            opts=options(st,i)
            if opts:
                seq=min(opts,key=len); st=run_full(seq,st); assert frame_ok(st)
                if log is not None: log.append((ORDER[ph],' '.join(seq)))
                done=True; break
        if not done:
            if log is not None: log.append(('STUCK',ORDER[ph],len(cands)))
            return st,False
    return st,False
if __name__=="__main__":
    rng=random.Random(int(sys.argv[2]) if len(sys.argv)>2 else 7); N=int(sys.argv[1]); ok=0; stuckc=collections.Counter()
    for t in range(N):
        s=m.Solver(m.scramble(rng,bars=m.BARS),bars=m.BARS); s.frame()
        log=[]; st,good=run_phases(s.st,log); ok+=good
        if not good: stuckc[log[-1][1]]+=1
    print('ok',ok,'of',N,'stuck in',stuckc)
