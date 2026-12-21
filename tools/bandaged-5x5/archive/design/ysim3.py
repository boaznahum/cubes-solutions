from ysim import *
import ysim
OPTS=list(ysim.options(LIB))
def progress(st, need_gain=True):
    b=cur_bars(st); n=ntop(b); out=[]
    for name,seq in OPTS:
        nb=bseq(b,seq)
        if nb is None or not good_bars(nb): continue
        if need_gain and ntop(nb)<=n: continue
        if not need_gain and ntop(nb)<n: continue
        out.append((name,seq,nb))
    return out
def solve3(st, maxit=30):
    used=[]
    for _ in range(maxit):
        b=cur_bars(st); n=ntop(b)
        if n==8: return True,used,st
        opts=[o for o in progress(st) if top_ok(run_full(o[1],st))]
        if opts:
            name,seq,_=min(opts,key=lambda o:len(o[1])); st=run_full(seq,st); used.append(name); continue
        # stuck: a sideways option after which progress exists
        found=None
        for name,seq,nb in progress(st,False):
            s2=run_full(seq,st)
            if not top_ok(s2): continue
            if any(top_ok(run_full(o[1],s2)) for o in progress(s2)): found=(name,seq,s2); break
        if not found: return False,used,st
        used.append('sideways-'+found[0]); st=found[2]
    return False,used,st
if __name__=="__main__":
    S=pickle.load(open('ylayer_states.pkl','rb'))
    ok=0; c=collections.Counter(); stuck=collections.Counter()
    for s in S[:int(sys.argv[1])]:
        g,used,st=solve3(s); ok+=g; c.update(used)
        if not g:
            b=cur_bars(st); stuck[tuple(sorted(case(b[i]) for i in WXI if slot(b[i]) not in TOP_SLOTS))]+=1
    print('ok',ok,'used',c)
    for k,v in stuck.most_common(10): print(v,k)
