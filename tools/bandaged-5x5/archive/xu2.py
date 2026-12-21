exec(open('tools/bandaged-5x5/archive/canon.py').read())
import collections
X=[p for p in POSITIONS if kind(p)=="x"]
def face(p):
    return [f for f,n in NORMAL.items() if any(n[i] and p[i]==2*n[i] for i in range(3))][0]
T=(1,2,1)
U={p for p in X if face(p)=="U"}
nonU=set(X)-U
SP=[""]+["D","D'","D2","d","d'","d2"]+[a+" "+b for a in ["D","D'","D2"] for b in ["d","d'","d2"]]
by_tool=collections.defaultdict(dict)
for tool in res["x"]:
    for Xs in SP:
        seq=(Xs+" "+tool+" "+invert(Xs)).strip() if Xs else tool
        c=pcyc(seq)
        if c.get(T) is None: continue
        s=[p for p,q in c.items() if q==T][0]
        if s in U or c[T] in U: continue
        if set(c)&(U-{T}): continue
        prev=by_tool[tool].get(s)
        if prev is None or len(Xs.split())<len(prev.split()):
            by_tool[tool][s]=Xs
best=sorted(by_tool.items(), key=lambda kv:-len(kv[1]))
for tool,m in best[:6]:
    print(len(m), tool)
    for s in sorted(m, key=lambda p:(face(p),p)): print("   ",face(s),s,repr(m[s]))
