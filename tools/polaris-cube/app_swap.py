"""How SWAP in app_examples.py was found: Step 3's example with two swapped leaves, solved many times by the page's rules (all_cases.py),
the shortest solve written backwards from the solved puzzle.   python3 app_swap.py [SEED]        # 12 seconds"""
import random
import sys
import time
from itertools import product

import all_cases as A
from app_examples import swapped
import model as M
from model import START, corner

s0 = swapped()
keep=[];log={}
def P(seq,s=START):
    o=M.play(seq,s); keep.append(o); log[id(o)]=(s,seq); return o
def W(s,g):
    o=M.whole(s,g); keep.append(o); log[id(o)]=(s,None); return o
A.play,A.whole=P,W
best=None
t0, S = time.time(), int((sys.argv[1:] or [5])[0])
for i in range(S,S+100000):
    if time.time()-t0>12: break
    keep.clear();log.clear();random.seed(i)
    e,n=A.step3(s0,set())
    ch=[];x=e
    while x is not s0:
        p,q=log[id(x)]
        if q: ch.append((p,q))
        x=p
    out=[]
    for p,q in ch[::-1]:
        rot=next(g for g in M.ROTATIONS if all(M.piece_at(p,g(c))==M.cname(c) for c in M.CORNERS))
        for m in q.split():
            nm=M.LETTERS[m.rstrip("'")]; h=M.cname(next(c for c in M.CORNERS if rot(c)==corner(nm)))
            out.append((h.lower() if nm.islower() else h)+("'" if m[-1]=="'" else ""))
    if best is None or len(out)<len(best): best=out
u0=[m[:-1] if m[-1]=="'" else m+"'" for m in best[::-1]]
ok=[]
for a in product(("","urf","urf'"),("","dlf","dlf'"),("","ulb","ulb'"),("","drb","drb'")):
    u=[x for x in a if x]+u0
    if M.run(" ".join(u))==s0: ok.append(u)
print(len(best),["_".join(u) for u in ok])
