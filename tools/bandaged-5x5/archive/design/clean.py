import pickle, numpy as np
from finish2 import E_of, m
from lib import ALL, inv
import sys,os
sys.path.insert(0,'../align'); os.chdir('../align'); from full import STATE; os.chdir('../design')
fr,used,rest=pickle.load(open('boaz_solution2.pkl','rb'))
groups=[('frame',fr)]+[('shape',u.split()) for u in used]+[('fix',list(r)) for r in rest]
EM={mv:tuple(E_of([mv])) for mv in ALL}
BYE={v:k for k,v in EM.items()}
ROT=['y',"y'",'y2','x',"x'",'x2','z',"z'",'z2']
def conj(rot, mv):
    # Y = rot^-1? we keep pending rotation R (list); seq R X == Y R  => Y = R X R^-1
    E=tuple(E_of(rot+[mv]+inv(rot)))
    return BYE[E]
pending=[]; out=[]
for name,g in groups:
    ng=[]
    for mv in g:
        if mv in ROT: pending=pending+[mv]; continue
        ng.append(conj(pending,mv))
    out.append((name,ng))
print('pending at end',pending, E_of(pending).tolist()==list(range(m.NS)))
def simp(seq):
    # cancel/merge adjacent same move
    st=[]
    amt={'':1,"'":3,'2':2}
    for mv in seq:
        if st and st[-1][:-1 if st[-1][-1] in "'2" else None]==mv[:-1 if mv[-1] in "'2" else None]:
            b=mv[:-1] if mv[-1] in "'2" else mv
            a=st.pop(); n=(amt[a[len(b):]]+amt[mv[len(b):]])%4
            if n: st.append(b+{1:'',2:'2',3:"'"}[n])
        else: st.append(mv)
    return st
out=[(n,simp(g)) for n,g in out]
allm=[x for n,g in out for x in g]
fin=m.run(' '.join(allm), STATE, m.BARS, check=True)
ok=all(m.STICKERS[fin[i]][1]==m.STICKERS[i][1] for i in range(m.NS))
print('total',len(allm),'groups',len(out),'ok',ok)
for n,g in out: print(n,len(g),' '.join(g))
pickle.dump(out,open('boaz_final.pkl','wb'))
