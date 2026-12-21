"""Fast shape-phase solver (numpy). Conjugating by D,d,E,Uw,y keeps the long tiles' places, so legality of
every library sequence from the shape is unchanged; the final move list is still checked turn by turn."""
from finish import LIBS, ORDER, inv, m, frame_ok, WXP
import numpy as np, itertools, sys
NS=m.NS
def E_of(seq):
    E=np.arange(NS)
    for mv in seq:
        pm=np.array(m.perm(mv)); pinv=np.empty(NS,int); pinv[pm]=np.arange(NS)
        E=E[pinv]
    return E
NORM=np.array([m.SIDX and list(m.NORMAL.values()).index(n) for p,n in m.STICKERS])
def idx(kind): return np.array([i for p in m.POSITIONS if m.kind(p)==kind for i in m.PIECE_ST[p]])
IW=idx('wing'); IX=idx('x'); IT=idx('t')
IWX=np.array([i for p,q in WXP for i in m.PIECE_ST[p]+m.PIECE_ST[q]])
FR=np.array([i for p in m.POSITIONS if m.kind(p) in('corner','midge','centre') for i in m.PIECE_ST[p]])
def sc(st,ph):
    if ph=='wx': return int((st[IWX]==IWX).sum())//3   # 3 stickers per pair
    if ph=='wing': return int((st[IW]==IW).sum())//2
    I=IX if ph=='x' else IT
    return int((NORM[st[I]]==NORM[I]).sum())
TOT={'wx':8,'wing':24,'x':24,'t':24}
base=[[]]+[[a] for a in ['D',"D'",'D2','d',"d'",'d2','Uw',"Uw'",'Uw2','E',"E'",'E2']]
PRE=[]
for Y in [[],['y'],['y2'],["y'"]]:
    for S in base: PRE.append(Y+S)
PRE2=[]
for Y in [[],['y'],['y2'],["y'"]]:
    for a in base[1:]:
        for b in base[1:]:
            if a[0][0]!=b[0][0]: PRE2.append(Y+a+b)
EPRE={tuple(p):(E_of(p),E_of(inv(p))) for p in PRE+PRE2}
import pickle
CYC=pickle.load(open('cyc.pkl','rb'))
LIBS=dict(LIBS)
LIBS['wing']=CYC['wing3']+LIBS['wing']
LIBS['x']=CYC['x3']
LIBS['t']=CYC['t3'][:400]
ECORE={ph:[(c,E_of(c)) for c in LIBS[ph]] for ph in ORDER}
def keeps(st, ph, s0):
    if not (st[FR]==FR).all(): return False
    for q in ORDER[:ORDER.index(ph)]:
        if sc(st,q)<s0[q]: return False
    return True
def solve_phase(st, ph, out, maxit=80):
    for it in range(maxit):
        s=sc(st,ph)
        if s==TOT[ph]: return st
        s0={q:sc(st,q) for q in ORDER}
        best=None
        for pres in (PRE,PRE2):
            for p in pres:
                Ea,Eb=EPRE[tuple(p)]
                for c,Ec in ECORE[ph]:
                    Etot=Ea[Ec[Eb]]
                    n=st[Etot]
                    v=sc(n,ph)
                    if v>s and keeps(n,ph,s0):
                        seq=p+c+inv(p)
                        if best is None or (v,-len(seq))>(best[0],-len(best[1])): best=(v,seq,n)
            if best: break
        if best is None:
            # sideways move: any candidate that keeps the score, then try again
            import random as _r
            rr=_r.Random(it)
            for _ in range(2000):
                p=rr.choice(PRE); Ea,Eb=EPRE[tuple(p)]; c,Ec=rr.choice(ECORE[ph]); n=st[Ea[Ec[Eb]]]
                if sc(n,ph)>=s-2 and keeps(n,ph,s0):
                    best=(sc(n,ph),p+c+inv(p),n); break
            if best is None: out.append(('STUCK',ph,s)); return None
        out.append((ph,best[1])); st=best[2]
    out.append(('MAXIT',ph)); return None
def solve_shape(st, out):
    st=np.array(st)
    for ph in ORDER:
        st=solve_phase(st,ph,out)
        if st is None: return None
    return st
