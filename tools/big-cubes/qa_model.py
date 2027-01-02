"""The QA's test of guides/big-cubes/model.py: a second cube, written another way, must turn the same; and each sequence with
one wrong, missing or doubled turn must fail its check. Run: python3 tools/big-cubes/qa_model.py [ROOT OF THE CHECKOUT]"""
import os,sys,random
sys.path.insert(0,(sys.argv[1] if len(sys.argv)>1 else os.path.dirname(__file__)+'/../..')+'/guides/big-cubes')
import model as M, numpy as np
# independent cube: stickers as points, turned by rotation matrices; clockwise seen from outside = -90 deg about the outward normal
V={'U':(0,1,0),'D':(0,-1,0),'R':(1,0,0),'L':(-1,0,0),'F':(0,0,1),'B':(0,0,-1)}
def R90(ax):
    x,y,z=ax; K=np.array([[0,-z,y],[z,0,-x],[-y,x,0]]); a=np.array(ax)
    return np.outer(a,a)-K
def play(n,toks):
    pl,_=M.stickers(n); P=np.array([p for p,_ in pl]); N=np.array([[d if k==a else 0 for k in range(3)] for _,(a,d) in pl]); P0,N0=P.copy(),N.copy()
    for t in toks:
        c=1
        if t[-1]=="'": c=3;t=t[:-1]
        elif t[-1]=='2' : c=2;t=t[:-1]
        num=int(t[0]) if t[0].isdigit() else None; t=t[1:] if num else t
        wide=t.endswith('w'); f=t[0]
        if f in 'xyz': f={'x':'R','y':'U','z':'F'}[f]; L=range(1,n+1)
        elif f in 'MES': f={'M':'L','E':'D','S':'F'}[f]; L=[(n+1)//2] if n%2 else range(2,n)
        elif f.islower(): f=f.upper(); L=[2]
        elif wide: L=range(1,(num or 2)+1)
        else: L=[num or 1]
        ax=np.array(V[f]); depth=(n-1-P@ax)//2+1; s=np.isin(depth,list(L)); Q=np.linalg.matrix_power(R90(V[f]),c)
        P[s]=P[s]@Q.T; N[s]=N[s]@Q.T
    ix={(tuple(p),tuple(v)):i for i,(p,v) in enumerate(zip(P0.tolist(),N0.tolist()))}
    st=[0]*len(P)
    for i,(p,v) in enumerate(zip(P.tolist(),N.tolist())): st[ix[tuple(p),tuple(v)]]=i
    return st
rnd=random.Random(7); k=0
for n in (4,5,6,7,8):
    base="U D L R F B u d l r f b M E S x y z Uw Rw Fw Lw Dw Bw 3U 3R 3F 3L 3D 3B 3Rw 3Uw".split()
    for _ in range(60):
        t=[rnd.choice(base)+rnd.choice(["","'","2"]) for _ in range(25)]; assert play(n,t)==M.Cube(n).play(' '.join(t)).state,(n,t); k+=1
for name,mv,sizes,_ in M.CHECKS:
    for n in sizes: assert play(n,M.flat(mv))==M.Cube(n).play(mv).state,name
print('independent cube agrees:',k,'random +',len(M.CHECKS),'checks')
def ok(r,n,t):
    try: return bool(r(M.Cube(n).play(' '.join(t))))
    except Exception: return False
tot=0
for name,mv,sizes,right in M.CHECKS:
    f=M.flat(mv)
    for n in sizes:
        good=M.Cube(n).play(mv).state
        muts=[f[:i]+f[i+1:] for i in range(len(f))]
        for i,t in enumerate(f):
            b=t.rstrip("'") if not t.endswith('2') else t[:-1]
            muts+=[f[:i]+[b+s]+f[i+1:] for s in ("","'","2") if b+s!=t]
        for m in muts:
            if M.Cube(n).play(' '.join(m)).state==good: continue
            tot+=1
            if ok(right,n,m): print('NOT CAUGHT',n,name,' '.join(m))
print('wrong versions tried:',tot)
