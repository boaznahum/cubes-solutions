from ysim3 import *
from lib1 import bmove
import ysim3
S=pickle.load(open('ylayer_states.pkl','rb'))
c=collections.Counter()
for s in S[:60]:
    st=s
    for _ in range(30):
        b=cur_bars(st); n=ntop(b)
        if n==8: break
        opts=[o for o in progress(st) if top_ok(run_full(o[1],st))]
        if opts:
            name,seq,_=min(opts,key=lambda o:len(o[1])); st=run_full(seq,st); continue
        strays=tuple(sorted(case(b[i]) for i in WXI if slot(b[i]) not in TOP_SLOTS))
        blk=''.join(f for f in 'DdRrLlFfBb' if bmove(b,f) is None)
        c[(strays,blk)]+=1
        g,used,st2=solve3(st,1)
        st=st2
for k,v in c.most_common(): print(v,k)
