from lib import *
import itertools, collections
found=collections.defaultdict(list)
B2=[[x] for x in ALL]+[[x,y] for x in ALL for y in ALL if x[0].lower()!=y[0].lower() or True]
n=0
for A in SINGLES:
    for B in B2:
        seq=[A]+B+inv([A])+inv(B)
        b=bseq(HOME,seq)
        if b is None: continue
        # CW and MT bars must be home
        if any(b[i]!=HOME[i] for i in range(len(HOME)) if i not in WXI): continue
        moved=[i for i in WXI if b[i]!=HOME[i]]
        if not moved: continue
        st=run_full(seq)
        if not frame_ok(st): continue
        found[len(moved)].append(' '.join(seq)); n+=1
print(n, {k:len(v) for k,v in found.items()})
for k,v in sorted(found.items()):
    print(k, v[:8])
