"""Run solve_test's page-only solver on cubes with extra step 2 algs added in memory (EXTRA: json [[id, moves, check], ...]; DROP: ids to leave out; IDS: cube numbers of full:SEED:i, SEED default 1).
Design tool of the step 2 session (2026-12-21); run from anywhere."""
import sys, os, json, multiprocessing as mp
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "bandaged-5x5")); sys.path.insert(0,".")
sys.argv=sys.argv[:1]
import solve_test as T, model as m
DROP=os.environ.get("DROP","").split()
T.ALLOWED[:]=[c for c in T.ALLOWED if c["id"] not in DROP]
EXTRA=json.loads(os.environ.get("EXTRA","[]"))
for cid,moves,check in EXTRA:
    T.ALLOWED.append({"step":"2","id":cid,"moves":moves,"conditions":{"hold":"yellow up","turns":["y"],"setup":["Dw"],"when":"","check":check}})
def one(i):
    r=T.follow(T.make("full",int(os.environ.get("SEED","1")),i)); return i,r[0],r[1]
if __name__=="__main__":
    ids=[int(x) for x in os.environ["IDS"].split()]
    with mp.Pool() as p: res=p.map(one,ids)
    print(sum(r[1]=="solved" for r in res),"/",len(res), "not:", [(i,a) for i,a,b in res if a!="solved"])
