"""Simulate a human step 2 (only the yellow layer kept) with a small algorithm set."""
import pickle, sys, collections
from ystep2 import top_ok, good_bars, cur_bars, ntop, bseq, run_full, inv, m, WXI, slot, TOP_SLOTS
from cases import case
LIB={
 'flat':  ["r' Dw r", "f Dw' f'"],
 'side':  ["Fw d' Fw'", "Rw' d Rw"],
 'stand': ["B Dw' r2 Dw B'", "L' Dw f2 Dw' L"],
 'slice': ["r","r'","l","l'","f","f'","b","b'"],
}
UA=[[],['Uw'],['Uw2'],["Uw'"]]; DB=[[],['Dw'],['Dw2'],["Dw'"]]
def options(lib):
    for name,algs in lib.items():
        for a in algs:
            A=a.split()
            for u in UA:
                for d in DB:
                    yield name, u+d+A+inv(u)
def solve(st, lib=LIB, maxit=25):
    OPTS=list(options(lib)); used=[]
    for _ in range(maxit):
        b=cur_bars(st); n=ntop(b)
        if n==8: return True,used,st
        best=None
        for name,seq in OPTS:
            nb=bseq(b,seq)
            if nb is None or ntop(nb)<=n or not good_bars(nb): continue
            s2=run_full(seq,st)
            if not top_ok(s2): continue
            if best is None or len(seq)<len(best[1]): best=(name,seq,s2)
        if best is None: return False,used,st
        used.append(best[0]); st=best[2]
    return False,used,st
if __name__=="__main__":
    S=pickle.load(open('ylayer_states.pkl','rb'))
    ok=0; c=collections.Counter(); stuck=collections.Counter()
    for s in S[:int(sys.argv[1])]:
        g,used,st=solve(s); ok+=g; c.update(used)
        if not g:
            b=cur_bars(st); stuck[tuple(sorted(case(b[i]) for i in WXI if slot(b[i]) not in TOP_SLOTS))]+=1
    print('ok',ok,'used',c); 
    for k,v in stuck.most_common(10): print(v,k)
