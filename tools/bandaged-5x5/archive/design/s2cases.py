import io, contextlib, itertools, collections, pickle
with contextlib.redirect_stdout(io.StringIO()):
    from lib1 import *
for mv in ["u","u'","u2"]:
    import lib; lib.SPEC[mv]=m.move_spec(mv)
SL=[slot(HOME[i]) for i in WXI]
TOPS=set(SL)
# the down tile: the one whose home is the front, right of centre (blue-R)
I=[i for i in WXI if slot(HOME[i])==((1,2,2),(1,1,2))][0]
occupied={p for j,b in enumerate(HOME) if j!=I for p in b}
plc=[]
for p in m.POSITIONS:
    if m.kind(p)!="wing" or p in occupied: continue
    for q in m.POSITIONS:
        if m.kind(q)=="x" and q not in occupied and sum(abs(a-b) for a,b in zip(p,q))==1:
            plc.append((p,q))
def done(b):
    if any(b[j]!=HOME[j] for j in range(len(HOME)) if j not in WXI): return False
    return all(slot(b[j]) in TOPS for j in WXI)
def desc(p,q):
    x,y,z=p; X=q
    n=tuple(q[k]-p[k] for k in range(3))
    # face the X is on
    fx=[k for k in range(3) if abs(q[k])==2][0]
    face={(0,1):'R',(0,-1):'L',(1,1):'U',(1,-1):'D',(2,1):'F',(2,-1):'B'}[(fx,1 if q[fx]>0 else -1)]
    if face in 'UD': kind='flat on '+('yellow' if face=='U' else 'white')
    elif abs(p[1])==2: kind='standing at the '+('top' if p[1]>0 else 'bottom')
    else: kind='lying in row '+str(3-p[1])
    return f"{kind} of {face}, wing {p} X {q}"
ALIGN=["","d","d'","d2","D","D'","D2","Dw","Dw'","Dw2"]
XS=[a+s for a in ["F","R","L","B","Fw","Rw","Lw","Bw"] for s in ("","'","2")]
SS=[a+s for a in ["r","l","f","b","d","u","D","Dw"] for s in ("","'","2")]
S2=[[a] for a in SS]+[[a,b] for a in SS for b in SS if a[0]!=b[0]]
SLC=[a+s for a in "rlfb" for s in ("","'","2")]
YY=[a+s for a in ["Dw","D","d"] for s in ("","'","2")]
res={}
for pq in plc:
    start=list(HOME); start[I]=pq; start=tuple(start)
    found=[]
    for P in ALIGN:
        b0=bseq(start,[P]) if P else start
        if b0 is None: continue
        for X in XS:
            for s in S2:
                seq=([P] if P else [])+[X]+s+inv([X])
                b=bseq(start,seq)
                if b is not None and done(b): found.append(' '.join(seq))
        for X in SLC:
            for Y in YY:
                seq=([P] if P else [])+[X,Y]+inv([X])+inv([Y])+inv([X])
                b=bseq(start,seq)
                if b is not None and done(b): found.append(' '.join(seq))
    res[pq]=found
    best=sorted(found,key=lambda s:(len(s.split()),s))[:6]
    print(desc(*pq),'|',len(found),'|',' ; '.join(best))
pickle.dump(res,open('s2cases.pkl','wb'))
