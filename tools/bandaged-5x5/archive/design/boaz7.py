import io,contextlib,itertools
with contextlib.redirect_stdout(io.StringIO()):
    from ysim6 import options6, mirror
    from ystep2 import good_bars, ntop, WXI, slot, TOP_SLOTS
    from cases import case
    import lib
import model as m
from lib import inv, bseq, HOME
E={'flat':["r' Dw r","Bw r Bw'"], 'side':["Bw r' Bw'","Fw d' Fw'","F' r2 F","R d2 R'","R' b2 R","F l2 F'"],
   'stand':["r Dw r' Dw' r'","Fw Rw f2 Rw' Fw'"]}
def libE():
    L={}
    for k,algs in E.items():
        L[k]=[]
        for a in algs: L[k]+=[a,mirror(a)]
    return L
OPTS=list(options6(libE()))
for mv in ["y","y'","y2"]: lib.SPEC[mv]=m.move_spec(mv)
def cpos(seq):  # U centre position after seq
    p=(0,2,0)
    for mv in seq:
        ax,layers,k=m.move_spec(mv)
        if p[ax] in layers: p=m.rot(p,ax,k)
    return p
iC2=HOME.index(((2,2,1),(2,1,1))); iC4=HOME.index(((2,2,-1),(2,1,-1)))
VERT=((2,-2,-1),(2,-1,-1)); HORZ=((-2,-1,2),(-2,-1,1))
for name,(a,b) in {'red-c2 bar vertical':(iC2,iC4),'swapped':(iC4,iC2)}.items():
    b0=list(HOME); b0[a]=VERT; b0[b]=HORZ; b0=tuple(b0)
    print(name, 'cases', case(VERT), case(HORZ), 'up', ntop(b0), 'blocked:', ''.join(f for f in 'UuDdRrLlFfBb' if lib.bmove(b0,f) is None))
    sols=[]
    for n1,s1 in OPTS:
        b1=bseq(b0,s1)
        if b1 is None or not good_bars(b1) or ntop(b1)<=ntop(b0) or cpos(s1)!=(0,2,0): continue
        for n2,s2 in OPTS:
            b2=bseq(b1,s2)
            if b2 is None or not good_bars(b2) or ntop(b2)<8 or cpos(s2)!=(0,2,0): continue
            sols.append((len(s1)+len(s2),' '.join(s1),' '.join(s2)))
    sols.sort()
    print('  solutions',len(sols))
    for s in sols[:25]: print('  ',s)
