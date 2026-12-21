import sys, itertools; sys.path.insert(0, '.')
from model import *
from collections import Counter
G1 = ["r","r'","r2","u","u'","u2","f","f'","f2","M","M'","M2","E","E'","E2","S","S'","S2","U","U'","U2","R","R'","R2","F","F'","F2"]
def seqs(maxlen):
    out=[""]
    for L in range(1,maxlen+1):
        for t in itertools.product(G1, repeat=L):
            if any(t[i][0]==t[i+1][0] for i in range(L-1)): continue
            out.append(" ".join(t))
    return out
A = [s for s in seqs(1) if s]
B = [s for s in seqs(3) if s]
res = {}
for a in A:
    for b in B:
        seq = f"{a} {b} {invert(a)} {invert(b)}"
        s = run(seq)
        m = moved_pieces(s)
        if len(m)==3:
            k = kind(next(iter(m)))
            res.setdefault(k, []).append(seq)
for k,v in res.items():
    print(k, len(v))
    for s in sorted(v, key=len)[:25]: print("  ", s)
