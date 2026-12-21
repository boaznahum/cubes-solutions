from ysim3 import *
import ysim3
def solve5(st, side_names=('side',), maxit=30):
    used=[]
    for _ in range(maxit):
        b=cur_bars(st); n=ntop(b)
        if n==8: return True,used,st
        opts=[o for o in progress(st) if top_ok(run_full(o[1],st))]
        if opts:
            name,seq,_=min(opts,key=lambda o:len(o[1])); st=run_full(seq,st); used.append(name); continue
        found=None
        for name,seq,nb in progress(st,False):
            if name not in side_names: continue
            s2=run_full(seq,st)
            if not top_ok(s2): continue
            found=(name,seq,s2); break      # first one, no look-ahead (a human can't look ahead)
        if not found: return False,used,st
        used.append('sideways-'+found[0]); st=found[2]
    return False,used,st
S=pickle.load(open('ylayer_states.pkl','rb'))
for names in [('side',),('flat',),('side','flat')]:
    ok=sum(solve5(s,names)[0] for s in S[:60]); print(names, ok, flush=True)
