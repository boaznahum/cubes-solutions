import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from lib1 import *
exec("\n".join(open('wx1class.py').read().split("\n")[3:30]))
import pickle
st6=pickle.load(open('now_state.pkl','rb'))[1]
for s in ["F2 r2 F2","F' Uw F' r2 F Uw' F","F2 l2 F2","F Uw' F l2 F' Uw F'"]:
    a=m.run(s, m.SOLVED, m.BARS, check=True); b=m.run(s, st6, m.BARS, check=True)
    print(f"{s:24s} frame kept: {frame_ok(a)} | swaps {[[NAMES[k] for k in c] for c in cycles(pos_of(s.split()))]}")
