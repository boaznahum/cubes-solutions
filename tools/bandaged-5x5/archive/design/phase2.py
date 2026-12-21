import phase
from phase import *
SIDEW=[f+"w"+s for f in "RLFB" for s in ("","'","2")]
base=phase.SET
phase.SET=base+[[x]+S for x in SIDEW for S in base]+[S+[x] for x in SIDEW for S in base if S]
if __name__=="__main__":
    rng=random.Random(7); N=int(sys.argv[1]); ok=0; stuckc=collections.Counter(); used=collections.Counter()
    for t in range(N):
        s=m.Solver(m.scramble(rng,bars=m.BARS),bars=m.BARS); s.frame()
        log=[]; st,good=run_phases(s.st,log); ok+=good
        if not good: stuckc[log[-1][1]]+=1
        for l in log:
            if l[0]!='STUCK': used[l[0]]+=1
    print('ok',ok,'of',N,'stuck in',stuckc, used)
