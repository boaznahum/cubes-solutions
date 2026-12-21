exec(open('tools/bandaged-5x5/archive/comp.py').read())
X=[p for p in POSITIONS if kind(p)=="x"]
def face(p):
    return [f for f,n in NORMAL.items() if any(n[i] and p[i]==2*n[i] for i in range(3))][0]
t=(1,2,1)  # U44: top, front-right X
print("target", t, face(t))
nonU={p for p in X if face(p)!="U"}
for s in sorted(nonU, key=lambda p:(face(p),p)):
    print(face(s), s, best("x", s, t, nonU|{t}, setups=["","D","D'","D2","d","d'","d2"],n=2))
