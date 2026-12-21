exec(open('tools/bandaged-5x5/archive/canon.py').read())
W=[p for p in POSITIONS if kind(p)=="wing"]
vert={p for p in W if p[1]==-1}
bot={p for p in W if p[1]==-2}
found=[]
for tool in res["wing"]:
    for X in MENU:
        seq=(X+" "+tool+" "+invert(X)).strip() if X else tool
        c=pcyc(seq)
        if set(c)<=vert and legal_all(seq):
            found.append((len(seq.split()),seq,c))
found.sort()
print(len(found))
for f in found[:10]: print(f)
found=[]
for tool in res["wing"]:
    for X in MENU:
        seq=(X+" "+tool+" "+invert(X)).strip() if X else tool
        c=pcyc(seq)
        if set(c)<=bot and legal_all(seq):
            found.append((len(seq.split()),seq,c))
found.sort()
print("bottom-only", len(found))
for f in found[:30]: print(f[0], f[1], f[2])
