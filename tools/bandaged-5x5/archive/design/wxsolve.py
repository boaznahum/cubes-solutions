"""Pair phase: BFS over slot transpositions that library ops (conjugated) perform."""
import numpy as np, itertools
from finish2 import *
slots=[p for p,q in WXP]
SI={p:i for i,p in enumerate(slots)}
def ops():
    found={}
    for pres in (PRE,PRE2):
        for p in pres:
            Ea,Eb=EPRE[tuple(p)]
            for c,Ec in ECORE['wx']+EXTRA:
                E=Ea[Ec[Eb]]
                st=np.arange(NS)[E]
                loc=m.where(list(st))
                mv=[(SI[p0],SI[loc[p0]]) for p0,q in WXP if loc[p0]!=p0]
                key=tuple(sorted(mv))
                seq=p+c+inv(p)
                if key not in found or len(seq)<len(found[key]): found[key]=seq
    return found
import pickle as _p
EXTRA=[(q,E_of(q)) for _,q in _p.load(open('wxops.pkl','rb'))]
OPS=None
def solve_wx(st):
    global OPS
    if OPS is None: OPS=ops()
    loc=m.where(list(st))
    start=tuple(SI[loc[p]] for p,q in WXP)  # pair i sits in slot start[i]
    goal=tuple(range(8))
    from collections import deque
    prev={start:None}; dq=deque([start])
    while dq:
        s=dq.popleft()
        if s==goal: break
        for key,seq in OPS.items():
            mp=dict(key)  # slot a -> slot b
            n=tuple(mp.get(x,x) for x in s)
            if n not in prev: prev[n]=(s,seq); dq.append(n)
    path=[]; s=goal
    while prev[s]: s0,seq=prev[s]; path.append(seq); s=s0
    return path[::-1]
if __name__=="__main__":
    import pickle
    fm,used,st2=pickle.load(open('shape_state.pkl','rb'))
    o=ops(); print(len(o), sorted(o)[:10])
    OPS=o
    path=solve_wx(np.array(st2)); print(len(path),[' '.join(p) for p in path])
