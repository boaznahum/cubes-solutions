import sys, itertools; sys.path.insert(0, '.')
exec(open('tools/bandaged-5x5/archive/search2.py').read().split("G = [")[0])
G = ["r","r'","r2","l","l'","f","f'","f2","b","b'","R","R'","R2","L","L'","F","F'","F2","B","B'","M","M'","M2","S","S'","S2","E","E'","E2","Uw","Uw'","Uw2","Dw","Dw'"]
def seqs(minl, maxlen):
    for L in range(minl,maxlen+1):
        for t in itertools.product(G, repeat=L):
            if any(t[i][0]==t[i+1][0] for i in range(L-1)): continue
            yield " ".join(t)
found = []
for a in seqs(1,2):
    for b in seqs(1,3):
        seq = f"{a} {b} {invert(a)} {invert(b)}"
        s = run(seq)
        m = moved_pieces(s)
        if len(m)==3 and kind(next(iter(m)))=="wing" and legal_all(seq):
            found.append(seq)
print(len(found))
for s in sorted(found, key=lambda s: len(s.split()))[:40]: print(s)
