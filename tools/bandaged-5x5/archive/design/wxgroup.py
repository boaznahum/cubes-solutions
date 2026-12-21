import pickle, io, contextlib, collections
with contextlib.redirect_stdout(io.StringIO()):
    from lib1 import *
    import model as m
exec(open('wxan.py').read().split("ops=pickle")[0].split("print(")[0])
ops=pickle.load(open('wxops.pkl','rb'))
for mv in ["y","y'","y2"]:
    import lib; lib.SPEC[mv]=m.move_spec(mv)
NAMES=[name(s) for s in SL]
# generator: slot permutation as mapping slot index -> slot index for content
def perm_of_seq(seq):
    b=bseq(HOME,seq)
    if b is None: return None
    if any(b[i]!=HOME[i] for i in range(len(HOME)) if i not in WXI): return None
    pos=[SL.index(slot(b[i])) if slot(b[i]) in SL else -1 for i in WXI]
    if -1 in pos: return None
    return tuple(pos)   # tile from slot k goes to slot pos[k]
gens={}
for pos,seq in ops:
    for Y in ["","y","y2","y'"]:
        s=(Y.split() if Y else [])+list(seq)+(inv(Y.split()) if Y else [])
        p=perm_of_seq(s)
        if p is None: continue
        if p not in gens or len(s)<len(gens[p]): gens[p]=s
print('generators',len(gens))
def comp(p,q):  # apply p then q
    return tuple(q[p[k]] for k in range(8))
start=tuple(range(8)); prev={start:None}; dq=collections.deque([start])
while dq:
    s=dq.popleft()
    for g,seq in gens.items():
        n=comp(s,g)
        if n not in prev: prev[n]=(s,g); dq.append(n)
print('group size',len(prev))
L=[i for i,n in enumerate(NAMES) if n.endswith('-L')]; R=[i for i,n in enumerate(NAMES) if n.endswith('-R')]
def depth(p):
    d=0
    while prev[p]: p=prev[p][0]; d+=1
    return d
def word(p):
    out=[]
    while prev[p]: s,g=prev[p]; out.append(gens[g]); p=s
    return out[::-1]
def show(p): 
    from itertools import count
    seen=set(); cyc=[]
    for i in range(8):
        if i in seen or p[i]==i: continue
        c=[i]; j=p[i]; seen.add(i)
        while j!=i: c.append(j); seen.add(j); j=p[j]
        cyc.append('('+' '.join(NAMES[k] for k in c)+')')
    return ''.join(cyc)
import itertools
def mk(cyc):
    p=list(range(8))
    for c in cyc:
        for a,b in zip(c,c[1:]+c[:1]): p[a]=b
    return tuple(p)
tests={'3-cycle L only':mk([L[:3]]),'3-cycle R only':mk([R[:3]]),'two swaps L only':mk([L[:2],L[2:]]),'one swap L only':mk([L[:2]]),'swap L + swap R':mk([L[:2],R[:2]])}
for k,p in tests.items():
    if p in prev:
        w=word(p); print(k, show(p), '| ops',len(w),'| moves',sum(map(len,w)),'|', ' / '.join(' '.join(x) for x in w))
    else: print(k, 'impossible')
