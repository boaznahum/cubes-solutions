import pickle, numpy as np, finish2
from finish2 import *
from wxsolve import solve_wx
W=[p for p in m.POSITIONS if m.kind(p)=='wing']
def wperm(st):
    loc=m.where(list(st)); perm=[W.index(loc[p]) for p in W]
    seen=set(); par=0
    for i in range(len(W)):
        if i in seen: continue
        j=i;L=0
        while j not in seen: seen.add(j); j=perm[j]; L+=1
        par+=L-1
    return par%2, sum(perm[i]!=i for i in range(len(W)))
if __name__=='__main__':
    fm,used,st2=pickle.load(open('shape_state.pkl','rb'))
    st=np.array(st2)
    for q in solve_wx(st): st=st[E_of(q)]
    print('wing parity, misplaced', wperm(st), sc(st,'wing'))
    pickle.dump(st,open('wx_state.pkl','wb'))
