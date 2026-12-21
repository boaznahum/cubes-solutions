import io, contextlib, pickle, collections
with contextlib.redirect_stdout(io.StringIO()):
    from lib1 import *
exec("\n".join(l for l in open('s2cases.py').read().split("ALIGN=")[0].split("\n")[3:]))
def standing(pq):
    p,q=pq; return m.kind(p)=="wing" and p[1]==-2 and q[1]==-1
def keep(b):
    return all(b[j]==HOME[j] for j in range(len(HOME)) if j!=I)
ALIGN=["","Dw","Dw'","Dw2"]
XS=[a+s for a in ["F","R","L","B"] for s in ("","'","2")]
SS=[a+s for a in ["r","l","f","b","d","D"] for s in ("","'","2")]
S2=[[a] for a in SS]+[[a,b] for a in SS for b in SS if a[0]!=b[0]]
SINGLE=[[a] for a in SS]
res=pickle.load(open('s2cases.pkl','rb'))
for pq,f in res.items():
    if not f or standing(pq) or slot(pq)==((1,2,2),(1,1,2)): continue
    start=list(HOME); start[I]=pq; start=tuple(start)
    found=[]
    for P in ALIGN:
        for s in SINGLE:
            seq=([P] if P else [])+s
            b=bseq(start,seq)
            if b is not None and keep(b) and standing(b[I]): found.append(' '.join(seq))
        for X in XS:
            for s in S2:
                seq=([P] if P else [])+[X]+s+inv([X])
                b=bseq(start,seq)
                if b is not None and keep(b) and standing(b[I]): found.append(' '.join(seq))
    found.sort(key=lambda s:(len(s.split()),s))
    print(desc(*pq),'|',len(found),'|',' ; '.join(found[:8]))
