"""Breadth-first search, up to 3 single turns, for a move that puts one more tile up on a stuck cube.
Design tool of the step 2 session (2026-12-21); run from anywhere."""
import sys, os, multiprocessing as mp
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "bandaged-5x5")); sys.path.insert(0, ".")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_stuck_fixes as S
m=S.m
T=[f+s for f in ("l","r","f","b","d","Dw","D","F","B","R","L","Rw","Lw","Fw","Bw") for s in ("","'","2")]
def ups(s): return len({v for v in m.tile_places(s).values() if v})
def fr(s): return [m.where(s)[x] for x in m._top_frame()]
def run(i):
    st=S.stuck_state(i); n0=ups(st); f0=fr(st); found=[]
    lay=[("",st)]
    for d in range(3):
        nxt=[]
        for seq,s in lay:
            last=seq.split()[-1][:-1] if seq and seq.split()[-1][-1] in "'2" else (seq.split()[-1] if seq else "")
            for t in T:
                base=t.rstrip("'2")
                if seq and base==seq.split()[-1].rstrip("'2"): continue
                if not m.legal(t,s,m.BARS): continue
                a=m.run(t,s); q=(seq+" "+t).strip()
                if ups(a)>n0 and fr(a)==f0: found.append(q)
                nxt.append((q,a))
        lay=nxt
        if found: break
    return i,found[:20]
if __name__=="__main__":
    with mp.Pool() as p:
        for i,f in p.map(run,[int(x) for x in sys.argv[1:]]): print(i,f)
