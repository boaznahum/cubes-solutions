import sys, itertools; sys.path.insert(0, '.')
from model import *
from collections import Counter

def trajectory_ok(seq, pa, pb):
    for mv in seq.split():
        ax, layers, k = move_spec(mv)
        if (pa[ax] in layers) != (pb[ax] in layers):
            return False
        if pa[ax] in layers:
            pa = rot(pa, ax, k); pb = rot(pb, ax, k)
    return True

# class V: bars crossing U-cut or D-cut at home
V = []
for p, q, a in all_bar_slots():
    if p[1] != q[1] and {abs(p[1]), abs(q[1])} == {1, 2}:
        V.append((p, q))
V = sorted(set(V))
print("class V bar places:", len(V))

def legal_all(seq, bars=V):
    return all(trajectory_ok(seq, a, b) for a, b in bars)

G = ["r","r'","r2","l","l'","f","f'","f2","b","b'","R","R'","R2","L","L'","F","F'","F2","B","B'","M","M'","M2","S","S'","S2","E","E'","E2","Uw","Uw'","Dw","Dw'"]
def seqs(maxlen):
    out=[]
    for L in range(1,maxlen+1):
        for t in itertools.product(G, repeat=L):
            if any(t[i][0]==t[i+1][0] for i in range(L-1)): continue
            out.append(" ".join(t))
    return out
A = [s for s in seqs(1)]
B = seqs(3)
res = {}
for a in A:
    for b in B:
        seq = f"{a} {b} {invert(a)} {invert(b)}"
        s = run(seq)
        m = moved_pieces(s)
        if len(m)==3 and legal_all(seq):
            k = kind(next(iter(m)))
            res.setdefault(k, []).append(seq)
for k,v in res.items():
    print(k, len(v))
    for s in sorted(v, key=len)[:30]: print("  ", s)
