import sys, itertools; sys.path.insert(0, '.')
exec(open('tools/bandaged-5x5/archive/search2.py').read().split("G = [")[0])
G = ["r","r'","r2","l","l'","f","f'","f2","b","b'","R","R'","R2","L","L'","F","F'","F2","B","B'","M","M'","M2","S","S'","S2","E","E'","E2","Uw","Uw'","Uw2","Dw","Dw'","Dw2","Rw","Rw'","Rw2","Fw","Fw'","Fw2"]
found = []
for a in ["r","r'","r2","f","f'","l","b","M","M'","M2","R2","F2","Uw","Uw2"]:
    for x in G:
        for y in G:
            for z in [None]+G:
                b = f"{x} {y}" + (f" {z}" if z else "") + f" {invert(x)}"
                seq = f"{a} {b} {invert(a)} {invert(b)}"
                s = run(seq)
                m = moved_pieces(s)
                if len(m)==3 and kind(next(iter(m)))=="wing" and legal_all(seq):
                    found.append(seq)
print(len(found))
for s in sorted(found, key=lambda s: len(s.split()))[:40]: print(s)
