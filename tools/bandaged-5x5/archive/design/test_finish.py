from finish2 import *
import random, time
# make a shape state: random legal shape-preserving mess from solved: apply random library seqs conjugated
rng=random.Random(3)
st=np.arange(NS)
allc=[c for ph in ORDER for c in LIBS[ph]]
for _ in range(40):
    p=rng.choice(PRE); c=rng.choice(allc); st=st[E_of(p+c+inv(p))]
out=[]; t=time.time()
r=solve_shape(st,out)
print('done' if r is not None else 'fail', time.time()-t, [o[0] for o in out][-5:], len(out), sum(len(o[1]) for o in out if o[0] in ORDER))
print(out[-1])
# replay to stuck point
st=np.arange(NS); rng=random.Random(3)
for _ in range(40):
    p=rng.choice(PRE); c=rng.choice(allc); st=st[E_of(p+c+inv(p))]
for o in out:
    if o[0] in ORDER: st=st[E_of(o[1])]
loc=m.where(tuple(st))
bad=[p for p in m.POSITIONS if m.kind(p)=='wing' and loc[p]!=p]
print('unsolved wings (home -> now):',[(p,loc[p]) for p in bad])
