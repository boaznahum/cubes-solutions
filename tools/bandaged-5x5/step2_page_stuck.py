"""Lists every cube the page-only step 2 (model.step2_page) leaves stuck on real scrambles
(seeds 1-4, 1000 each), with the tiles still down. Run it from a guides/bandaged-5x5 folder
that has step2_page: cd <folder> && python3 <repo>/tools/bandaged-5x5/step2_page_stuck.py
"""
import sys, os, multiprocessing as mp
from collections import Counter
sys.path.insert(0, os.getcwd())
import model as m, solve_test as T
def info(a):
    seed,i=a
    r=T.Run(T.make("full",seed,i)); T.step1(r)
    st,moves,status=m.step2_page(r.st)[:3]
    if status=="done": return seed,i,status,0,""
    loc=m.where(st)
    kinds=sorted(m.down_kind(loc[a],loc[b]) or "flat on yellow" for a,b in m.EDGE_TILES if m.tile_places(st)[m.tile_place(a)] is None)
    return seed,i,status,len(kinds),", ".join(kinds)
if __name__=="__main__":
    with mp.Pool() as pool: rows=pool.map(info,[(s,i) for s in (1,2,3,4) for i in range(1000)],chunksize=8)
    det=[r for r in rows if r[2]!="done"]
    print("done",len(rows)-len(det),"stuck",len(det),"per seed:",dict(Counter(r[0] for r in det)))
    print("tiles still down when stuck:",dict(sorted(Counter(d[3] for d in det).items())))
    print("kinds:",Counter(d[4] for d in det).most_common(8))
    for s in (1,2,3,4): print(f"seed {s}:", " ".join(str(r[1]) for r in det if r[0]==s))
