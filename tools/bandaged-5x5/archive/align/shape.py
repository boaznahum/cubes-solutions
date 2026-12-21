import sys; sys.path.insert(0,'.')
from state import BARS_NOW, m
from collections import Counter
MOVES=[f+s for f in "UDFBRL" for s in ("","'","2")]+[f.lower()+s for f in "UDFBRL" for s in ("","'","2")]+[f+"w"+s for f in "UDFBRL" for s in ("","'","2")]+[f+s for f in "MES" for s in ("","'","2")]
SPEC={mv:m.move_spec(mv) for mv in MOVES}
def apply(bars,mv):
    ax,layers,k=SPEC[mv]
    for p,q in bars:
        if (p[ax] in layers)!=(q[ax] in layers): return None
    f=lambda p: m.rot(p,ax,k) if p[ax] in layers else p
    return frozenset(tuple(sorted((f(p),f(q)))) for p,q in bars)
def cut(pq):
    p,q=pq
    i=[a for a in range(3) if p[a]!=q[a]][0]
    return (i, 1 if p[i]>0 else -1)
def score(bars): return max(Counter(cut(b) for b in bars).values())
start=frozenset(tuple(sorted(b)) for b in BARS_NOW)
print('cuts now', Counter(cut(b) for b in start))
# beam search
beam=[(score(start),start,[])]; seen={start}
for depth in range(1,25):
    nxt=[]
    for sc,b,path in beam:
        for mv in MOVES:
            if path and mv[0].lower()==path[-1][0].lower(): continue
            nb=apply(b,mv)
            if nb is None or nb in seen: continue
            seen.add(nb); nxt.append((score(nb),nb,path+[mv]))
    nxt.sort(key=lambda t:-t[0]); beam=nxt[:3000]
    print(depth, beam[0][0], ' '.join(beam[0][2])); sys.stdout.flush()
    if beam[0][0]==16: break
