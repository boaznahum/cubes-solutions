import sys, itertools; sys.path.insert(0, '.')
from model import *
exec(open('tools/bandaged-5x5/archive/cyc.py').read().split("for name, seq")[0])
exec(open('tools/bandaged-5x5/archive/search2.py').read().split("G = [")[0].split("import sys")[1].split("\n",1)[1])
SAFE1 = ["r","r'","r2","l","l'","l2","f","f'","f2","b","b'","b2","E","E'","E2","Uw","Uw'","Uw2","Dw","Dw'","Dw2","R2","L2","F2","B2","M2","S2"]
def piece_cycle(seq):
    """3-cycle of pieces: returns list of (from_slot_sticker_name...) using position of pieces"""
    s = run(seq)
    loc = where(s)
    moved = [p for p in POSITIONS if loc[p]!=p]
    return {p: loc[p] for p in moved}
def tools(kindname, base):
    out=[]
    for b in base:
        for X in [""]+SAFE1+[a+" "+c for a in SAFE1 for c in SAFE1 if a[0]!=c[0]]:
            seq = (X+" "+b+" "+invert(X)).strip() if X else b
            out.append(seq)
    return out
