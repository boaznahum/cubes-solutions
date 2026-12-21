exec(open('tools/bandaged-5x5/archive/canon.py').read())
def face(p):
    return [f for f,n in NORMAL.items() if any(n[i] and p[i]==2*n[i] for i in range(3))][0]
import collections
SETS=["","D","D'","D2"]
for kd in ["x","t"]:
    print("=====",kd)
    lifts=collections.defaultdict(list)
    tops=collections.defaultdict(list)
    for tool in res[kd]:
        for X in SETS:
            seq=(X+" "+tool+" "+invert(X)).strip() if X else tool
            c=pcyc(seq)
            fs=[face(p) for p in c]
            if sorted(fs)==["D","D","F"]:
                t=[p for p in c if face(p)=="F"][0]
                s=[p for p,q in c.items() if q==t][0]
                lifts[t].append((len(seq.split()),seq,s,c[t]))
            if fs.count("U")==1 and all(f in "UDFR" for f in fs):
                t=[p for p in c if face(p)=="U"][0]
                s=[p for p,q in c.items() if q==t][0]
                if face(s)=="D":
                    tops[t].append((len(seq.split()),seq,s,c[t],"".join(sorted(fs))))
    for t,v in sorted(lifts.items()):
        v.sort(); print("lift to F",t,len(v),v[:2])
    for t,v in sorted(tops.items()):
        v.sort(); print("lift to U",t,len(v),v[:3])
