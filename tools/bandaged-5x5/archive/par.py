exec(open('tools/bandaged-5x5/archive/vu.py').read().split("G = [")[0])
from collections import Counter
def eff(seq):
    s=run(seq); m=moved_pieces(s)
    return dict(Counter(kind(p) for p in m)), legal_all(seq)
cands = {
 "oll4": "r2 B2 U2 l U2 r' U2 r U2 F2 r F2 l' B2 r2",
}
# x2 conjugate: U<->D, F<->B, r stays r (x axis), l stays
def x2(seq):
    m={"U":"D","D":"U","F":"B","B":"F","u":"d","d":"u","f":"b","b":"f"}
    return " ".join(m.get(t[0],t[0])+t[1:] for t in seq.split())
for k,v in list(cands.items()):
    cands[k+"_x2"]=x2(v)
for k,v in cands.items():
    print(k, v, eff(v))

# all 24 rotations: relabel moves via whole-cube rotation conjugation
import itertools
ROTS=[""]
for a in ["","x","x2","x'","z","z'"]:
    for b in ["","y","y2","y'"]:
        r=(a+" "+b).strip()
        ROTS.append(r)
ROTS=sorted(set(ROTS))
def visible_ok(seq):
    s=run(seq)
    bad=[]
    for f in NORMAL:
        for r_ in range(1,6):
            for c in range(1,6):
                if facelet(s,f,r_,c)!=f: bad.append((f,r_,c))
    return bad
base="r2 B2 U2 l U2 r' U2 r U2 F2 r F2 l' B2 r2"
for R in ROTS:
    seq=(R+" "+base+" "+invert(R)).strip() if R else base
    print(R or "-", legal_all(seq), len(visible_ok(seq)))
