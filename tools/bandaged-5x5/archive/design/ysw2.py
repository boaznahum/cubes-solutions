from ysim7 import *
from lib1 import bmove
def blocker(pq):
    p,q=pq; d=[i for i in range(3) if p[i]!=q[i]][0]; side=max(p[d],q[d],key=abs)
    return {(0,2):'R',(0,-2):'L',(1,2):'U',(1,-2):'D',(2,2):'F',(2,-2):'B'}[(d,side)]
S=pickle.load(open('ylayer_states.pkl','rb'))
c=collections.Counter(); shown=0
for s in S[:60]:
    st=s
    for _ in range(30):
        b=cur_bars(st); n=ntop(b)
        if n==8: break
        opts=[o for o in progress(st) if top_ok(run_full(o[1],st))]
        if opts:
            name,seq,_=min(opts,key=lambda o:len(o[1])); st=run_full(seq,st); continue
        strays=[(case(b[i]),blocker(b[i])) for i in WXI if slot(b[i]) not in TOP_SLOTS]
        empties=8-n
        c[tuple(sorted(strays))]+=1
        if shown<6: print(n,'up; strays (case, face it blocks):',strays); shown+=1
        g,used,st=solve3(st,1)
for k,v in c.most_common(12): print(v,k)
