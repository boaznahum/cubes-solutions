"""For cubes the page-only solver leaves stuck in step 2 (numbers of full:1:i as arguments): the single moves (tile cells + a short conjugate) after which step 2 finishes.
Design tool of the step 2 session (2026-12-21); run from anywhere."""
import sys, os, multiprocessing as mp
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "bandaged-5x5")); sys.path.insert(0, ".")
sys.path.insert(0, "../../tools/bandaged-5x5")
from collections import Counter
IDS=[int(x) for x in sys.argv[1:] if x.isdigit()]
sys.argv=sys.argv[:1]+["."]
import solve_test as T, model as m, step2_conditions as C
W=[a+b for a in ("Rw","Lw","Fw") for b in ("","'","2")]
Y=[c+d for c in ("l","r","f","d") for d in ("","'","2")]
MAC=[f"{w} {y} {m.invert(w)}" for w in W for y in Y]+[f"{x} {k} {m.invert(x)}" for x in ("l","l'","r","r'","f","f'") for k in ("Dw","Dw'","Dw2")]
def stuck_state(i):
    r=T.Run(T.make("full",1,i)); T.step1(r)
    try: T.step2(r); return None
    except T.Stuck: return r.st
def finishes(st):
    r=T.Run(st)
    try: T.step2(r); return True
    except T.Stuck: return False
def fixes(i):
    st=stuck_state(i); out=set()
    if st is None: return i,out,None
    ups=lambda s:{v for v in m.tile_places(s).values() if v}
    fr=lambda s:[m.where(s)[x] for x in m._top_frame()]
    desc=[]
    for h in ("","y","y2","y'"):
      for a in ("","Dw","Dw'","Dw2"):
        pre=" ".join(x for x in (h,a) if x); s=m.run(pre,st) if pre else st
        for p,q in C.down_tile(s):
            k=m.step2_down_kind(m.where(s),p,q); cells=" ".join(C.tile_cells(s,p,q))
            if not cells.startswith(("F","D")): continue
            for mv in MAC:
                if not m.legal(mv,s,m.BARS): continue
                aft=m.run(mv,s)
                if len(ups(aft))<len(ups(s)) or fr(aft)!=fr(s): continue
                if finishes(m.run(m.invert(h),aft) if h else aft):
                    out.add((k,cells,mv))
    st0=st
    return i,out,[(m.step2_down_kind(m.where(st0),p,q)," ".join(C.tile_cells(st0,p,q))) for p,q in C.down_tile(st0)]
if __name__=="__main__":
    with mp.Pool() as p: res=p.map(fixes,IDS)
    c=Counter()
    for i,o,d in res:
        print(i,len(o),d, "empty", sorted(m.step2_empties(stuck_state(i))) if d else "")
        c.update(o)
    for e,k in c.most_common(15): print(k,e)
