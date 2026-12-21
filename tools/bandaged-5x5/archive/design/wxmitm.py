import pickle, io, contextlib, collections, itertools, sys
with contextlib.redirect_stdout(io.StringIO()):
    from lib1 import *
exec("\n".join(open('wx1class.py').read().split("\n")[3:30]))
MV=[a+s for a in ["R","L","F","B","D","Rw","Lw","Fw","Bw","Dw","Uw","r","l","f","b","d"] for s in ("","'","2")]
def axis_layer(mv): return mv.rstrip("'2")
def expand(start, depth):
    seen={start:[]}; frontier=[start]
    for dpt in range(depth):
        nf=[]
        for s in frontier:
            path=seen[s]
            for mv in MV:
                if path and axis_layer(path[-1])==axis_layer(mv): continue
                n=bmove(s,mv)
                if n is None or n in seen: continue
                seen[n]=path+[mv]; nf.append(n)
        frontier=nf
        print('depth',dpt+1,len(seen),flush=True)
    return seen
F=expand(HOME,3)
def target(perm):  # perm: tile at slot k goes to slot perm[k]
    b=list(HOME)
    for k,i in enumerate(WXI):
        j=WXI[perm[k]]
        b[j]=HOME[i]  # bar i ends where bar j's home is
    return tuple(b)
L=[i for i,n in enumerate(NAMES) if n.endswith('-L')]; R=[i for i,n in enumerate(NAMES) if n.endswith('-R')]
targets={}
for cls in (L,R):
    for a,b in itertools.combinations(cls,2):
        p=list(range(8)); p[a],p[b]=b,a; targets[('swap',NAMES[a],NAMES[b])]=tuple(p)
    for a,b,c in itertools.permutations(cls,3):
        if a!=min(a,b,c): continue
        p=list(range(8)); p[a]=b; p[b]=c; p[c]=a; targets[('cyc',NAMES[a],NAMES[b],NAMES[c])]=tuple(p)
res={}
for key,p in targets.items():
    T=target(p)
    # backward bfs depth 3
    seen={T:[]}; fr=[T]; best=None
    for d in range(4):
        for s in fr:
            if s in F:
                cand=F[s]+inv(seen[s])
                if best is None or len(cand)<len(best): best=cand
        if d==3: break
        nf=[]
        for s in fr:
            for mv in MV:
                n=bmove(s,mv)
                if n is None or n in seen: continue
                seen[n]=seen[s]+[mv]; nf.append(n)
        fr=nf
    if best:
        assert pos_of(best)==p, (key,best,pos_of(best))
        full=frame_ok(run_full(best))
        res[key]=(best,full)
        print(key,'|',' '.join(best),'| keeps whole 3x3' if full else '| yellow layer only',flush=True)
    else: print(key,'none <=6')
pickle.dump(res,open('wxmitm.pkl','wb'))
