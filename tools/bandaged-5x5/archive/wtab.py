import sys, pickle, collections; sys.path.insert(0, '.')
from model import *
tools = pickle.load(open('tools/bandaged-5x5/archive/wtools.pkl','rb'))
def pcyc(seq):
    s=run(seq); loc=where(s)
    m=[p for p in POSITIONS if loc[p]!=p]
    return {p:loc[p] for p in m}
def name(p):
    # wing name: edge faces + which end
    faces=[f for f,n in NORMAL.items() if any(n[i] and p[i]==2*n[i] for i in range(3))]
    return "".join(sorted(faces))+str(p)
target=eval(sys.argv[1])
tab=collections.defaultdict(list)
for t in tools:
    c=pcyc(t)
    # piece now at target came from src: find p with c[p]==target
    for p,q in c.items():
        if q==target:
            buf=c[target] if target in c else None
            tab[p].append((len(t.split()), buf, t))
for p in sorted(tab, key=lambda p:(p[1],p)):
    opts=sorted(tab[p], key=lambda o:(o[1][1]==2, o[0]))
    print(name(p), len(opts), opts[0])
print(len(tab))
