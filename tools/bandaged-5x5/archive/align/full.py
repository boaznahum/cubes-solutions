"""Full model state of Boaz's cube from the six photos."""
import sys, itertools; sys.path.insert(0,'.')
from state import BARS_NOW, ORIENT, m
from read import PH
from brute2 import build
CN={'Y':'U','W':'D','B':'F','G':'B','R':'R','O':'L'}
NORMALS={f:PH[f][0] for f in PH}
st=build(ORIENT, NORMALS)            # (pos, normal) -> colour letter
def mats():
    out=[]
    for perm in itertools.permutations(range(3)):
        for sg in itertools.product((1,-1),repeat=3):
            M=[[0]*3 for _ in range(3)]
            for i in range(3): M[i][perm[i]]=sg[i]
            det=(M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
            if det==1: out.append(M)
    return out
ROT=mats()
ap=lambda M,v: tuple(sum(M[i][j]*v[j] for j in range(3)) for i in range(3))
home_col=lambda n: m.FACE_OF[n]          # home sticker (h,n) has colour of face n
def candidates(p):
    """home pieces h and rotation M with M h = p and colours matching."""
    out=[]
    for h in m.POSITIONS:
        if m.kind(h)!=m.kind(p): continue
        for M in ROT:
            if ap(M,h)!=p: continue
            if all(CN[st[(p,ap(M,n))]]==home_col(n) for (_,n) in m.PIECE_ST_N[h]): out.append((h,M))
    return out
m.PIECE_ST_N={h:[m.STICKERS[i] for i in m.PIECE_ST[h]] for h in m.POSITIONS}
HOMEPARTNER={}
for a,b in m.BARS: HOMEPARTNER[a]=b; HOMEPARTNER[b]=a
assign={}   # current position -> (home, M)
cands={p:candidates(p) for p in m.POSITIONS}
for p,c in cands.items():
    if len(c)==1: assign[p]=c[0]
for a,b in BARS_NOW:
    for x,y in ((a,b),(b,a)):
        if x in assign and y not in assign:
            want=HOMEPARTNER[assign[x][0]]
            assign[y]=[c for c in cands[y] if c[0]==want][0]
used={h for h,_ in assign.values()}
for p,c in cands.items():
    if p in assign: continue
    h=[t for t in c if t[0] not in used][0]; assign[p]=h; used.add(h[0])
assert len(used)==len(m.POSITIONS)
state=[None]*m.NS
for p,(h,M) in assign.items():
    for (hh,n) in m.PIECE_ST_N[h]:
        state[m.SIDX[(p,ap(M,n))]]=m.SIDX[(h,n)]
STATE=tuple(state)
# check the bars of this state match the photos
loc=m.where(STATE)
mine=sorted(tuple(sorted((loc[a],loc[b]))) for a,b in m.BARS)
assert mine==sorted(tuple(sorted(x)) for x in BARS_NOW), "bars differ"
