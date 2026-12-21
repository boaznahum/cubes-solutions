exec(open('tools/bandaged-5x5/archive/canon.py').read())
W=[p for p in POSITIONS if kind(p)=="wing"]
vert={p for p in W if p[1]==-1}
M1 = ["R","R'","L","L'","F","F'","B","B'","R2","L2","F2","B2","d","d'","d2","D","D'","D2","r","r'","l","l'","f","f'","b","b'","E","E'"]
M = [""]+M1+[a+" "+b for a in M1 for b in M1 if a[0]!=b[0]]
found=[]
for tool in res["wing"]:
    for X in M:
        seq=(X+" "+tool+" "+invert(X)).strip() if X else tool
        c=pcyc(seq)
        if set(c)<=vert and legal_all(seq):
            found.append((len(seq.split()),seq,c))
found.sort()
print(len(found))
for f in found[:20]: print(f)
