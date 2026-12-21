import pickle, io, contextlib, collections
with contextlib.redirect_stdout(io.StringIO()):
    from lib1 import *
exec(open('wx1class.py').read().split("Xs=[")[0].split("with contextlib")[0])
exec("\n".join(open('wx1class.py').read().split("\n")[3:30]))
ops=pickle.load(open('wxops.pkl','rb'))
one=pickle.load(open('wx1.pkl','rb'))
gens={}
for pos,seq in ops:
    p=pos_of(list(seq))
    if p and (p not in gens or len(seq)<len(gens[p])): gens[p]=list(seq)
for k,seq in one.items():
    p=pos_of(seq); gens.setdefault(p,seq)
def comp(p,q): return tuple(q[p[k]] for k in range(8))
start=tuple(range(8)); prev={start:None}; dq=collections.deque([start])
while dq:
    s=dq.popleft()
    for g in gens:
        n=comp(s,g)
        if n not in prev: prev[n]=(s,g); dq.append(n)
print('gens',len(gens),'group size',len(prev))
L=[i for i,n in enumerate(NAMES) if n.endswith('-L')]; R=[i for i,n in enumerate(NAMES) if n.endswith('-R')]
print('L',[NAMES[i] for i in L],'R',[NAMES[i] for i in R])
