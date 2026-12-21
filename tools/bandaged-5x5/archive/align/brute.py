from read import *
import read, itertools
import model as m
OPP={'Y':'W','W':'Y','B':'G','G':'B','R':'O','O':'R'}
def cross(a,b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def neg(a): return tuple(-t for t in a)
def build(orient):
    st={}
    for f,(n,rt,up,g) in PH.items():
        rt,up=orient[f]
        for r,row in enumerate(g,1):
            for c,cell in enumerate(row.split(),1):
                def P(rr,cc): return tuple(2*n[i]+(cc-3)*rt[i]+(3-rr)*up[i] for i in range(3))
                if cell=='.': continue
                st[(P(r,c),n)]=cell[0]
                if '=' in cell: st[(P(r,c+1),n)]=cell[0]
                if '|' in cell: st[(P(r+1,c),n)]=cell[0]
    return st
def bads(st):
    out=[]
    for p in m.POSITIONS:
        ns=[n for n in m.NORMAL.values() if any(p[i]==2*n[i] and n[i] for i in range(3))]
        cols=[st.get((p,n)) for n in ns]
        if None in cols or len(cols)<2: continue
        if len(set(cols))<len(cols) or any(OPP[a]==b for a in cols for b in cols): out.append((m.kind(p),p,cols))
    return out
def rots(n,up):
    res=[]
    for k in range(4):
        rt=cross(up, n)  # right = up x toward viewer (toward = n)
        res.append((rt,up)); up=rt  # rotate: new up = old right
    return res
faces=[f for f in PH if f!='blue']
best=[]
for combo in itertools.product(range(4),repeat=len(faces)):
    orient={'blue':PH['blue'][1:3]}
    for f,k in zip(faces,combo): orient[f]=rots(PH[f][0],PH[f][2])[k]
    b=bads(build(orient)); best.append((len(b),combo))
best.sort(); print(best[:6])
