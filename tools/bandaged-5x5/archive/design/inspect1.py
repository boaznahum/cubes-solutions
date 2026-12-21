from human1 import *
from cases import case
def free_faces(b):
    return [f for f in "DRLFB" if bmove(b,f) is not None]
def blocker(pq):
    p,q=pq
    d=[i for i in range(3) if p[i]!=q[i]][0]
    side=max(p[d],q[d],key=abs)
    return {(0,2):'R',(0,-2):'L',(1,2):'U',(1,-2):'D',(2,2):'F',(2,-2):'B'}[(d,side)]
rng=random.Random(5)
for t in range(6):
    s=m.Solver(m.scramble(rng,bars=m.BARS),bars=m.BARS); s.frame()
    b0=cur_bars(s.st)
    st,used,good=step2(s.st)
    b=cur_bars(st)
    print('--- start free',free_faces(b0),'strays',[(case(b0[i]),blocker(b0[i])) for i in WXI if slot(b0[i]) not in TOP_SLOTS])
    print('    stuck free',free_faces(b),'strays',[(case(b[i]),blocker(b[i])) for i in WXI if slot(b[i]) not in TOP_SLOTS], 'used',len(used))
