from ysim8 import *
import ysim3, ystuck
from lib import bmove
ysim3.OPTS=list(options6(lib(VARIANTS['D'])))
fixes=collections.Counter(); n=0
for s in S[:60]:
    st=s
    for _ in range(30):
        b=cur_bars(st); k=ntop(b)
        if k==8: break
        opts=[o for o in progress(st) if top_ok(run_full(o[1],st))]
        if opts:
            name,seq,_=min(opts,key=lambda o:len(o[1])); st=run_full(seq,st); continue
        strays=[case(b[i]) for i in WXI if slot(b[i]) not in TOP_SLOTS]
        import io, contextlib
        with contextlib.redirect_stdout(io.StringIO()): f=ystuck.bfs(st,4)
        print(sorted(strays), f and ' '.join(f), flush=True)
        n+=1
        g,used,st=solve3(st,1)
    if n>=14: break
