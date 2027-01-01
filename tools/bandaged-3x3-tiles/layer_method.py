"""The layer method of multiwingspan.co.uk (Boaz, 31 December 2026: "It's much, much simpler. Can you use it?") on our model.

    python3 -B tools/bandaged-3x3-tiles/layer_method.py

Hold orange on top, white in front. Bottom layer first (the four pairs with red), then the top layer (the three with orange).
Prints what each of the five sequences does to the seven places, then plays the method from all 2,520 exchanges of the pairs.
"""
import itertools
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../guides/bandaged-3x3-tiles"))
import model as M
N={"white-green-red":1,"white-green-orange":2,"white-blue-red":3,"yellow-blue-red":4,"yellow-blue-orange":5,"yellow-green-orange":6,"yellow-green-red":7}
def ex(seq):
    st=M.run(seq)
    if M.shape(st)!=M.shape(M.SOLVED): return None
    return {N[b]:N[M.BLOCK_OF[M.block_places(st,b)[0]]] for b in M.PAIRS}
def cyc(g):
    if g is None: return 'other shape'
    out=[];seen=set()
    for i in range(1,8):
        if i in seen or g[i]==i: continue
        c=[i];seen.add(i);j=g[i]
        while j!=i: c.append(j);seen.add(j);j=g[j]
        out.append("→".join(map(str,c)))
    return out or 'nothing'
H={"U":"R","F":"U","R":"F","D":"L","B":"D","L":"B"}      # orange on top, white in front, blue right, green left
hand=lambda s:" ".join(H[t[0]]+t[1:] for t in s.split())
S={"loop":"F R U F R' F2 U'","in-back":"U2 L U' F' L' U' F","in-front":"U F R U F' U2 R'","swap":"U L F2 R' F L' F2 R F' U'","top":"R U R' F2 L F L' U' F"}
E_={}
for n,s in S.items():
    ok=M.possible(hand(s)); E_[n]=ex(hand(s)) if ok else None
    print(n.ljust(9),s.ljust(30),"=",hand(s).ljust(30),cyc(E_[n]) if ok else "blocked")
L=lambda n:len(S[n].split())
def solve(at):               # at[pair number]=place
    at=dict(at);t=[0]*5
    def do(n,k):
        for p in at: at[p]=E_[n][at[p]]
        t[k]+=L(n)
    if at[7]!=7:
        if at[7]==3: do("in-back",0)
        while at[7]!=2: do("loop",0)
        do("in-back",0)
    if at[3]!=3:
        while at[3]!=1: do("loop",1)
        do("in-front",1)
    while at[4]!=4: do("loop",2)
    if at[1]!=1:
        while at[1]!=6: do("top",3)
        do("swap",3)
    while at[2]!=2: do("top",4)
    assert all(at[p]==p for p in at),at
    return t
T=[]
for p in itertools.permutations(range(1,8)):
    if sum(p[i]>p[j] for i in range(7) for j in range(i+1,7))%2: continue
    T.append(solve(dict(zip(range(1,8),p))))
print(len(T),"exchanges; average",round(sum(map(sum,T))/len(T),1),"most",max(map(sum,T)),"per part",[round(sum(x[i] for x in T)/len(T),1) for i in range(5)])
