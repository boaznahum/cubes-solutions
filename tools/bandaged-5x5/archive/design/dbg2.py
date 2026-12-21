import pickle, numpy as np, finish2
from finish2 import *
fm,used,st2=pickle.load(open('shape_state.pkl','rb'))
st=np.array(st2)
slots=[p for p,q in WXP]
def pp(st):
    loc=m.where(list(st)); return [slots.index(loc[p]) if loc[p] in slots else -1 for p,q in WXP]
print(pp(st), sc(st,'wx'))
for it in range(8):
    out=[]; r=finish2.solve_phase(st,'wx',out,maxit=1)
    seq=out[0][1] if out[0][0]=='wx' else None
    if seq is None: print(out); break
    st=st[E_of(seq)]
    print(' '.join(seq), pp(st), sc(st,'wx'))
