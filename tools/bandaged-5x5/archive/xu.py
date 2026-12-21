exec(open('tools/bandaged-5x5/archive/canon.py').read())
X=[p for p in POSITIONS if kind(p)=="x"]
def face(p):
    return [f for f,n in NORMAL.items() if any(n[i] and p[i]==2*n[i] for i in range(3))][0]
T=(1,2,1)
U={p for p in X if face(p)=="U"}
nonU=set(X)-U
cands=[]
for tool in res["x"]:
    c=pcyc(tool)
    if T not in c: continue
    S=[p for p,q in c.items() if q==T][0]
    if S in U or c[T] in U: continue
    cands.append((S,tool))
print(len(cands))
results=[]
for S,tool in cands:
    pl=plan("x",T,S,tool,sorted(nonU),nonU,U-{T})
    miss=sum(1 for v in pl.values() if v is None)
    cost=sum(v[0] for v in pl.values() if v)
    results.append((miss,cost,S,tool,pl))
results.sort(key=lambda r:(r[0],r[1]))
for r in results[:5]:
    print(r[0],r[1],r[2],r[3])
    for s,v in sorted(r[4].items()): print("    ",face(s),s,v)
