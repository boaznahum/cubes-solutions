import sys, itertools, pickle; sys.path.insert(0, '.')
exec(open('tools/bandaged-5x5/archive/search2.py').read().split("G = [")[0])
base = """R2 f L2 f' R2 f L2 f'
R2 f' L2 f R2 f' L2 f
R2 b L2 b' R2 b L2 b'
R2 b' L2 b R2 b' L2 b
F2 r B2 r' F2 r B2 r'
F2 r' B2 r F2 r' B2 r
F2 l B2 l' F2 l B2 l'
F2 l' B2 l F2 l' B2 l""".split("\n")
base += [invert(b) for b in base]
# whole-cube orientations that keep U/D axis: y^k and x2 y^k -> conjugate by rotation moves
ROT = ["", "y", "y2", "y'", "x2", "x2 y", "x2 y2", "x2 y'"]
def rotname(seq, rot):
    # express rotated alg as moves: rot seq rot^-1 (rotations are legal; but give reader-free version by relabel)
    return (rot+" "+seq+" "+invert(rot)).strip() if rot else seq
SAFE1 = ["","r","r'","r2","l","l'","l2","f","f'","f2","b","b'","b2","R2","L2","F2","B2","Uw","Uw'","Uw2","Dw","Dw'","Dw2","E","E'","E2"]
tools=[]
for b in base:
    for r in ROT:
        t = rotname(b, r)
        for X in SAFE1:
            seq = (X+" "+t+" "+invert(X)).strip() if X else t
            tools.append(seq)
ok=[t for t in tools if legal_all(t)]
print(len(tools), len(ok))
pickle.dump(ok, open('tools/bandaged-5x5/archive/wtools.pkl','wb'))
