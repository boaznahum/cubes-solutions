"""Which single extra move (from step2_stuck_fixes) lets the page-only solver finish one cube (CID) with EXTRA algs added.
Design tool of the step 2 session (2026-12-21); run from anywhere."""
import sys, os, json, multiprocessing as mp
sys.argv=sys.argv[:1]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_stuck_fixes as S
T,m=S.T,S.m
BASE=json.loads(os.environ["EXTRA"]); CID=int(os.environ["CID"])
def add(lst):
    for cid,moves,check in lst:
        T.ALLOWED.append({"step":"2","id":cid,"moves":moves,"conditions":{"hold":"yellow up","turns":["y"],"setup":["Dw"],"when":"","check":check}})
add(BASE)
n0=len(T.ALLOWED)
def test(c):
    k,cells,mv=c
    del T.ALLOWED[n0:]
    add([("cand",mv,[f"tile {cells}"])])
    return c, T.follow(T.make("full",1,CID))[0]
if __name__=="__main__":
    i,o,_=S.fixes(CID)
    with mp.Pool() as p: res=p.map(test,sorted(o))
    for c,r in res:
        if r=="solved": print(c)
