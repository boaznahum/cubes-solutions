"""Search example states (made from solved) for the step 2 extra moves' pictures and model checks (K=<case name>).
Design tool of the step 2 session (2026-12-21); run from guides/bandaged-5x5."""
import sys, itertools
sys.argv=["x","."]; sys.path.insert(0,"."); sys.path.insert(0,"../../tools/bandaged-5x5")
import model as m, step2_conditions as C
S1=[f+s for f in ("l","r","f","d","Dw") for s in ("","'","2")]
W=[a+b for a in ("Rw","Lw","Fw") for b in ("","'","2")]
MAC=S1+[f"{w} {y} {m.invert(w)}" for w in W for y in S1[:12]]
def info(s): return [(m.step2_down_kind(m.where(s),p,q)," ".join(C.tile_cells(s,p,q))) for p,q in C.down_tile(s)], sorted(m.step2_empties(s))
def fr(s): return all(m.where(s)[x]==x for x in m._top_frame())
def places(s): return {v for v in m.tile_places(s).values() if v}
def find(start, cells, empties, fulls, mv, depth=2):
    s0=m.run(start) if start else m.SOLVED
    for d in range(0,depth+1):
        for seq in itertools.product(MAC,repeat=d):
            q=" ".join(seq)
            if q and not m.legal(q,s0,m.BARS): continue
            s=m.run(q,s0) if q else s0
            if not fr(s): continue
            dn=info(s)[0]
            if cells not in [c for _,c in dn]: continue
            e=m.step2_empties(s)
            if not all(x in e for x in empties) or any(x in e for x in fulls): continue
            if not m.legal(mv,s,m.BARS): continue
            a=m.run(mv,s)
            if fr(a) and len(places(a))>=len(places(s)):
                return (start+" "+q).strip(), info(s), info(a)
which=sys.argv_w if False else None
import os
k=os.environ["K"]
if k=="turn-R": print(k, find("Rw f Rw'","F44 F45",[("F","L"),("B","L")],[],"Fw2 r Fw2"))
if k=="turn-L": print(k, find("Lw' f' Lw","F41 F42",[("F","R"),("B","R")],[],"Fw2 l' Fw2"))
if k=="yellow-L": print(k, find("","U12 U22",[("B","R")],[("F","L")],"l"))
if k=="yellow-R": print(k, find("","U14 U24",[("B","L")],[("F","R")],"r'"))
def find2(start, cells, empties, mv, want, depth=2):
    s0=m.run(start) if start else m.SOLVED
    for d in range(0,depth+1):
        for seq in itertools.product(MAC,repeat=d):
            q=" ".join(seq)
            if q and not m.legal(q,s0,m.BARS): continue
            s=m.run(q,s0) if q else s0
            if not fr(s): continue
            dn=info(s)[0]
            if cells not in [c for _,c in dn] or want in [c for _,c in dn]: continue
            e=m.step2_empties(s)
            if not all(x in e for x in empties): continue
            if not m.legal(mv,s,m.BARS): continue
            a=m.run(mv,s)
            if fr(a) and len(places(a))>=len(places(s)) and want in [c for _,c in info(a)[0]] and cells in [c for _,c in info(a)[0]]:
                return (start+" "+q).strip(), info(s), info(a)
if k=="stand-R": print(k, find2(m.invert("l' Dw2 l Dw2 l"),"F44 F54",[("R","R")],"Rw d2 Rw'","F41 F42"))
if k=="stand-L": print(k, find2(m.invert("r Dw2 r' Dw2 r'"),"F42 F52",[("L","L")],"Lw' d2 Lw","F44 F45"))
def find3(start, need, mv, want, depth=2):
    s0=m.run(start) if start else m.SOLVED
    for d in range(0,depth+1):
        for seq in itertools.product(MAC,repeat=d):
            q=" ".join(seq)
            if q and not m.legal(q,s0,m.BARS): continue
            s=m.run(q,s0) if q else s0
            if not fr(s): continue
            dn=[c for _,c in info(s)[0]]
            if not all(x in dn for x in need): continue
            if not m.legal(mv,s,m.BARS): continue
            a=m.run(mv,s)
            if fr(a) and len(places(a))>=len(places(s)) and all(x in [c for _,c in info(a)[0]] for x in want):
                return (start+" "+q).strip(), info(s), info(a)
if k=="flip-R": print(k, find3("r",["U14 U24","F44 F45"],"Fw2 r2 Fw2",["U42 U52","F44 F45"]))
if k=="flip-R2": print(k, find3("Rw f Rw'",["F44 F45","U14 U24"],"Fw2 r2 Fw2",["U42 U52","F44 F45"]))
def find4(start, mv, blocker, empties, depth=2):
    s0=m.run(start) if start else m.SOLVED
    for d in range(0,depth+1):
        for seq in itertools.product(MAC,repeat=d):
            q=" ".join(seq)
            if q and not m.legal(q,s0,m.BARS): continue
            s=m.run(q,s0) if q else s0
            if not fr(s): continue
            dn=info(s)[0]
            if blocker not in [c for _,c in dn]: continue
            e=m.step2_empties(s)
            if not all(x in e for x in empties): continue
            if not m.legal(mv,s,m.BARS): continue
            a=m.run(mv,s)
            if not (fr(a) and len(places(a))>=len(places(s))): continue
            # a tile visible before (cells start with F or U, not the blocker) that is up in F-L after
            inv=lambda st:{v:k for k,v in m.where(st).items()}
            ia=inv(a)
            fl={ia[m.grid_sticker("F",1,2)[0]], ia[m.grid_sticker("F",2,2)[0]]}
            for kind,c in dn:
                if c==blocker or c[0] not in "FU": continue
                ib=inv(s); t={ib[m.grid_sticker(x[0],int(x[1]),int(x[2]))[0]] for x in c.split()}
                if t==fl: return (start+" "+q).strip(), info(s), info(a), c
if k=="turn-R2": print(k, find4("Rw f Rw'","Fw2 r Fw2","F44 F45",[("F","L"),("B","L")]))
