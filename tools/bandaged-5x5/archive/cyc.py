import sys; sys.path.insert(0, '.')
from model import *
GRID = {}
for f in "UDFBRL":
    for r in range(1,6):
        for c in range(1,6):
            GRID[SIDX[grid_sticker(f,r,c)]] = f"{f}{r}{c}"
def cycles(seq):
    s = run(seq)
    # sticker that was at home slot i is now at slot j where s[j]=i
    dest = {s[j]: j for j in range(NS)}
    seen=set(); out=[]
    for i in range(NS):
        if i in seen or dest[i]==i: continue
        c=[]; j=i
        while j not in seen:
            seen.add(j); c.append(GRID[j]); j=dest[j]
        out.append(" -> ".join(c))
    return out
for name, seq in [("W","R2 f L2 f' R2 f L2 f'"),("X","r f R2 f' r' f R2 f'"),("T","r E R2 E' r' E R2 E'")]:
    print(name, seq)
    for c in cycles(seq): print("   ", c)
