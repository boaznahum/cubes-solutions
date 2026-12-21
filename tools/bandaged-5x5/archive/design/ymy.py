"""Step 2 plan for Boaz's real cube: python3 ymy.py path/to/state.pkl"""
import sys, pickle, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from ysim8 import *
    import ysim3
    from ysim9 import E
from lib import bmove
import ystuck
st=pickle.load(open(sys.argv[1],'rb'))
b=cur_bars(st)
print('yellow layer of the 3x3 ok:', top_ok(st), '| corner/edge-middle tiles home:', good_bars(b), '| up:', ntop(b))
for i in WXI:
    if slot(b[i]) not in TOP_SLOTS: print('  down:', case(b[i]), b[i])
print('blocked single layers:', ''.join(f for f in 'DdRrLlFfBb' if bmove(b,f) is None))
ysim3.OPTS=list(options6(lib(E)))
g,used,fin=solve3(st)
print('library plan works:', g, used)
with contextlib.redirect_stdout(io.StringIO()): f=ystuck.bfs(st,4)
print('shortest next tile up (any moves):', f and ' '.join(f))
