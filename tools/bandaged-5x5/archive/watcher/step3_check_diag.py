import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../guides/bandaged-5x5'))
import solve_test as t, model as m
from collections import Counter
bad=Counter()
for kind,i in [("full",1),("full",3),("full",6),("tiles-up",1),("tiles-up",2),("tiles-up",6)]:
    r=t.Run(t.make(kind,1,i))
    for name,f in t.STEPS:
        if name=="3": break
        f(r)
    seq=t.beginner_moves(r.st,["solve"])
    ids=t.verify(seq,"3",("Uw","Dw"))   # no checks
    # walk: find each alg start and test its check
    toks=seq.split(); algs={c["id"]:c for c in t.step_algs("3")}
    st=r.st; j=0
    # greedy re-walk: find alg occurrences in order
    for cid in ids:
        mv=algs[cid]["moves"].split()
        while toks[j:j+len(mv)]!=mv: st=m.run(toks[j],st); j+=1
        chk=algs[cid]["conditions"].get("check")
        if chk and not t.holds(st,chk):
            bad[cid]+=1; print(kind,i,cid,"check fails:",chk)
        st=m.run(" ".join(mv),st); j+=len(mv)
print(bad)
# detail for full 1
r=t.Run(t.make("full",1,1))
for name,f in t.STEPS:
    if name=="3": break
    f(r)
seq=t.beginner_moves(r.st,["solve"]); toks=seq.split()
ids=t.verify(seq,"3",("Uw","Dw")); algs={c["id"]:c for c in t.step_algs("3")}
st=r.st; j=0
for cid in ids:
    mv=algs[cid]["moves"].split()
    while toks[j:j+len(mv)]!=mv: st=m.run(toks[j],st); j+=1
    chk=algs[cid]["conditions"].get("check")
    if chk and not t.holds(st,chk):
        print("F13",m.facelet(st,'F',1,3),"U53",m.facelet(st,'U',5,3),"centres F R U",[m.facelet(st,x,3,3) for x in "FRU"])
        print("slot FR: F23",m.facelet(st,'F',2,3),"F32?",[m.facelet(st,'F',3,5),m.facelet(st,'R',3,1)])
        break
    st=m.run(" ".join(mv),st); j+=len(mv)
