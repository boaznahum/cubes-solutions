from ysim7 import *
from lib import bmove
S=pickle.load(open('ylayer_states.pkl','rb'))
for s in S[:60]:
    st=s; done=False
    for _ in range(30):
        b=cur_bars(st); n=ntop(b)
        if n==8: break
        opts=[o for o in progress(st) if top_ok(run_full(o[1],st))]
        if opts:
            name,seq,_=min(opts,key=lambda o:len(o[1])); st=run_full(seq,st); continue
        strays=[(case(b[i]),b[i]) for i in WXI if slot(b[i]) not in TOP_SLOTS]
        if [c for c,_ in strays]==['up-bottom','up-bottom']:
            print(strays)
            empt=[t for t in TOP_SLOTS if all(slot(b[i])!=t for i in WXI)]
            print('empty slots',empt)
            # try stand algs with all alignments and report why each fails
            reasons=collections.Counter()
            for name,seq in options6({'stand':LIB6['stand']}):
                nb=b; fail=None
                for i,mv in enumerate(seq):
                    nb2=bmove(nb,mv)
                    if nb2 is None: fail=('blocked',mv); break
                    nb=nb2
                if fail: reasons[fail]+=1; continue
                if ntop(nb)<=n: reasons['no gain']+=1; continue
                if not good_bars(nb): reasons['bars']+=1; continue
                if not top_ok(run_full(seq,st)): reasons['top']+=1; continue
                reasons['OK']+=1
            print(reasons); done=True; break
        g,used,st=solve3(st,1)
    if done: break
