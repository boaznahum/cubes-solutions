exec(open('tools/bandaged-5x5/archive/canon.py').read())
def face(p):
    return [f for f,n in NORMAL.items() if any(n[i] and p[i]==2*n[i] for i in range(3))][0]
for kd, T in [("x",(1,2,1)),("x",(-1,2,1)),("x",(1,-1,2)),("x",(-1,-1,2)),("x",(1,1,2)),("x",(-1,1,2)),("t",(0,2,1)),("t",(1,0,2)),("t",(-1,0,2)),("t",(0,-1,2))]:
    out=[]
    for tool in res[kd]:
        for X in ["","D","D'","D2"]:
            seq=(X+" "+tool+" "+invert(X)).strip() if X else tool
            c=pcyc(seq)
            fs=sorted(face(p) for p in c)
            if T in c and fs.count("D")==2 and len(c)==3:
                s=[p for p,q in c.items() if q==T][0]
                out.append((len(seq.split()), not seq.startswith("D"), seq, s, c[T]))
    out.sort()
    print(kd, T, len(out))
    for o in out[:6]: print("    ", o)
