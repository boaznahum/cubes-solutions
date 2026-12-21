"""Watcher check of the whole step 2 (phase 1 + phase 2) on real scrambles, not trusting "done":
replays every move with the blocked-turn check from the cube after step 1, then checks all 8
tiles up and the yellow layer whole. 1000 cubes per seed.
Usage: python3 tools/bandaged-5x5/step2_verify_real.py <guides/bandaged-5x5 folder with step2_phase2> <seed> [seed ...]
"""
import sys, os, multiprocessing as mp
from collections import Counter
DIR=os.path.abspath(sys.argv[1]); sys.path.insert(0,DIR); os.chdir(DIR)
import model as m, solve_test as T
def one(a):
    seed,i=a
    r=T.Run(T.make("full",seed,i)); T.step1(r); s0=r.st
    try:
        e1,mv1,st1=m.step2_phase1(s0)
        if st1!="done": return i,"stuck phase 1",0
        e2,mv2,st2=m.step2_phase2(e1)
        if st2!="done": return i,"stuck phase 2",0
        seq=" ".join(mv1+mv2)
        end=m.run(seq,s0,m.BARS,check=True)          # every turn legal
        if end!=e2: return i,"FAIL replay differs",0
        if T.down(end): return i,"FAIL tile down at the end",0
        if not T.yellow_ok(end): return i,"FAIL yellow broken",0
        return i,"done",len(seq.split())
    except m.Blocked as b: return i,f"FAIL blocked {b}",0
    except Exception as x: return i,f"FAIL {type(x).__name__}: {x}",0
if __name__=="__main__":
    for seed in map(int,sys.argv[2:]):
        with mp.Pool() as p: rows=p.map(one,[(seed,i) for i in range(1000)],chunksize=8)
        c=Counter(r[1] for r in rows); t=[r[2] for r in rows if r[1]=="done"]
        print(f"seed {seed}: {dict(c)}; step 2 turns {min(t)}-{max(t)}, mean {sum(t)//len(t)}; not done: {[ (r[0],r[1]) for r in rows if r[1]!='done'][:15]}",flush=True)
