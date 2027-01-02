"""Sequences from another page, in all 24 ways to hold the cube: which hold is ours, and what does each one do to the places?
First use: multiwingspan.co.uk (its D turns the middle layer along; C and A turn the whole cube round the single corner).

    python3 -B tools/bandaged-3x3-tiles/other_holds.py
"""
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "../../guides/bandaged-3x3-tiles")]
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
# whole-cube holds: hold[face as the reader says it] = our face. Rotations as face permutations
OPP=dict(zip("UDFBLR","DUBFRL"))
VEC=M.NORMAL
def rots():
    for p in itertools.permutations("UDFBLR",3):
        h=dict(zip("UFR",p))
        if len({x for v in p for x in (v,OPP[v])})<6: continue
        a,b,c=(VEC[h[k]] for k in "UFR")
        det=a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
        a0,b0,c0=(VEC[k] for k in "UFR")
        det0=a0[0]*(b0[1]*c0[2]-b0[2]*c0[1])-a0[1]*(b0[0]*c0[2]-b0[2]*c0[0])+a0[2]*(b0[0]*c0[1]-b0[1]*c0[0])
        if det!=det0: continue
        for k in "UFR": h[OPP[k]]=OPP[h[k]]
        yield h
def turned(h,axis,n):       # the reader's hold after the whole cube is turned like the clockwise face `axis`, n quarters
    cyc_={"U":"FLBR","D":"FRBL","R":"UBDF","L":"UFDB","F":"URDL","B":"ULDR"}[axis]
    for _ in range(n%4):
        g=dict(h)
        for i,f in enumerate(cyc_): g[cyc_[(i+1)%4]]=h[f]
        h=g
    return h
def convert(seq,h,slab="D",cdir=1):
    """The reader's sequence in our letters. slab: these faces turn with the middle layer = whole-cube turn + the other side."""
    out=[]; Q={"":1,"'":3,"2":2}; S={1:"",3:"'",2:"2"}
    for t in seq.split():
        if t in "CA":
            d=cdir if t=="C" else -cdir
            c="URF" if d==1 else "UFR"
            g=dict(h)
            for i in range(3): g[c[(i+1)%3]]=h[c[i]]; g[OPP[c[(i+1)%3]]]=h[OPP[c[i]]]
            h=g; continue
        f,n=t[0],Q[t[1:]]
        if f in slab:
            # slab D n = the whole cube like D n, then the other side U turned n (clockwise as seen from it)
            h=turned(h,f,n); out.append(h[OPP[f]]+S[n])
        else: out.append(h[f]+S[n])
    return " ".join(out)
SEQ={"five":"F R U F R' F2 U'","C five A":"C F R U F R' F2 U' A","A five C":"A F R U F R' F2 U' C","corner BL":"R D R' F R U F R' F2 U' R D' R'","three":"R U R' F2 L F L' U' F","swap":"U L F2 R' F L' F2 R F' U'","three slab L":"R U R' F2 L F L' U' F"}
if __name__=="__main__":
    for n,s in SEQ.items():
        for h in rots():
            for cd in (1,-1) if ("C" in s or "A" in s) else (1,):
                q=convert(s,h,"D" if "slab" not in n else "DL",cd)
                if any(x[0] in "LD" for x in q.split()) or not M.possible(q): continue
                g=ex(q)
                if g: print(n.ljust(12),"hold U F R =",h["U"]+h["F"]+h["R"],cd,"|",q.ljust(40),cyc(g))
