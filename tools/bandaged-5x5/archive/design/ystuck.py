from ysim2 import *
from lib1 import bmove
MV=[f+s for f in "DRLFB" for s in ("","'","2")]+[f+s for f in "drlfb" for s in ("","'","2")]+[f+"w"+s for f in "UDRLFB" for s in ("","'","2")]+[f+s for f in "MES" for s in ("","'","2")]
def bfs(st, maxd=6):
    b0=cur_bars(st); n0=ntop(b0)
    import ylib
    f0=tuple(ylib.TOPF_ST)
    # track top frame stickers' current positions: where are frame stickers now? st is solved on top, so identity
    PMx={mv:m.perm(mv) for mv in MV}
    start=(b0,f0); seen={start}; frontier=[(start,[])]
    for d in range(maxd):
        nxt=[]
        for (b,f),seq in frontier:
            for mv in MV:
                if seq and seq[-1][0]==mv[0]: continue
                nb=bmove(b,mv)
                if nb is None: continue
                nf=tuple(PMx[mv][i] for i in f); s=(nb,nf)
                if s in seen: continue
                seen.add(s); s2=seq+[mv]
                if nf==f0 and good_bars(nb) and ntop(nb)>n0: return s2
                nxt.append((s,s2))
        frontier=nxt
        print('depth',d+1,len(frontier),flush=True)
    return None
S=pickle.load(open('ylayer_states.pkl','rb'))
for s in S[:30]:
    g,used,st=solve(s)
    if g: continue
    b=cur_bars(st)
    strays=[(case(b[i]),b[i]) for i in WXI if slot(b[i]) not in TOP_SLOTS]
    if len(strays)>2: continue
    print(strays, 'blocked', ''.join(f for f in 'DdRrLlFfBb' if bmove(b,f) is None))
    print('fix:', bfs(st,5)); break
