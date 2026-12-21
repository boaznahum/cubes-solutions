import sys, itertools, pickle; sys.path.insert(0, '.')
from model import *
def trajectory_ok(seq, pa, pb):
    for mv in seq.split():
        ax, layers, k = move_spec(mv)
        if (pa[ax] in layers) != (pb[ax] in layers):
            return False
        if pa[ax] in layers:
            pa = rot(pa, ax, k); pb = rot(pb, ax, k)
    return True
VU = sorted({(p,q) for p,q,a in all_bar_slots() if p[1]==2 and q[1]==1})
print("VU", len(VU), VU)
def legal_all(seq, bars=VU):
    return all(trajectory_ok(seq, a, b) for a, b in bars)
G = ["r","r'","r2","l","l'","l2","f","f'","f2","b","b'","b2","d","d'","d2","R","R'","R2","L","L'","L2","F","F'","F2","B","B'","B2","D","D'","D2","M","M'","M2","S","S'","S2","E","E'","E2","Uw","Uw'","Uw2"]
G1 = [g for g in G if legal_all(g)]
print("single legal:", G1)
def seqs(maxlen):
    for L in range(1,maxlen+1):
        for t in itertools.product(G, repeat=L):
            if any(t[i][0]==t[i+1][0] for i in range(L-1)): continue
            yield " ".join(t)
B=list(seqs(3))
res={}
for a in G:
    for b in B:
        seq=f"{a} {b} {invert(a)} {invert(b)}"
        if not legal_all(seq): continue
        s=run(seq); m=moved_pieces(s)
        if len(m)==3:
            res.setdefault(kind(next(iter(m))),[]).append(seq)
for k,v in res.items():
    print(k,len(v))
    for s in v[:12]: print("  ",s)
pickle.dump(res,open('tools/bandaged-5x5/archive/vutools.pkl','wb'))
