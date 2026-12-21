"""MOVES: json [[name, tile cells, moves], ...] (default: the first extra moves). For each extra step 2 move, the empty places that make it keep every tile that is up (over states from real scrambles).
Design tool of the step 2 session (2026-12-21); run from anywhere."""
import sys, os, json, multiprocessing as mp, itertools
sys.argv=sys.argv[:1]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_stuck_fixes as S
T,m,C=S.T,S.m,S.C
U0=[("turn-R","F44 F45","Fw2 r Fw2"),("turn-L","F41 F42","Fw2 l' Fw2"),("stand-R","F44 F54","Rw d2 Rw'"),("stand-L","F42 F52","Lw' d2 Lw"),
   ("flip-R","F44 F45","Fw2 r2 Fw2"),("ys-R","U44 U54","r"),("ys-L","U42 U52","l'")]
U=[tuple(x) for x in json.loads(os.environ["MOVES"])] if os.environ.get("MOVES") else U0
PL=[(f,s) for f in "FRBL" for s in "LR"]
def places(s): return {v for v in m.tile_places(s).values() if v}
def fr(s): return [m.where(s)[x] for x in m._top_frame()]
def scan(i):
    rng=__import__("random").Random(i)
    r=T.Run(T.make("full",1,i)); T.step1(r); st=r.st
    sts=[st]
    # random walk with legal page-ish moves to get varied states
    for _ in range(30):
        mv=rng.choice(["Dw","Dw'","l","r","f","l'","r'","f'","Fw d Fw'","Rw f' Rw'","y"])
        if m.legal(mv,st,m.BARS): st=m.run(mv,st); sts.append(st)
    out=[]
    for s0 in sts:
        for h in ("","y","y2","y'"):
            for a in ("","Dw","Dw'","Dw2"):
                pre=" ".join(x for x in (h,a) if x); s=m.run(pre,s0) if pre else s0
                full=places(s)
                for p,q in C.down_tile(s):
                    cells=" ".join(C.tile_cells(s,p,q))
                    for name,c,mv in U:
                        if cells!=c or not m.legal(mv,s,m.BARS): continue
                        aft=m.run(mv,s)
                        keep=len(places(aft))>=len(full) and fr(aft)==fr(s)
                        out.append((name,frozenset(full),keep))
    return out
if __name__=="__main__":
    with mp.Pool() as p: rows=[x for r in p.map(scan,range(150)) for x in r]
    for name,_,_ in U:
        rs=[r for r in rows if r[0]==name]
        print(name,"legal",len(rs),"keep",sum(r[2] for r in rs))
        best=None
        for k in range(0,3):
            for E in itertools.combinations(PL,k):
              for F in itertools.combinations([x for x in PL if x not in E],0 if k else 0):
                sel=[r for r in rs if not (set(E)&r[1])]
                if sel and all(r[2] for r in sel):
                    print("   empty",E,"-> keep",len(sel),"of",sum(r[2] for r in rs)); best=1
            if best: break
        # also: full conditions
        for E in PL:
            sel=[r for r in rs if E in r[1]]
            if sel and all(r[2] for r in sel): print("   full",E,"-> keep",len(sel))
