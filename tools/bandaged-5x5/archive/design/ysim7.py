from ysim6 import *
import ysim3, random
ysim3.OPTS=list(options6(LIB6))
def solve7(st, names, rng, maxit=40):
    used=[]
    for _ in range(maxit):
        b=cur_bars(st); n=ntop(b)
        if n==8: return True,used,st
        opts=[o for o in progress(st) if top_ok(run_full(o[1],st))]
        if opts:
            name,seq,_=min(opts,key=lambda o:len(o[1])); st=run_full(seq,st); used.append(name); continue
        side=[o for o in progress(st,False) if o[0] in names and top_ok(run_full(o[1],st))]
        if not side: return False,used,st
        name,seq,_=rng.choice(side); st=run_full(seq,st); used.append('sw-'+name)
    return False,used,st
S=pickle.load(open('ylayer_states.pkl','rb'))
for names in [('flat',),('side',),('flat','side'),('flat','side','stand','slice')]:
    rng=random.Random(0); res=[solve7(s,names,rng) for s in S[:60]]
    print(names, sum(r[0] for r in res), 'avg sideways', sum(sum(u.startswith('sw') for u in r[1]) for r in res)/60, flush=True)
