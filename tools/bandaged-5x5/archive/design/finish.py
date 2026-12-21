"""From a shape state (frame solved, all 16 pairs in top slots), solve the rest with library commutators."""
from lib1 import *
import pickle, collections, random, itertools
LIB=pickle.load(open('shapelib.pkl','rb'))
def kinds_of(key): return {k.rstrip('0123456789') for k in key.split('|')[1].split(',') if k}
PH_WX=[s for k,v in LIB.items() if k.startswith('wx') for s in v[:40]]
PH_W=[s for k,v in LIB.items() if not k.startswith('wx') and 'wing' in kinds_of(k) for s in v[:40]]
PH_X=[s for k,v in LIB.items() if not k.startswith('wx') and kinds_of(k)<= {'x','t'} and 'x' in kinds_of(k) for s in v[:60]]
PH_T=[s for k,v in LIB.items() if not k.startswith('wx') and kinds_of(k)=={'t'} for s in v[:60]]
for mv in ['y',"y'",'y2']: P[mv]=m.perm(mv)
SETS=[[]]
base=[['D'],["D'"],['D2'],['d'],["d'"],['d2'],['Uw'],["Uw'"],['Uw2'],['E'],["E'"],['E2']]
SETS+=base+[a+b for a in base for b in base if a[0][0]!=b[0][0]]
YS=[[],['y'],['y2'],["y'"]]
WXP=[(p,q) for p,q in m.BARS if m.kind(p)=='wing']
def score(st, ph):
    loc=m.where(st)
    if ph=='wx': return sum(loc[p]==p and loc[q]==q for p,q in WXP)
    if ph=='wing': return sum(loc[p]==p for p in m.POSITIONS if m.kind(p)=='wing')
    def col_ok(p):
        i=m.PIECE_ST[p][0]; return m.STICKERS[st[i]][1]==m.STICKERS[i][1]
    return sum(col_ok(p) for p in m.POSITIONS if m.kind(p)==ph)
TOTAL={'wx':8,'wing':24,'x':24,'t':24}
LIBS={'wx':PH_WX,'wing':PH_W,'x':PH_X,'t':PH_T}
ORDER=['wx','wing','x','t']
def keeps(st0, st, ph):
    # earlier phases unchanged, shape kept
    for q in ORDER[:ORDER.index(ph)]:
        if score(st,q)<score(st0,q): return False
    return frame_ok(st)
def legal_from(st, seq):
    for mv in seq:
        if not m.allowed(st,mv,m.BARS): return None
        st=m.apply(st,mv)
    return st
def solve_phase(st, ph, out, maxit=60, rng=random.Random(1)):
    for it in range(maxit):
        sc=score(st,ph)
        if sc==TOTAL[ph]: return st
        best=None
        for Y in YS:
            for S in SETS:
                pre=Y+S
                st1=legal_from(st,pre)
                if st1 is None: continue
                for core in LIBS[ph]:
                    st2=legal_from(st1,core)
                    if st2 is None: continue
                    st3=legal_from(st2,inv(pre))
                    if st3 is None: continue
                    s3=score(st3,ph)
                    if s3>sc and keeps(st,st3,ph):
                        seq=pre+core+inv(pre)
                        if best is None or (s3,-len(seq))>(best[0],-len(best[1])): best=(s3,seq,st3)
            if best and best[0]-sc>=3: break
        if best is None: out.append(('STUCK',ph,sc)); return None
        out.append((ph,' '.join(best[1]))); st=best[2]
    return None
if __name__=="__main__":
    print({k:len(v) for k,v in LIBS.items()})
