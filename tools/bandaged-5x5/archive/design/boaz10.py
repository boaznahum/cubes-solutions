exec(open('boaz9.py').read().split("for t,E3 in THIRD.items():")[0])
def mk(E3):
    b0=list(HOME)
    for e,d in zip([E1,E2,E3],[VO,HB,FW]): b0[HOME.index(e)]=d
    return tuple(b0)
B={t:mk(THIRD[t]) for t in ('red c2','green c2')}
def filled(b,e): return any(slot(b[i])==e for i in WXI)
def cost(s): return len(s.split())+3*s.count('Uw')
res=[]
L1={}
for t,b in B.items():
    L1[t]={s:nb for l,s,nb in lift(b)}
common=set(L1['red c2'])&set(L1['green c2'])
for s1 in common:
    b1r,b1g=L1['red c2'][s1],L1['green c2'][s1]
    if not (filled(b1r,E1) or filled(b1r,E2)): continue
    L2r={s:nb for l,s,nb in lift(b1r)}; L2g={s:nb for l,s,nb in lift(b1g)}
    for s2 in set(L2r)&set(L2g):
        b2r,b2g=L2r[s2],L2g[s2]
        if not (filled(b2r,E1) and filled(b2r,E2) and filled(b2g,E1) and filled(b2g,E2)): continue
        t3r=min(((cost(s),s) for l,s,nb in lift(b2r) if ntop(nb)==8),default=None)
        t3g=min(((cost(s),s) for l,s,nb in lift(b2g) if ntop(nb)==8),default=None)
        if t3r and t3g: res.append((cost(s1)+cost(s2)+max(t3r[0],t3g[0]),s1,s2,t3r[1],t3g[1]))
res.sort()
for r in res[:30]: print(r)
